#!/usr/bin/env python3
"""Generuje statyczną wiki (HTML) z notatek Obsidiana z tego repozytorium.

Użycie:
    python scripts/render_wiki.py KATALOG_WYJSCIOWY

Do katalogu wyjściowego trafiają wyłącznie wygenerowane strony .html oraz
assets/ (style.css, site.js, search.json), a także ukryty .render-manifest.json,
dzięki któremu kolejne uruchomienia usuwają strony po usuniętych lub przemianowanych
notatkach. Źródłowe pliki .md nigdy nie są tam kopiowane.

Układ serwisu (struktura z Wikipedii, typografia z nLab; patrz uwagi w assets/style.css):
  index.html               strona główna: działy z listami artykułów
  <nazwa-notatki>.html     artykuł: tytuł z zakładkami, spis treści z boku, treść szeryfowa
                           (pasuje do wzorów), stopka z metadanymi z gita, zwinięte listy linków
  historia/<nazwa>.html    historia artykułu: commity, autorzy, daty, opisy
  wszystkie.html           wszystkie strony pogrupowane w działy
  ostatnie-zmiany.html     strony od ostatnio zmienionych
  assets/search.json       indeks wyszukiwarki (po tytułach i treści), obsługiwany w site.js

Co robi:
  * renderuje notatki .md śledzone przez gita (git ls-files), z pominięciem README.md
    w korzeniu, katalogu scripts/ i katalogów zaczynających się od kropki; dzięki temu
    venv/ czy node_modules/ leżące w repozytorium nie psują budowania;
  * [[wikilinki]] (z aliasem, #nagłówkiem, #^blokiem) jako linki w przód;
    cele, które nie istnieją, są czerwone (klasa .missing);
  * na każdej stronie zwinięte sekcje „Linkują tutaj” (linki wstecz) i „Linkuje do”;
  * $LaTeX$ i $$LaTeX$$ (renderowane w przeglądarce przez KaTeX);
  * przypisy ([^x] i inline ^[...]), calloutsy Obsidiana, identyfikatory
    bloków (^id), komentarze %% ... %%;
  * metadane z gita dla każdego pliku osobno: autorzy, pierwszy i ostatni commit
    i liczba commitów.

Wymagania: pip install -r scripts/requirements.txt oraz git (w PATH albo
w zmiennej środowiskowej GIT_EXE). Repozytorium nie może być płytkim klonem,
inaczej historia plików będzie niepełna.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote

try:
    import yaml
    from markdown_it import MarkdownIt
    from markdown_it.token import Token
    from mdit_py_plugins.anchors import anchors_plugin
    from mdit_py_plugins.dollarmath import dollarmath_plugin
    from mdit_py_plugins.footnote import footnote_plugin
except ImportError as error:
    sys.exit(
        f"BŁĄD: brak wymaganego pakietu Pythona ({error.name}). "
        "Zainstaluj zależności: pip install -r scripts/requirements.txt"
    )

SITE_TITLE = "Notatki z kombinatoryki"
KATEX_VERSION = "0.16.11"
KATEX_URL = f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist"

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
ASSETS_SRC = SCRIPT_DIR / "wiki_assets"
ASSET_FILES = ["style.css", "site.js"]

SKIP_DIRS = {"scripts"}  # poza tym pomijamy każdy katalog zaczynający się od kropki
SKIP_FILES = {"README.md"}  # tylko w korzeniu repozytorium
RESERVED_STEMS = {"index", "wszystkie", "ostatnie-zmiany"}  # nazwy stron generowanych
MANIFEST = ".render-manifest.json"

RECENT_LIMIT = 100  # tyle stron na „Ostatnich zmianach”
SEARCH_TEXT_LIMIT = 30000  # tyle znaków treści jednej strony trafia do indeksu wyszukiwarki

# Nazwy działów (katalogów). Katalogi tematyczne (rekurencje/, partycje/, kolejne) idą na początek,
# alfabetycznie według nazwy; działy pomocnicze z REFERENCE_SECTIONS zawsze na końcu, w tej kolejności.
SECTION_TITLES = {"": "Pozostałe", "rekurencje": "Rekurencje", "osoby": "Osoby", "zrodla": "Źródła"}
REFERENCE_SECTIONS = ["osoby", "zrodla", ""]

CALLOUT_LABELS = {
    "definition": "definicja",
    "theorem": "twierdzenie",
    "lemma": "lemat",
    "proof": "dowód",
    "note": "uwaga",
    "example": "przykład",
}


def warn(message: str) -> None:
    print(f"OSTRZEŻENIE: {message}", file=sys.stderr)


def die(message: str) -> None:
    print(f"BŁĄD: {message}", file=sys.stderr)
    sys.exit(1)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def plural(n: int, one: str, few: str, many: str) -> str:
    if n == 1:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


# --------------------------------------------------------------------------- #
# Tekst: slugi, klucze sortowania, składanie do wyszukiwania
# --------------------------------------------------------------------------- #

def slugify(text: str) -> str:
    """Slug nagłówka (z polskimi literami); używany i dla id, i dla linków #nagłówek."""
    text = unicodedata.normalize("NFC", text).strip().lower()
    text = re.sub(r"[–—]", "-", text)  # „Stewarta–Frame'a” → stewarta-framea, a nie stewartaframea
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"[\s_]+", "-", text).strip("-") or "sekcja"


def fold(text: str) -> str:
    """Małe litery bez znaków diakrytycznych (ł → l); to samo robi site.js po stronie zapytania."""
    text = unicodedata.normalize("NFD", text.lower().replace("ł", "l"))
    return "".join(c for c in text if not unicodedata.combining(c))


_PL_ORDER = "aąbcćdeęfghijklłmnńoóprsśtuvwxyzźż"


def pl_sort_key(text: str) -> list[int]:
    """Polska kolejność alfabetyczna; obce litery z akcentami (é) liczą się jak ich podstawa (e)."""
    key = []
    for char in text.casefold():
        if char not in _PL_ORDER:
            base = unicodedata.normalize("NFD", char)[0]
            char = base if base in _PL_ORDER else char
        # znaki spoza alfabetu (spacje, cyfry, znaki) idą przed literami
        key.append(_PL_ORDER.index(char) if char in _PL_ORDER else ord(char) - 10**6)
    return key


# --------------------------------------------------------------------------- #
# Historia z gita
# --------------------------------------------------------------------------- #

@dataclass
class Commit:
    hash: str
    author: str
    date: str
    subject: str


@dataclass
class History:
    authors: list[str]
    first: str
    last: str
    commits: list[Commit]  # od najnowszego

    @property
    def count(self) -> int:
        return len(self.commits)


def find_git() -> str:
    exe = os.environ.get("GIT_EXE") or shutil.which("git")
    if not exe:
        die("nie znaleziono gita: dodaj go do PATH albo ustaw zmienną GIT_EXE")
    return exe


def run_git(exe: str, *args: str) -> str:
    result = subprocess.run(
        [exe, "-C", str(REPO_ROOT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        die(f"git {' '.join(args)} zakończył się błędem: {result.stderr.strip()}")
    return result.stdout


def read_history(exe: str, rel: str) -> History | None:
    out = run_git(
        exe, "log", "--follow", "--format=%h%x1f%aN%x1f%ad%x1f%s", "--date=format:%Y-%m-%d", "--", rel
    )
    commits = []
    for line in out.splitlines():
        parts = line.split("\x1f", 3)
        if len(parts) == 4:
            commits.append(Commit(*parts))
    if not commits:
        return None
    counts = Counter(c.author for c in commits)
    authors = sorted(counts, key=lambda name: (-counts[name], name.casefold()))
    dates = [c.date for c in commits]
    return History(authors, min(dates), max(dates), commits)


# --------------------------------------------------------------------------- #
# Notatki
# --------------------------------------------------------------------------- #

FRONT_RE = re.compile(r"\A---[ \t]*\r?\n(.*?\r?\n)?---[ \t]*(?:\r?\n|\Z)", re.S)
COMMENT_RE = re.compile(r"%%.*?%%", re.S)


@dataclass
class Page:
    rel: str  # ścieżka względem korzenia repozytorium, z ukośnikami
    stem: str
    section: str
    body: str
    title: str = ""
    text: str = ""  # czysty tekst, do wyszukiwarki
    tokens: list[Token] = field(default_factory=list)
    env: dict = field(default_factory=dict)
    html: str = ""
    history: History | None = None

    @property
    def url(self) -> str:
        return f"{self.stem}.html"


def split_front_matter(text: str) -> tuple[dict, str]:
    match = FRONT_RE.match(text)
    if not match:
        return {}, text
    try:
        data = yaml.safe_load(match.group(1) or "") or {}
    except yaml.YAMLError:
        data = {}
    return (data if isinstance(data, dict) else {}), text[match.end():]


def discover(git: str) -> list[Page]:
    """Notatki to pliki .md śledzone przez gita (`git ls-files`): to, co jest w repozytorium,
    trafia na stronę, a venv/, node_modules/ i inne śmieci leżące w katalogu nie. Nową notatkę
    trzeba więc najpierw dodać do gita (wystarczy `git add`), żeby pojawiła się na stronie."""
    listing = run_git(git, "ls-files", "-z", "--", "*.md")
    pages: list[Page] = []
    for rel in sorted(filter(None, listing.split("\0"))):
        parts = rel.split("/")
        if rel in SKIP_FILES or any(p.startswith(".") or p in SKIP_DIRS for p in parts[:-1]):
            continue
        path = REPO_ROOT / rel
        if not path.is_file():  # usunięta z dysku, ale jeszcze w indeksie
            continue
        _, body = split_front_matter(path.read_text(encoding="utf-8-sig"))
        body = COMMENT_RE.sub("", body)
        section = parts[0] if len(parts) > 1 else ""
        pages.append(Page(rel=rel, stem=path.stem, section=section, body=body))
    return pages


def link_key(name: str) -> str:
    name = unicodedata.normalize("NFC", name).strip().replace("\\", "/").rsplit("/", 1)[-1]
    if name.lower().endswith(".md"):
        name = name[:-3]
    return name.casefold()


class Index:
    """Rozwiązuje cele wikilinków tak jak Obsidian: po nazwie pliku, bez rozróżniania wielkości liter."""

    def __init__(self, pages: list[Page]) -> None:
        self.by_key: dict[str, Page] = {}
        for page in pages:
            key = link_key(page.stem)
            if key in RESERVED_STEMS:
                die(
                    f"notatka {page.rel} koliduje ze stroną generowaną ({key}.html): "
                    "zmień nazwę pliku"
                )
            if key in self.by_key:
                die(f"dwie notatki o tej samej nazwie: {self.by_key[key].rel} i {page.rel}")
            self.by_key[key] = page

    def resolve(self, name: str) -> Page | None:
        return self.by_key.get(link_key(name))


# --------------------------------------------------------------------------- #
# Rozszerzenia markdown-it: wikilinki, calloutsy, identyfikatory bloków
# --------------------------------------------------------------------------- #

WIKILINK_RE = re.compile(r"\[\[([^\[\]|\\\n]+?)(?:\\?\|([^\[\]\n]*?))?\]\]")


def wikilink_rule(state, silent: bool) -> bool:
    src, pos = state.src, state.pos
    if src.startswith("![[", pos):
        match = WIKILINK_RE.match(src, pos + 1)  # ![[x]] (osadzenie) traktujemy jak zwykły link
    elif src.startswith("[[", pos):
        match = WIKILINK_RE.match(src, pos)
    else:
        return False
    if not match:
        return False
    if not silent:
        token = state.push("wikilink", "", 0)
        token.meta = {"target": match.group(1).strip(), "label": (match.group(2) or "").strip()}
    state.pos = match.end()
    return True


def render_wikilink(self, tokens, idx, options, env) -> str:
    meta = tokens[idx].meta
    target, label = meta["target"], meta["label"]
    current: Page = env["page"]
    name, _, fragment = target.partition("#")
    dest = current if not name.strip() else env["index"].resolve(name)
    if dest is None:
        env["missing"].add(name.strip())
        text = label or name.strip()
        return f'<span class="wikilink missing" title="Ta strona jeszcze nie istnieje">{esc(text)}</span>'

    heading = fragment.split("#")[-1].strip() if fragment else ""
    href = "" if dest is current else dest.url
    if heading.startswith("^"):
        href += "#block-" + quote(heading[1:])
    elif heading:
        href += "#" + quote(slugify(heading))
    if dest is not current:
        env["links"].add(dest.stem)

    if label:
        text = label
    elif heading and not heading.startswith("^"):
        text = f"{dest.title} › {heading}"
    else:
        text = dest.title
    return f'<a class="wikilink" href="{href or "#"}">{esc(text)}</a>'


CALLOUT_RE = re.compile(r"^\[!([A-Za-z0-9_-]+)\]([+-]?)[ \t]*([^\n]*)(?:\n(.*))?$", re.S)


def callout_rule(state) -> None:
    """> [!theorem] Tytuł  →  <div class="callout callout-theorem">…"""
    tokens = state.tokens
    i = 0
    while i < len(tokens):
        if (
            tokens[i].type == "blockquote_open"
            and i + 2 < len(tokens)
            and tokens[i + 1].type == "paragraph_open"
            and tokens[i + 2].type == "inline"
        ):
            match = CALLOUT_RE.match(tokens[i + 2].content)
            if match:
                _convert_callout(tokens, i, match)
        i += 1


def _convert_callout(tokens: list[Token], i: int, match: re.Match) -> None:
    kind = match.group(1).lower()
    title = match.group(3).strip()
    rest = (match.group(4) or "").strip()
    level = tokens[i].level
    close = next(
        k for k in range(i + 1, len(tokens))
        if tokens[k].type == "blockquote_close" and tokens[k].level == level
    )
    label = CALLOUT_LABELS.get(kind)
    tokens[i].tag = tokens[close].tag = "div"
    tokens[i].attrSet("class", f"callout callout-{kind}")
    tokens[i].attrSet("data-callout", kind)

    title_open = Token("callout_title_open", "div", 1)
    title_open.attrSet("class", "callout-title")
    if label:  # etykieta rodzaju po prawej stronie tytułu (CSS: attr(data-label))
        title_open.attrSet("data-label", label)
    title_open.block, title_open.level = True, level + 1
    title_inline = Token("inline", "", 0)
    title_inline.content = title or (label or kind).capitalize()
    title_inline.children = []
    title_inline.level = level + 2
    title_close = Token("callout_title_close", "div", -1)
    title_close.block, title_close.level = True, level + 1

    if rest:
        tokens[i + 2].content = rest
        tokens[i + 1:i + 1] = [title_open, title_inline, title_close]
    else:  # cały akapit to tylko nagłówek calloutu
        tokens[i + 1:i + 4] = [title_open, title_inline, title_close]


BLOCK_ID_ONLY_RE = re.compile(r"^\^([A-Za-z0-9-]+)$")
BLOCK_ID_TRAILING_RE = re.compile(r"(?:^|\s)\^([A-Za-z0-9-]+)$")


def block_id_rule(state) -> None:
    """Akapit z samym ^id nadaje id poprzedniemu blokowi; ' ^id' na końcu akapitu – temu akapitowi."""
    tokens = state.tokens
    i = 0
    while i < len(tokens) - 2:
        if tokens[i].type == "paragraph_open" and tokens[i + 1].type == "inline":
            text = tokens[i + 1].content.strip()
            only = BLOCK_ID_ONLY_RE.match(text)
            if only:
                previous = _previous_block(tokens, i)
                if previous is not None:
                    previous.attrSet("id", "block-" + only.group(1))
                    del tokens[i:i + 3]
                    continue
            else:
                trailing = BLOCK_ID_TRAILING_RE.search(text)
                if trailing:
                    tokens[i].attrSet("id", "block-" + trailing.group(1))
                    tokens[i + 1].content = text[:trailing.start()].rstrip()
        i += 1


def _previous_block(tokens: list[Token], i: int) -> Token | None:
    level = tokens[i].level
    for k in range(i - 1, -1, -1):
        token = tokens[k]
        if token.level < level:
            return None
        if token.level == level and token.nesting != -1:
            return token
    return None


def math_block_interrupting(rule):
    """Opakowuje regułę bloku $$ tak, by w trybie „silent” (sprawdzanie, czy linia kończy akapit)
    tylko oglądała początek linii: sama reguła z wtyczki w tym trybie dodaje już tokeny."""

    def wrapped(state, start_line, end_line, silent):
        if not silent:
            return rule(state, start_line, end_line, silent)
        if state.sCount[start_line] - state.blkIndent >= 4:  # wcięty kod
            return False
        start = state.bMarks[start_line] + state.tShift[start_line]
        return state.src.startswith("$$", start)

    return wrapped


def make_markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": False})
    md.enable(["table", "strikethrough"])
    if md.linkify is not None:
        md.options["linkify"] = True
        md.enable("linkify")
        # Tylko pełne adresy (http://, https://): bez tego „math.CO” stawałoby się linkiem.
        md.linkify.set({"fuzzy_link": False, "fuzzy_email": False, "fuzzy_ip": False})
    else:  # markdown-it-py bez dodatku linkify: strony się zbudują, tylko gołe adresy URL nie staną się linkami
        warn(
            "brak pakietu linkify-it-py: gołe adresy URL w tekście nie będą zamieniane na linki "
            "(zainstaluj: pip install linkify-it-py albo pip install -r scripts/requirements.txt)"
        )
    md.use(footnote_plugin)
    # Treść matematyki zostaje surowym TeX-em (w <span/div class="math inline|block">);
    # w przeglądarce zamienia ją KaTeX, patrz site.js.
    md.use(dollarmath_plugin)
    # Blok $$ ... $$ musi móc przerwać akapit (tak jak w Obsidianie); wtyczka tego nie robi.
    math_block = next(r for r in md.block.ruler.__rules__ if r.name == "math_block")
    md.block.ruler.at(
        "math_block",
        math_block_interrupting(math_block.fn),
        {"alt": ["paragraph", "reference", "blockquote", "list"]},
    )
    md.use(anchors_plugin, min_level=1, max_level=6, slug_func=slugify)
    md.inline.ruler.before("link", "wikilink", wikilink_rule)
    md.core.ruler.after("block", "callouts", callout_rule)
    md.core.ruler.after("callouts", "block_ids", block_id_rule)
    md.add_render_rule("wikilink", render_wikilink)
    return md


def plain_text(inline: Token) -> str:
    parts = []
    for child in inline.children or []:
        if child.type in ("text", "code_inline", "math_inline"):
            parts.append(child.content)
        elif child.type == "wikilink":
            parts.append(child.meta["label"] or child.meta["target"])
        elif child.type in ("softbreak", "hardbreak"):
            parts.append(" ")
    return "".join(parts).strip()


def extract_title(tokens: list[Token]) -> str:
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h1" and i + 1 < len(tokens):
            return plain_text(tokens[i + 1])
    return ""


def page_text(tokens: list[Token]) -> str:
    return " ".join(plain_text(t) for t in tokens if t.type == "inline")


def ensure_footnotes_heading(tokens: list[Token]) -> None:
    """Lista przypisów zawsze ląduje na końcu strony. Obsidian pokazuje ją pod ręcznie wpisanym
    nagłówkiem „## Przypisy”, ale gdy notatka go nie ma, przypisy wyglądałyby na część ostatniej
    sekcji (i nie byłoby ich w spisie treści). Wtedy dodajemy nagłówek sami."""
    block = next((i for i, t in enumerate(tokens) if t.type == "footnote_block_open"), None)
    if block is None:
        return
    for i in range(block - 1, -1, -1):
        if tokens[i].type == "heading_open":
            if plain_text(tokens[i + 1]).casefold() == "przypisy":
                return  # notatka ma własny nagłówek bezpośrednio nad przypisami
            break
    heading_open = Token("heading_open", "h2", 1)
    heading_open.markup = "##"
    heading_open.block = True
    heading_open.attrSet("id", "przypisy")
    inline = Token("inline", "", 0)
    inline.content = "Przypisy"
    text = Token("text", "", 0)
    text.content = "Przypisy"
    inline.children = [text]
    inline.level = 1
    heading_close = Token("heading_close", "h2", -1)
    heading_close.markup = "##"
    heading_close.block = True
    tokens[block:block] = [heading_open, inline, heading_close]


def build_toc(tokens: list[Token]) -> str:
    """Spis treści z nagłówków h2/h3 (h3 zagnieżdżone pod ostatnim h2); pusty, gdy sekcji jest mniej niż dwie."""
    entries = []
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag in ("h2", "h3") and token.attrGet("id"):
            entries.append((token.tag, str(token.attrGet("id")), plain_text(tokens[i + 1])))
    if len(entries) < 2:
        return ""
    out = ["<ul>", '<li><a href="#top">(Początek)</a></li>']
    in_item = in_sub = False
    for tag, hid, text in entries:
        link = f'<a href="#{quote(hid)}">{esc(text)}</a>'
        if tag == "h2":
            if in_sub:
                out.append("</ul>")
                in_sub = False
            if in_item:
                out.append("</li>")
            out.append(f"<li>{link}")
            in_item = True
        else:
            if not in_item:
                out.append("<li>")
                in_item = True
            if not in_sub:
                out.append("<ul>")
                in_sub = True
            out.append(f"<li>{link}</li>")
    if in_sub:
        out.append("</ul>")
    if in_item:
        out.append("</li>")
    out.append("</ul>")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- #
# Szablony HTML
# --------------------------------------------------------------------------- #

# Uruchamiany w <head> przed wczytaniem CSS, żeby zapamiętane ustawienia wyglądu (rozmiar
# tekstu, szerokość, kolor, widoczność paneli) były zastosowane bez migotania strony.
BOOT_SCRIPT = (
    '(function(){var d=document.documentElement;d.className=d.className.replace("no-js","js");'
    'function g(k){try{return localStorage.getItem("wiki-"+k)}catch(e){return null}}'
    'var w=window.matchMedia&&matchMedia("(min-width: 64rem)").matches;'
    'd.dataset.text=g("text")||"standard";d.dataset.width=g("width")||"standard";'
    'd.dataset.theme=g("theme")||"auto";d.dataset.toc=g("toc")||(w?"on":"off");'
    'd.dataset.appearance="off";})();'  # okienko „Wygląd” zawsze startuje zamknięte
)

H1_RE = re.compile(r"<h1\b[^>]*>.*?</h1>\s*", re.S)


# Nazwy działów wzięte z tytułów stron-zbiorczych: notatka o nazwie takiej jak katalog
# (np. liczby-szczegolne/liczby-szczegolne.md) nadaje nazwę całemu działowi, z polskimi znakami.
SECTION_FROM_PAGES: dict[str, str] = {}


def section_name(section: str) -> str:
    return (
        SECTION_TITLES.get(section)
        or SECTION_FROM_PAGES.get(section)
        or section.replace("-", " ").capitalize()
    )


def section_id(section: str) -> str:
    return "dzial-" + (quote(slugify(section)) if section else "pozostale")


def group_by_section(pages: list[Page]) -> list[tuple[str, list[Page]]]:
    groups: dict[str, list[Page]] = defaultdict(list)
    for page in pages:
        groups[page.section].append(page)

    def order(section: str) -> tuple[int, int, list[int]]:
        if section in REFERENCE_SECTIONS:
            return (1, REFERENCE_SECTIONS.index(section), [])
        return (0, 0, pl_sort_key(section_name(section)))

    return [
        (section, sorted(groups[section], key=lambda p: pl_sort_key(p.title)))
        for section in sorted(groups, key=order)
    ]


def topbar(root: str, has_toc: bool) -> str:
    toc_button = (
        '<button type="button" class="icon-btn" data-toggle="toc" '
        'aria-label="Pokaż lub ukryj spis treści" title="Spis treści">☰</button>\n'
        if has_toc
        else ""
    )
    return f"""<header class="topbar">
{toc_button}<a class="brand" href="{root}index.html">{esc(SITE_TITLE)}</a>
<form class="search" role="search">
<input type="search" placeholder="Szukaj w serwisie" aria-label="Szukaj w serwisie" autocomplete="off">
<ul class="search-results" hidden></ul>
</form>
<nav class="topnav" aria-label="Nawigacja">
<a href="{root}wszystkie.html">Wszystkie strony</a>
<a href="{root}ostatnie-zmiany.html">Ostatnie zmiany</a>
</nav>
<button type="button" class="icon-btn" data-toggle="appearance" aria-label="Pokaż lub ukryj ustawienia wyglądu" title="Wygląd">Aa</button>
</header>"""


def radio_group(key: str, label: str, options: list[tuple[str, str]]) -> str:
    items = "\n".join(
        f'<label><input type="radio" name="{key}" value="{value}" data-setting="{key}"> {esc(text)}</label>'
        for value, text in options
    )
    return f"<fieldset>\n<legend>{esc(label)}</legend>\n{items}\n</fieldset>"


def appearance_panel() -> str:
    groups = "\n".join(
        [
            radio_group("text", "Tekst", [("small", "Mały"), ("standard", "Standardowy"), ("large", "Duży")]),
            radio_group("width", "Szerokość", [("standard", "Standardowa"), ("wide", "Szeroka")]),
            radio_group("theme", "Kolor", [("auto", "Automatyczny"), ("light", "Jasny"), ("dark", "Ciemny")]),
        ]
    )
    return f"""<aside class="popover appearance-panel" aria-label="Wygląd">
<div class="panel-head"><span class="panel-title">Wygląd</span><button type="button" class="link-btn" data-hide="appearance">zamknij</button></div>
{groups}
</aside>
"""


def toc_panel(toc: str) -> str:
    if not toc:
        return ""
    return f"""<aside class="panel toc-panel" aria-label="Spis treści">
<div class="panel-head"><span class="panel-title">Spis treści</span><button type="button" class="link-btn" data-hide="toc">ukryj</button></div>
<nav class="toc">
{toc}</nav>
</aside>
"""


def page_shell(
    title: str, main: str, *, root: str = "", author: str = "", with_math: bool = False, toc: str = ""
) -> str:
    author_meta = f'<meta name="author" content="{esc(author)}">\n' if author else ""
    math_head = (
        f'<link rel="stylesheet" href="{KATEX_URL}/katex.min.css">\n'
        f'<script defer src="{KATEX_URL}/katex.min.js"></script>\n'
        if with_math
        else ""
    )
    return f"""<!doctype html>
<html lang="pl" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
{author_meta}<script>{BOOT_SCRIPT}</script>
{math_head}<link rel="stylesheet" href="{root}assets/style.css">
<script defer src="{root}assets/site.js"></script>
</head>
<body data-root="{esc(root)}">
{topbar(root, bool(toc))}
{appearance_panel()}<div class="layout">
{toc_panel(toc)}<main class="page">
{main}
</main>
</div>
</body>
</html>
"""


def page_header(title_html: str, *, tabs: str = "", tagline: str = "") -> str:
    return f'<header class="page-header" id="top">\n{title_html}\n{tabs}{tagline}</header>\n'


def page_tabs(page: Page, active: str) -> str:
    if active == "page":
        left = '<a class="tab" aria-current="page" href="#top">Strona</a>'
        right = f'<a class="tab" href="historia/{page.url}">Historia</a>' if page.history else ""
    else:
        left = f'<a class="tab" href="../{page.url}">Strona</a>'
        right = '<a class="tab" aria-current="page" href="#top">Historia</a>'
    return f'<div class="tabs"><nav aria-label="Widok">{left}</nav><nav>{right}</nav></div>\n'


def tagline(page: Page, prefix: str = "") -> str:
    parts = [f"Z serwisu {esc(SITE_TITLE)}"]
    if page.section:
        parts.append(
            f'dział <a href="{prefix}wszystkie.html#{section_id(page.section)}">'
            f"{esc(section_name(page.section))}</a>"
        )
    return '<p class="tagline">' + " · ".join(parts) + "</p>\n"


def link_list(heading: str, pages: list[Page]) -> str:
    if not pages:
        return ""
    items = "\n".join(
        f'<li><a class="wikilink" href="{p.url}">{esc(p.title)}</a></li>'
        for p in sorted(pages, key=lambda p: pl_sort_key(p.title))
    )
    # Domyślnie zwinięte: linki wstecz i w przód mają być pod ręką, ale nie na wierzchu.
    return (
        f'<details class="connections"><summary>{heading} ({len(pages)})</summary>\n'
        f"<ul>\n{items}\n</ul></details>\n"
    )


def page_footer(page: Page) -> str:
    history = page.history
    if history is None:
        return (
            '<footer class="page-footer">\n'
            '<p class="revision">Brak historii: plik nie jest jeszcze w historii gita.</p>\n'
            "</footer>\n"
        )
    count = f"{history.count} {plural(history.count, 'commit', 'commity', 'commitów')}"
    return f"""<footer class="page-footer">
<p class="revision">Ostatnio zmieniono <time datetime="{history.last}">{history.last}</time>. Zobacz <a href="historia/{page.url}">historię</a> tej strony ({count}).</p>
<dl class="meta">
<div><dt>Autorzy</dt><dd>{esc(', '.join(history.authors))}</dd></div>
<div><dt>Pierwszy commit</dt><dd><time datetime="{history.first}">{history.first}</time></dd></div>
<div><dt>Ostatni commit</dt><dd><time datetime="{history.last}">{history.last}</time></dd></div>
<div><dt>Liczba commitów</dt><dd>{history.count}</dd></div>
</dl>
<p class="page-actions"><a href="#" data-print>Drukuj</a></p>
</footer>
"""


def render_page(page: Page, backlinks: list[Page], outgoing: list[Page]) -> str:
    match = H1_RE.search(page.html)
    if match:  # nagłówek # z notatki przechodzi do nagłówka strony, nad zakładki
        title_html = match.group(0).strip()
        body = page.html[:match.start()] + page.html[match.end():]
    else:
        title_html = f"<h1>{esc(page.title)}</h1>"
        body = page.html
    main = "".join(
        [
            page_header(title_html, tabs=page_tabs(page, "page"), tagline=tagline(page)),
            f'<article class="content">\n{body}</article>\n',
            page_footer(page),
            link_list("Linkują tutaj", backlinks),
            link_list("Linkuje do", outgoing),
        ]
    )
    return page_shell(
        f"{page.title} – {SITE_TITLE}",
        main,
        author=", ".join(page.history.authors) if page.history else "",
        with_math='class="math ' in page.html,
        toc=build_toc(page.tokens),
    )


def render_history(page: Page) -> str:
    history = page.history
    assert history is not None
    rows = "\n".join(
        f"<tr><td>{c.date}</td><td>{esc(c.author)}</td><td>{esc(c.subject)}</td><td><code>{esc(c.hash)}</code></td></tr>"
        for c in history.commits
    )
    header = page_header(
        f"<h1>Historia: {esc(page.title)}</h1>",
        tabs=page_tabs(page, "history"),
        tagline=tagline(page, "../"),
    )
    main = f"""{header}<article class="content">
<table class="data-table">
<thead><tr><th>Data</th><th>Autor</th><th>Opis</th><th>Commit</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</article>"""
    return page_shell(f"Historia: {page.title} – {SITE_TITLE}", main, root="../")


def simple_page(title: str, h1: str, content: str, tagline_text: str = "") -> str:
    tag = f'<p class="tagline">{tagline_text}</p>\n' if tagline_text else ""
    main = f'{page_header(f"<h1>{esc(h1)}</h1>", tagline=tag)}<article class="content">\n{content}</article>'
    return page_shell(title, main)


def render_index(pages: list[Page]) -> str:
    """Strona główna: wielki tytuł, linia z faktami (liczba stron, autorów, ostatnia zmiana)
    i po jednym dużym rzędzie na dział."""
    histories = [p.history for p in pages if p.history]
    authors = {a for h in histories for a in h.authors}
    facts = [f"{len(pages)} {plural(len(pages), 'strona', 'strony', 'stron')}"]
    if authors:
        facts.append(f"{len(authors)} {plural(len(authors), 'autor', 'autorzy', 'autorów')}")
    if histories:
        facts.append(f"ostatnia zmiana {max(h.last for h in histories)}")

    rows = []
    for section, group in group_by_section(pages):
        items = "\n".join(
            f'<li><a class="wikilink" href="{p.url}">{esc(p.title)}</a></li>' for p in group
        )
        rows.append(
            f'<section class="home-row"><h2><a href="wszystkie.html#{section_id(section)}">'
            f"{esc(section_name(section))}</a></h2>\n<ul>\n{items}\n</ul></section>\n"
        )
    main = (
        f'<header class="page-header home-header" id="top">\n<h1>{esc(SITE_TITLE)}</h1>\n'
        f'<p class="facts">{" • ".join(facts)}</p>\n</header>\n'
        f'<article class="content home">\n{"".join(rows)}</article>'
    )
    return page_shell(SITE_TITLE, main)


def render_all_pages(pages: list[Page]) -> str:
    groups = group_by_section(pages)
    jump = " · ".join(f'<a href="#{section_id(s)}">{esc(section_name(s))}</a>' for s, _ in groups)
    blocks = [f'<p class="section-jump">{jump}</p>\n']
    for section, group in groups:
        items = "\n".join(
            f'<li><a class="wikilink" href="{p.url}">{esc(p.title)}</a></li>' for p in group
        )
        blocks.append(
            f'<section id="{section_id(section)}"><h2>{esc(section_name(section))}</h2>\n'
            f"<ul>\n{items}\n</ul></section>\n"
        )
    return simple_page(f"Wszystkie strony – {SITE_TITLE}", "Wszystkie strony", "".join(blocks))


def render_recent(pages: list[Page]) -> str:
    recent = sorted(
        (p for p in pages if p.history),
        key=lambda p: (p.history.last, p.history.commits[0].hash),  # type: ignore[union-attr]
        reverse=True,
    )[:RECENT_LIMIT]
    rows = "\n".join(
        f'<tr><td>{p.history.last}</td>'  # type: ignore[union-attr]
        f'<td><a class="wikilink" href="{p.url}">{esc(p.title)}</a></td>'
        f"<td>{esc(p.history.commits[0].author)}</td>"  # type: ignore[union-attr]
        f"<td>{esc(p.history.commits[0].subject)}</td></tr>"  # type: ignore[union-attr]
        for p in recent
    )
    table = f"""<table class="data-table">
<thead><tr><th>Data</th><th>Strona</th><th>Autor</th><th>Opis ostatniej zmiany</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
"""
    return simple_page(f"Ostatnie zmiany – {SITE_TITLE}", "Ostatnie zmiany", table)


def build_search_index(pages: list[Page]) -> str:
    entries = [
        {
            "t": p.title,
            "f": fold(p.title),
            "u": p.url,
            "s": section_name(p.section) if p.section else "",
            "x": fold(p.text)[:SEARCH_TEXT_LIMIT],
        }
        for p in sorted(pages, key=lambda p: pl_sort_key(p.title))
    ]
    return json.dumps(entries, ensure_ascii=False, separators=(",", ":"))


# --------------------------------------------------------------------------- #
# Zapis
# --------------------------------------------------------------------------- #

def write_site(out: Path, files: dict[str, str | bytes]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    manifest = out / MANIFEST
    previous: set[str] = set()
    if manifest.is_file():
        try:
            previous = set(json.loads(manifest.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            previous = set()

    for rel, content in files.items():
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, str):
            target.write_text(content, encoding="utf-8", newline="\n")
        else:
            target.write_bytes(content)

    for rel in previous - set(files):  # strony po notatkach, które zniknęły lub zmieniły nazwę
        stale = (out / rel).resolve()
        if out in stale.parents and stale.is_file():
            stale.unlink()
    manifest.write_text(json.dumps(sorted(files), indent=1), encoding="utf-8")


# --------------------------------------------------------------------------- #
# Główny przepływ
# --------------------------------------------------------------------------- #

def build(out: Path) -> None:
    git = find_git()
    if run_git(git, "rev-parse", "--is-shallow-repository").strip() == "true":
        warn("repozytorium jest płytkim klonem: historia plików (autorzy, daty, liczba commitów) będzie niepełna")

    pages = discover(git)
    if not pages:
        die("nie znaleziono żadnych notatek .md śledzonych przez gita")
    index = Index(pages)
    md = make_markdown()

    # Faza 1: parsowanie (potrzebne tytuły, zanim wikilinki zaczną je wyświetlać).
    for page in pages:
        page.env = {"page": page, "index": index, "links": set(), "missing": set()}
        page.tokens = md.parse(page.body, page.env)
        ensure_footnotes_heading(page.tokens)
        page.title = extract_title(page.tokens) or page.stem
        page.text = page_text(page.tokens)
        page.history = read_history(git, page.rel)
        if page.history is None:
            warn(f"{page.rel}: brak historii w gicie (plik nie jest jeszcze zacommitowany)")

    SECTION_FROM_PAGES.clear()
    SECTION_FROM_PAGES.update({p.section: p.title for p in pages if p.section and p.stem == p.section})

    # Faza 2: render HTML i zbieranie linków.
    for page in pages:
        page.html = md.renderer.render(page.tokens, md.options, page.env)
        for name in sorted(page.env["missing"]):
            warn(f"{page.rel}: link do nieistniejącej strony [[{name}]]")
        for ref in sorted(set(re.findall(r"\[\^[^\]\s]+\]", page.html))):
            warn(f"{page.rel}: przypis {ref} nie ma definicji")

    backlinks: dict[str, set[str]] = defaultdict(set)
    for page in pages:
        for target in page.env["links"]:
            backlinks[target].add(page.stem)
    by_stem = {page.stem: page for page in pages}

    files: dict[str, str | bytes] = {}
    for page in pages:
        files[page.url] = render_page(
            page,
            [by_stem[s] for s in backlinks[page.stem]],
            [by_stem[s] for s in page.env["links"]],
        )
        if page.history:
            files[f"historia/{page.url}"] = render_history(page)
    files["index.html"] = render_index(pages)
    files["wszystkie.html"] = render_all_pages(pages)
    files["ostatnie-zmiany.html"] = render_recent(pages)
    for name in ASSET_FILES:
        files[f"assets/{name}"] = (ASSETS_SRC / name).read_bytes()
    files["assets/search.json"] = build_search_index(pages)

    write_site(out, files)
    print(f"Wygenerowano {len(pages)} stron w {out}")


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="Renderuje notatki Obsidiana do statycznej wiki w HTML.",
    )
    parser.add_argument("output", type=Path, help="katalog, do którego trafią pliki HTML (bez źródeł .md)")
    out = parser.parse_args(argv).output.resolve()
    if out == REPO_ROOT or out in REPO_ROOT.parents:
        die("katalog wyjściowy nie może być korzeniem repozytorium ani jego przodkiem")
    if out.exists() and not out.is_dir():
        die(f"{out} istnieje i nie jest katalogiem")
    build(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
