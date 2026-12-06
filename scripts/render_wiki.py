#!/usr/bin/env python3
"""Generuje statyczną wiki (HTML) z notatek Obsidiana z tego repozytorium.

Użycie:
    python scripts/render_wiki.py KATALOG_WYJSCIOWY

Do katalogu wyjściowego trafiają wyłącznie wygenerowane strony .html oraz
assets/ (style.css, site.js, search.json), a także ukryty .render-manifest.json,
dzięki któremu kolejne uruchomienia usuwają strony po usuniętych lub przemianowanych
notatkach. Źródłowe pliki .md nigdy nie są tam kopiowane.

Układ serwisu (menu boczne z działami, treść pośrodku, z prawej spis treści i powiązania):
  index.html               strona główna: wyszukiwarka, kafelki działów, ostatnio zmienione
  <nazwa-notatki>.html     artykuł: nagłówek z metadanymi, treść, poprzednia/następna w dziale,
                           stopka z metadanymi z gita; z prawej „Na tej stronie”, mapa linków,
                           „Linkują tutaj” i „Linkuje do”
  historia/<nazwa>.html    historia artykułu: commity, autorzy, daty, opisy
  wszystkie.html           wszystkie strony pogrupowane w działy, z filtrem
  ostatnie-zmiany.html     strony od ostatnio zmienionych
  assets/nav.js            tytuły, działy, pierwsze zdania i linki (menu, podglądy linków, mapa linków)
  assets/search.js         pełny tekst do wyszukiwarki (ładowany przy pierwszym szukaniu)
  assets/style.css         układ i komponenty
  assets/skins.css         cztery warianty wyglądu (fonty, kolory, ozdobniki) przełączane w „Wygląd”

Co robi:
  * renderuje notatki .md śledzone przez gita (git ls-files), z pominięciem README.md
    w korzeniu, katalogu scripts/ i katalogów zaczynających się od kropki; dzięki temu
    venv/ czy node_modules/ leżące w repozytorium nie psują budowania;
  * [[wikilinki]] (z aliasem, #nagłówkiem, #^blokiem) jako linki w przód;
    cele, które nie istnieją, są czerwone (klasa .missing);
  * linki wstecz („Linkują tutaj”) i w przód („Linkuje do”) w prawym panelu;
  * $LaTeX$ i $$LaTeX$$ (renderowane w przeglądarce przez KaTeX);
  * przypisy ([^x] i inline ^[...]), calloutsy Obsidiana, identyfikatory
    bloków (^id), komentarze %% ... %%;
  * metadane z gita dla każdego pliku osobno: autorzy, pierwszy i ostatni commit
    i liczba commitów.
  * dane do nawigacji w przeglądarce jako zwykłe skrypty (nie fetch), więc serwis działa
    też otwarty z dysku (file://).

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
ASSET_FILES = ["style.css", "skins.css", "site.js"]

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
    excerpt: str = ""  # pierwsze zdania (HTML z samymi wzorami i wyróżnieniami), do podglądów linków
    words: int = 0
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
    title_open.attrSet("class", "callout-title" if title or not label else "callout-title is-bare")
    if label:  # etykieta rodzaju po prawej stronie tytułu (CSS: attr(data-label))
        title_open.attrSet("data-label", label)
    title_open.block, title_open.level = True, level + 1
    title_inline = Token("inline", "", 0)
    title_inline.content = title or ("" if label else kind.capitalize())  # bez tytułu: sama etykieta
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


def render_link_open(self, tokens, idx, options, env) -> str:
    """Linki zewnętrzne dostają klasę „ext” i otwierają się w nowej karcie."""
    token = tokens[idx]
    if re.match(r"https?://", str(token.attrGet("href") or "")):
        token.attrSet("class", "ext")
        token.attrSet("target", "_blank")
        token.attrSet("rel", "noopener")
    return self.renderToken(tokens, idx, options, env)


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
    md.add_render_rule("link_open", render_link_open)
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


FOOTNOTE_ITEM_RE = re.compile(r'<li id="(fn[^"]+)" class="footnote-item">(.*?)</li>', re.S)
FOOTNOTE_PAGE_RE = re.compile(r"((?:ss?|pp?|str)\.\s*\d[\d\u2013\u2014\-, ]*\w?)\s*$")


def inline_page_numbers(page_html: str) -> str:
    """Wstawia numer strony do znacznika przypisu w tekście: „[3]” → „[3, s. 413]”.

    Numer strony bierzemy z treści przypisu (końcówka w rodzaju „, s. 413” lub „s. 895–912”),
    więc w notatkach nic nie trzeba zmieniać. Przypis bez numeru strony zostaje zwykłym „[3]”.
    """
    pages: dict[str, str] = {}
    for fid, body in FOOTNOTE_ITEM_RE.findall(page_html):
        text = re.sub(r"<a [^>]*footnote-backref[^>]*>.*?</a>", "", body, flags=re.S)
        text = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\u00a0", " ").strip()
        m = FOOTNOTE_PAGE_RE.search(text)
        if m:
            pages[fid] = m.group(1).strip()
    if not pages:
        return page_html

    def put(m: re.Match) -> str:
        page = pages.get(m.group(1))
        if not page:
            return m.group(0)
        return (
            f'<sup class="footnote-ref has-page"><a href="#{m.group(1)}" id="{m.group(2)}">'
            f"[{m.group(3).split(':')[0]}, {esc(page)}]</a></sup>"
        )

    return re.sub(
        r'<sup class="footnote-ref"><a href="#(fn[^"]+)" id="([^"]+)">\[([^\]]+)\]</a></sup>', put, page_html
    )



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


EXCERPT_CHARS = 220  # tyle znaków pierwszego akapitu trafia do podglądu linku


def build_excerpt(md: MarkdownIt, page: Page, index: Index) -> str:
    """Pierwszy akapit strony (poza calloutami, listami itp.) jako krótki HTML do podglądu linku:
    zostają wzory, kod i wyróżnienia; linki i przypisy tracą swoje znaczniki, tekst zostaje."""
    tokens = page.tokens
    inline = next(
        (
            tokens[i + 1]
            for i, t in enumerate(tokens)
            if t.type == "paragraph_open" and t.level == 0 and i + 1 < len(tokens) and tokens[i + 1].children
        ),
        None,
    )
    if inline is None:
        return ""
    out: list[Token] = []
    used = 0
    for child in inline.children or []:
        kind = child.type
        if kind in ("footnote_ref", "link_open", "link_close"):
            continue
        if kind == "wikilink":
            dest = index.resolve(child.meta["target"].partition("#")[0]) if child.meta["target"].partition("#")[0].strip() else page
            text = child.meta["label"] or (dest.title if dest else child.meta["target"])
            child = Token("text", "", 0)
            child.content = text
            kind = "text"
        elif kind in ("softbreak", "hardbreak"):
            child = Token("text", "", 0)
            child.content = " "
            kind = "text"
        remaining = EXCERPT_CHARS - used
        if kind == "text" and len(child.content) > remaining:
            cut = child.content[:remaining].rsplit(" ", 1)[0].rstrip(" ,;:(")
            child = Token("text", "", 0)
            child.content = cut + "…"
            out.append(child)
            used = EXCERPT_CHARS
            break
        out.append(child)
        used += len(child.content)
        if used >= EXCERPT_CHARS:
            break
    # zamknij niedomknięte wyróżnienia
    depth = []
    for t in out:
        if t.nesting == 1:
            depth.append(t.type.replace("_open", "_close"))
        elif t.nesting == -1 and depth:
            depth.pop()
    for close in reversed(depth):
        tok = Token(close, "em" if close.startswith("em") else "strong", -1)
        out.append(tok)
    return md.renderer.renderInline(out, md.options, page.env).strip()


# --------------------------------------------------------------------------- #
# Szablony HTML
# --------------------------------------------------------------------------- #

# Warianty wyglądu. Każdy ma własne fonty (ładowane z Google Fonts tylko dla wybranego wariantu)
# i własną paletę w assets/skins.css. „sw” to trzy kolory próbki w okienku „Wygląd”:
# tło, tusz, akcent.
GF = "https://fonts.googleapis.com/css2?"
SKINS = [
    {
        "id": "szeryf",
        "name": "Szeryfowy",
        "note": "Source Serif 4, jak dobra książka",
        "fonts": GF + "family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..700"
        "&family=Inter:wght@400..650&family=JetBrains+Mono:wght@400;500&display=swap",
        "sw": ("#ffffff", "#1b1c1f", "#7b2d3b"),
    },
    {
        "id": "grotesk",
        "name": "Bezszeryfowy",
        "note": "Inter, jeden krój do wszystkiego",
        "fonts": GF + "family=Inter:ital,opsz,wght@0,14..32,400..750;1,14..32,400..600"
        "&family=JetBrains+Mono:wght@400;500&display=swap",
        "sw": ("#ffffff", "#1b1c1f", "#2b59d9"),
    },
    {
        "id": "plex",
        "name": "Techniczny",
        "note": "IBM Plex Sans i Mono",
        "fonts": GF + "family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400;1,500"
        "&family=IBM+Plex+Mono:wght@400;500&display=swap",
        "sw": ("#ffffff", "#1b1c1f", "#0a7c6e"),
    },
]
DEFAULT_SKIN = SKINS[0]["id"]

# Uruchamiany w <head> przed wczytaniem CSS, żeby zapamiętane ustawienia wyglądu (wariant,
# rozmiar tekstu, szerokość, kolor) były zastosowane bez migotania strony. Dokłada też
# arkusz z fontami wybranego wariantu.
BOOT_SCRIPT = (
    '(function(){var d=document.documentElement;d.className=d.className.replace("no-js","js");'
    'function g(k){try{return localStorage.getItem("wiki-"+k)}catch(e){return null}}'
    "var F=window.WIKI_FONTS=" + json.dumps({s["id"]: s["fonts"] for s in SKINS}) + ";"
    'var s=g("skin");if(!F[s])s="' + DEFAULT_SKIN + '";d.dataset.skin=s;'
    'd.dataset.text=g("text")||"standard";d.dataset.width=g("width")||"standard";'
    'd.dataset.theme=g("theme")||"auto";'
    'var q=window.matchMedia?matchMedia("(prefers-color-scheme: dark)"):null;'
    'function m(){var t=d.dataset.theme;d.dataset.mode=(t==="dark"||(t==="auto"&&q&&q.matches))?"dark":"light"}'
    "m();if(q&&q.addEventListener)q.addEventListener(\"change\",m);"
    'var l=document.createElement("link");l.rel="stylesheet";l.id="skin-fonts";l.href=F[s];'
    "document.head.appendChild(l);"
    'd.dataset.appearance="off";d.dataset.sidebar="off";d.dataset.rail="off";d.dataset.palette="off";})();'
)

H1_RE = re.compile(r"<h1\b[^>]*>.*?</h1>\s*", re.S)

ICONS = {
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h10"/>',
    "toc": '<path d="M8 6h12M8 12h12M8 18h12"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
    "text": '<path d="m3 18 5-12 5 12M5 14h6M15 18l3.5-8L22 18M16.2 15.5h4.6"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "prev": '<path d="M15 5l-7 7 7 7"/>',
    "next": '<path d="M9 5l7 7-7 7"/>',
    "shuffle": '<path d="M3 7h3c5 0 6 10 11 10h4M3 17h3c1.6 0 2.8-.7 3.8-1.8M21 7h-4c-1.6 0-2.8.7-3.8 1.8M18 4l3 3-3 3M18 14l3 3-3 3"/>',
    "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
}


def icon(name: str, cls: str = "") -> str:
    extra = f" {cls}" if cls else ""
    return (
        f'<svg class="ico{extra}" viewBox="0 0 24 24" width="20" height="20" fill="none" '
        f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true">{ICONS[name]}</svg>'
    )


# Znak serwisu: trójkąt Pascala z zaznaczonym 2 = 1 + 1.
BRAND_MARK = (
    '<svg class="mark" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">'
    '<circle cx="12" cy="4.5" r="2.1"/><circle cx="7.5" cy="12" r="2.1"/><circle cx="16.5" cy="12" r="2.1"/>'
    '<circle cx="3.2" cy="19.5" r="2.1"/><circle class="accent" cx="12" cy="19.5" r="2.1"/>'
    '<circle cx="20.8" cy="19.5" r="2.1"/></svg>'
)

# Nazwy działów wzięte z tytułów stron-zbiorczych: notatka o nazwie takiej jak katalog
# (np. liczby-szczegolne/liczby-szczegolne.md) nadaje nazwę całemu działowi, z polskimi znakami.
SECTION_FROM_PAGES: dict[str, str] = {}
# Strona-wizytówka działu (ta o nazwie takiej jak katalog), jeśli istnieje.
SECTION_HOME: dict[str, str] = {}
# Kolejność działów (wynik group_by_section), potrzebna na każdej stronie do menu bocznego.
SITE_GROUPS: list[tuple[str, list["Page"]]] = []
SECTION_COLORS = 8  # tyle odcieni działów przewidują skiny (--sec-0 … --sec-7)


def section_name(section: str) -> str:
    return (
        SECTION_TITLES.get(section)
        or SECTION_FROM_PAGES.get(section)
        or section.replace("-", " ").capitalize()
    )


def section_id(section: str) -> str:
    return "dzial-" + (quote(slugify(section)) if section else "pozostale")


def section_url(section: str, root: str = "") -> str:
    home = SECTION_HOME.get(section)
    return f"{root}{home}" if home else f"{root}wszystkie.html#{section_id(section)}"


def section_index(section: str) -> int:
    return next((i for i, (s, _) in enumerate(SITE_GROUPS) if s == section), 0)


def group_by_section(pages: list[Page]) -> list[tuple[str, list[Page]]]:
    groups: dict[str, list[Page]] = defaultdict(list)
    for page in pages:
        groups[page.section].append(page)

    def order(section: str) -> tuple[int, int, list[int]]:
        if section in REFERENCE_SECTIONS:
            return (1, REFERENCE_SECTIONS.index(section), [])
        return (0, 0, pl_sort_key(section_name(section)))

    # W dziale najpierw wizytówka (notatka o nazwie katalogu), potem reszta alfabetycznie.
    return [
        (
            section,
            sorted(groups[section], key=lambda p: (p.stem != section, pl_sort_key(p.title))),
        )
        for section in sorted(groups, key=order)
    ]


def plural_pages(n: int) -> str:
    return f"{n} {plural(n, 'strona', 'strony', 'stron')}"


def tree_html(current: Page | None, root: str) -> str:
    """Menu boczne: działy jako rozwijane gałęzie. Rozwinięty jest tylko dział bieżącej strony
    (reszta dosypuje się w przeglądarce z assets/nav.js), dzięki czemu HTML strony nie rośnie
    razem z liczbą notatek."""
    out = []
    for i, (section, group) in enumerate(SITE_GROUPS):
        is_current = current is not None and current.section == section
        items = ""
        if is_current:
            rows = []
            for p in group:
                mark = ' aria-current="page"' if p is current else ""
                rows.append(f'<li><a href="{root}{p.url}"{mark}>{esc(p.title)}</a></li>')
            items = "".join(rows)
        open_attr = " open" if is_current else ""
        lazy = "" if is_current else " data-lazy"
        out.append(
            f'<details class="tree-sec" data-i="{i}" data-c="{i % SECTION_COLORS}"{open_attr}>'
            f'<summary><span class="dot"></span><span class="sec-name">{esc(section_name(section))}</span>'
            f'<span class="count">{len(group)}</span></summary><ul{lazy}>{items}</ul></details>'
        )
    return "\n".join(out)


def topbar(root: str, crumbs: list[tuple[str, str]]) -> str:
    parts = []
    for i, (label, href) in enumerate(crumbs):
        last = i == len(crumbs) - 1
        if last or not href:
            parts.append(f'<span class="crumb" aria-current="page">{esc(label)}</span>')
        else:
            parts.append(f'<a class="crumb" href="{href}">{esc(label)}</a>')
    trail = '<span class="sep" aria-hidden="true">/</span>'.join(parts)
    return f"""<header class="topbar">
<button type="button" class="icon-btn menu-btn" data-open="sidebar" aria-label="Menu">{icon("menu")}</button>
<a class="brand brand-compact" href="{root}index.html">{BRAND_MARK}</a>
<nav class="crumbs" aria-label="Położenie">{trail}</nav>
<div class="top-actions">
<button type="button" class="icon-btn" data-open="palette" aria-label="Szukaj (Ctrl+K)" title="Szukaj (Ctrl+K)">{icon("search")}</button>
<button type="button" class="icon-btn" data-toggle="appearance" aria-label="Wygląd" title="Wygląd">{icon("text")}</button>
<button type="button" class="icon-btn rail-btn" data-open="rail" aria-label="Na tej stronie i powiązania" title="Na tej stronie">{icon("toc")}</button>
</div>
<div class="progress" aria-hidden="true"><i></i></div>
</header>"""


def sidebar(root: str, current: Page | None) -> str:
    return f"""<aside class="sidebar" id="sidebar" aria-label="Menu serwisu">
<div class="sb-head">
<a class="brand" href="{root}index.html">{BRAND_MARK}<span class="brand-name">{esc(SITE_TITLE)}</span></a>
<button type="button" class="icon-btn sb-close" data-close="sidebar" aria-label="Zamknij menu">{icon("close")}</button>
</div>
<button type="button" class="sb-search" data-open="palette">{icon("search")}<span>Szukaj</span><kbd>Ctrl K</kbd></button>
<nav class="tree" aria-label="Działy">
{tree_html(current, root)}
</nav>
<div class="sb-foot">
<a href="{root}wszystkie.html">Wszystkie strony</a>
<a href="{root}ostatnie-zmiany.html">Ostatnie zmiany</a>
<button type="button" class="link-btn" data-random>{icon("shuffle")}Losowa strona</button>
</div>
</aside>"""


def radio_group(key: str, label: str, options: list[tuple[str, str]]) -> str:
    items = "\n".join(
        f'<label><input type="radio" name="{key}" value="{value}" data-setting="{key}"><span>{esc(text)}</span></label>'
        for value, text in options
    )
    return f'<fieldset class="seg">\n<legend>{esc(label)}</legend>\n<div class="seg-row">{items}</div>\n</fieldset>'


def appearance_panel() -> str:
    cards = "\n".join(
        f'<label class="skin-card" style="--sw-bg:{s["sw"][0]};--sw-ink:{s["sw"][1]};--sw-accent:{s["sw"][2]}">'
        f'<input type="radio" name="skin" value="{s["id"]}" data-setting="skin">'
        f'<span class="skin-sw" aria-hidden="true"><i></i><i></i><i></i></span>'
        f'<span class="skin-txt"><b>{esc(s["name"])}</b><small>{esc(s["note"])}</small></span></label>'
        for s in SKINS
    )
    groups = "\n".join(
        [
            radio_group("theme", "Kolor", [("auto", "Auto"), ("light", "Jasny"), ("dark", "Ciemny")]),
            radio_group("text", "Tekst", [("small", "Mały"), ("standard", "Średni"), ("large", "Duży")]),
            radio_group("width", "Szerokość", [("standard", "Wąska"), ("wide", "Szeroka")]),
        ]
    )
    return f"""<aside class="popover appearance-panel" aria-label="Wygląd">
<div class="panel-head"><span class="panel-title">Wygląd</span><button type="button" class="icon-btn" data-close="appearance" aria-label="Zamknij">{icon("close")}</button></div>
<fieldset class="skins"><legend>Wariant</legend>
{cards}
</fieldset>
{groups}
</aside>
"""


def palette_dialog() -> str:
    return f"""<div class="palette" id="palette" hidden>
<div class="palette-scrim" data-close="palette"></div>
<div class="palette-box" role="dialog" aria-modal="true" aria-label="Szukaj w serwisie">
<div class="palette-input">{icon("search")}<input type="search" id="palette-q" placeholder="Szukaj stron i treści" aria-label="Szukaj w serwisie" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></div>
<ul class="palette-list" id="palette-list" role="listbox"></ul>
<div class="palette-foot"><span><kbd>↑</kbd><kbd>↓</kbd> wybór</span><span><kbd>Enter</kbd> otwórz</span><span><kbd>/</kbd> lub <kbd>Ctrl K</kbd> w każdej chwili</span></div>
</div>
</div>
"""


def rail_links(heading: str, pages: list[Page], root: str, kind: str) -> str:
    if not pages:
        return ""
    items = "\n".join(
        f'<li><a class="wikilink" href="{root}{p.url}">{esc(p.title)}</a></li>'
        for p in sorted(pages, key=lambda p: pl_sort_key(p.title))
    )
    return (
        f'<section class="rail-block rail-links" data-kind="{kind}">'
        f'<h2 class="rail-title">{heading} <span class="count">{len(pages)}</span></h2>\n<ul>\n{items}\n</ul></section>\n'
    )


def rail_panel(toc: str, backlinks: list[Page], outgoing: list[Page], root: str, graph: bool) -> str:
    toc_block = (
        f'<section class="rail-block toc-block"><h2 class="rail-title">Na tej stronie</h2>\n'
        f'<nav class="toc" aria-label="Spis treści">\n{toc}</nav></section>\n'
        if toc
        else ""
    )
    graph_block = (
        '<section class="rail-block graph-block" data-graph hidden><h2 class="rail-title">Powiązania</h2>'
        '<div class="graph" role="img" aria-label="Mapa linków wokół tej strony"></div>'
        '<p class="graph-legend"><span class="lg-out">linkuje do</span><span class="lg-in">linkują tutaj</span></p></section>\n'
        if graph
        else ""
    )
    body = (
        toc_block
        + graph_block
        + rail_links("Linkują tutaj", backlinks, root, "in")
        + rail_links("Linkuje do", outgoing, root, "out")
    )
    if not body:
        return ""
    return f"""<aside class="rail" id="rail" aria-label="Spis treści i powiązania">
<div class="rail-head"><span class="panel-title">Na tej stronie</span><button type="button" class="icon-btn" data-close="rail" aria-label="Zamknij">{icon("close")}</button></div>
{body}</aside>
"""


def page_shell(
    title: str,
    main: str,
    *,
    root: str = "",
    crumbs: list[tuple[str, str]] | None = None,
    current: Page | None = None,
    rail: str = "",
    author: str = "",
    kind: str = "page",
) -> str:
    author_meta = f'<meta name="author" content="{esc(author)}">\n' if author else ""
    crumbs = crumbs if crumbs is not None else [(SITE_TITLE, "")]
    section = current.section if current else ""
    body_color = f' data-c="{section_index(section) % SECTION_COLORS}"' if current else ""
    return f"""<!doctype html>
<html lang="pl" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
{author_meta}<script>{BOOT_SCRIPT}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{KATEX_URL}/katex.min.css">
<script defer src="{KATEX_URL}/katex.min.js"></script>
<link rel="stylesheet" href="{root}assets/style.css">
<link rel="stylesheet" href="{root}assets/skins.css">
<script defer src="{root}assets/nav.js"></script>
<script defer src="{root}assets/site.js"></script>
</head>
<body data-root="{esc(root)}" data-kind="{kind}" data-page="{esc(current.stem if current else '')}" data-section="{esc(section)}"{body_color}>
<a class="skip-link" href="#main">Przejdź do treści</a>
<div class="app">
{sidebar(root, current)}
<div class="scrim" data-close="sidebar rail"></div>
<div class="main-col">
{topbar(root, crumbs)}
<div class="content-row{' has-rail' if rail else ''}">
<main class="page" id="main">
{main}
</main>
{rail}</div>
</div>
</div>
{appearance_panel()}{palette_dialog()}<noscript><p class="noscript">Menu, wyszukiwarka i wzory wymagają JavaScriptu. Spis stron jest na stronie <a href="{root}wszystkie.html">Wszystkie strony</a>.</p></noscript>
</body>
</html>
"""


def page_tabs(page: Page, active: str) -> str:
    if active == "page":
        left = '<a class="tab" aria-current="page" href="#top">Strona</a>'
        right = f'<a class="tab" href="historia/{page.url}">Historia</a>' if page.history else ""
    else:
        left = f'<a class="tab" href="../{page.url}">Strona</a>'
        right = '<a class="tab" aria-current="page" href="#top">Historia</a>'
    return f'<nav class="view-tabs" aria-label="Widok">{left}{right}</nav>\n'


def byline(page: Page, root: str = "") -> str:
    """Wiersz pod tytułem: dział, data ostatniej zmiany, czas czytania. W wariancie „Biuro” wygląda
    jak pola formularza (etykiety z data-k), w pozostałych jak zwykła linia z metadanymi."""
    items = []
    if page.section:
        items.append(
            f'<span class="by-item by-section" data-k="Dział" data-c="{section_index(page.section) % SECTION_COLORS}">'
            f'<a href="{section_url(page.section, root)}">{esc(section_name(page.section))}</a></span>'
        )
    if page.history:
        items.append(
            f'<span class="by-item" data-k="Zmieniono"><time datetime="{page.history.last}">{page.history.last}</time></span>'
        )
    if page.words:
        minutes = max(1, round(page.words / 160))
        items.append(f'<span class="by-item" data-k="Czytanie">{minutes} min</span>')
    return f'<p class="byline">{"".join(items)}</p>\n' if items else ""


def page_header(title_html: str, *, tabs: str = "", meta: str = "", lead: str = "") -> str:
    return f'<header class="page-header" id="top">\n{title_html}\n{meta}{tabs}{lead}</header>\n'


def pager(page: Page, group: list[Page]) -> str:
    i = next((k for k, p in enumerate(group) if p is page), -1)
    if i < 0 or len(group) < 2:
        return ""
    prev_p = group[i - 1] if i > 0 else None
    next_p = group[i + 1] if i + 1 < len(group) else None
    if not prev_p and not next_p:
        return ""

    def card(p: Page | None, rel: str, label: str, arrow: str) -> str:
        if p is None:
            return '<span class="pager-empty"></span>'
        return (
            f'<a class="pager-{rel}" rel="{rel}" href="{p.url}">'
            f'<span class="pager-k">{arrow if rel == "prev" else ""}{label}{arrow if rel == "next" else ""}</span>'
            f'<span class="pager-t">{esc(p.title)}</span></a>'
        )

    return (
        f'<nav class="pager" aria-label="Sąsiednie strony w dziale {esc(section_name(page.section))}">'
        f'{card(prev_p, "prev", "Poprzednia", icon("prev"))}{card(next_p, "next", "Następna", icon("next"))}</nav>\n'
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
    group = next((g for s, g in SITE_GROUPS if s == page.section), [])
    main = "".join(
        [
            page_header(title_html, meta=byline(page), tabs=page_tabs(page, "page")),
            f'<article class="content">\n{body}</article>\n',
            pager(page, group),
            page_footer(page),
        ]
    )
    crumbs = [(SITE_TITLE, "index.html")]
    if page.section:
        crumbs.append((section_name(page.section), section_url(page.section)))
    crumbs.append((page.title, ""))
    return page_shell(
        f"{page.title} – {SITE_TITLE}",
        main,
        crumbs=crumbs,
        current=page,
        rail=rail_panel(build_toc(page.tokens), backlinks, outgoing, "", graph=True),
        author=", ".join(page.history.authors) if page.history else "",
        kind="note",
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
        meta=byline(page, "../"),
        tabs=page_tabs(page, "history"),
    )
    main = f"""{header}<article class="content">
<div class="table-wrap"><table class="data-table">
<thead><tr><th>Data</th><th>Autor</th><th>Opis</th><th>Commit</th></tr></thead>
<tbody>
{rows}
</tbody>
</table></div>
</article>"""
    crumbs = [(SITE_TITLE, "../index.html")]
    if page.section:
        crumbs.append((section_name(page.section), section_url(page.section, "../")))
    crumbs += [(page.title, f"../{page.url}"), ("Historia", "")]
    return page_shell(f"Historia: {page.title} – {SITE_TITLE}", main, root="../", crumbs=crumbs, current=page, kind="history")


def simple_page(title: str, h1: str, content: str, lead: str = "", kind: str = "list") -> str:
    lead_html = f'<p class="lead">{lead}</p>\n' if lead else ""
    main = f'{page_header(f"<h1>{esc(h1)}</h1>", lead=lead_html)}<article class="content">\n{content}</article>'
    return page_shell(title, main, crumbs=[(SITE_TITLE, "index.html"), (h1, "")], kind=kind)


def page_card_list(pages: list[Page], root: str = "") -> str:
    return "\n".join(
        f'<li><a class="wikilink" href="{root}{p.url}">{esc(p.title)}</a></li>' for p in pages
    )


def render_index(pages: list[Page]) -> str:
    """Strona główna: tytuł, wyszukiwarka, kafelki działów i ostatnio zmienione strony."""
    histories = [p.history for p in pages if p.history]
    authors = {a for h in histories for a in h.authors}
    facts = [plural_pages(len(pages)), f"{len(SITE_GROUPS)} {plural(len(SITE_GROUPS), 'dział', 'działy', 'działów')}"]
    if authors:
        facts.append(f"{len(authors)} {plural(len(authors), 'autor', 'autorzy', 'autorów')}")
    if histories:
        facts.append(f"ostatnia zmiana {max(h.last for h in histories)}")

    cards = []
    for i, (section, group) in enumerate(SITE_GROUPS):
        shown = [p for p in group if p.stem != section][:7] or group[:1]  # sama wizytówka, gdy dział nie ma innych stron
        more = max(0, len([p for p in group if p.stem != section]) - len(shown))
        more_html = (
            f'<a class="card-more" href="{section_url(section)}">i {more} więcej</a>'
            if more
            else ""
        )
        cards.append(
            f'<section class="home-card" data-c="{i % SECTION_COLORS}">'
            f'<h2><a href="{section_url(section)}"><span class="dot"></span>{esc(section_name(section))}</a>'
            f'<span class="count">{len(group)}</span></h2>\n'
            f"<ul>\n{page_card_list(shown)}\n</ul>{more_html}</section>\n"
        )

    recent = sorted((p for p in pages if p.history), key=lambda p: (p.history.last, p.history.commits[0].hash), reverse=True)[:6]  # type: ignore[union-attr]
    recent_html = ""
    if recent:
        rows = "\n".join(
            f'<li><a class="wikilink" href="{p.url}">{esc(p.title)}</a><time datetime="{p.history.last}">{p.history.last}</time></li>'  # type: ignore[union-attr]
            for p in recent
        )
        recent_html = (
            f'<section class="home-recent"><h2>Ostatnio zmienione</h2>\n<ul>\n{rows}\n</ul>'
            f'<a class="card-more" href="ostatnie-zmiany.html">Wszystkie zmiany</a></section>\n'
        )

    main = (
        f'<header class="page-header home-header" id="top">\n'
        f'<p class="facts">{" · ".join(facts)}</p>\n'
        f"<h1>{esc(SITE_TITLE)}</h1>\n"
        f'<button type="button" class="home-search" data-open="palette">{icon("search")}<span>Szukaj stron i treści</span><kbd>Ctrl K</kbd></button>\n'
        f"</header>\n"
        f'<div class="home-grid">\n{"".join(cards)}</div>\n{recent_html}'
    )
    return page_shell(SITE_TITLE, main, crumbs=[(SITE_TITLE, "")], kind="home")


def render_all_pages(pages: list[Page]) -> str:
    blocks = [
        '<div class="filter"><input type="search" id="page-filter" placeholder="Filtruj listę" '
        'aria-label="Filtruj listę stron" autocomplete="off"></div>\n'
    ]
    for i, (section, group) in enumerate(SITE_GROUPS):
        blocks.append(
            f'<section class="all-sec" id="{section_id(section)}" data-c="{i % SECTION_COLORS}">'
            f'<h2><span class="dot"></span>{esc(section_name(section))}<span class="count">{len(group)}</span></h2>\n'
            f"<ul>\n{page_card_list(group)}\n</ul></section>\n"
        )
    blocks.append('<p class="empty-note" hidden>Żadna strona nie pasuje do filtra.</p>\n')
    return simple_page(
        f"Wszystkie strony – {SITE_TITLE}",
        "Wszystkie strony",
        "".join(blocks),
        lead=plural_pages(len(pages)) + " w " + f"{len(SITE_GROUPS)} {plural(len(SITE_GROUPS), 'dziale', 'działach', 'działach')}.",
        kind="all",
    )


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
    table = f"""<div class="table-wrap"><table class="data-table">
<thead><tr><th>Data</th><th>Strona</th><th>Autor</th><th>Opis ostatniej zmiany</th></tr></thead>
<tbody>
{rows}
</tbody>
</table></div>
"""
    return simple_page(f"Ostatnie zmiany – {SITE_TITLE}", "Ostatnie zmiany", table, kind="recent")


def build_nav_data(pages: list[Page], links: dict[str, set[str]]) -> tuple[str, str]:
    """Dane dla przeglądarki: nav.js (tytuły, działy, pierwsze zdania, linki; mały, ładowany zawsze)
    i search.js (pełny tekst; ładowany dopiero przy pierwszym szukaniu). Oba jako zwykłe skrypty,
    a nie JSON pobierany przez fetch, żeby serwis działał też otwarty z dysku (file://)."""
    ordered = [p for _, group in SITE_GROUPS for p in group]
    position = {p.stem: i for i, p in enumerate(ordered)}
    sections = [
        {"k": section, "n": section_name(section), "h": SECTION_HOME.get(section, ""), "c": len(group)}
        for section, group in SITE_GROUPS
    ]
    entries = []
    for p in ordered:
        entries.append(
            {
                "t": p.title,
                "u": p.url,
                "s": section_index(p.section),
                "e": p.excerpt,
                "o": sorted(position[s] for s in links.get(p.stem, ()) if s in position),
            }
        )
    nav = {"site": SITE_TITLE, "sections": sections, "pages": entries}
    nav_js = "window.WIKI=" + json.dumps(nav, ensure_ascii=False, separators=(",", ":")) + ";\n"
    text = [p.text[:SEARCH_TEXT_LIMIT] for p in ordered]
    search_js = "window.WIKI_TEXT=" + json.dumps(text, ensure_ascii=False, separators=(",", ":")) + ";\n"
    return nav_js, search_js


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
        page.words = len(page.text.split())
        page.history = read_history(git, page.rel)
        if page.history is None:
            warn(f"{page.rel}: brak historii w gicie (plik nie jest jeszcze zacommitowany)")

    SECTION_FROM_PAGES.clear()
    SECTION_FROM_PAGES.update({p.section: p.title for p in pages if p.section and p.stem == p.section})
    SECTION_HOME.clear()
    SECTION_HOME.update({p.section: p.url for p in pages if p.section and p.stem == p.section})
    SITE_GROUPS[:] = group_by_section(pages)

    # Faza 2: render HTML i zbieranie linków.
    for page in pages:
        page.html = inline_page_numbers(md.renderer.render(page.tokens, md.options, page.env))
        page.excerpt = build_excerpt(md, page, index)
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
    files["assets/nav.js"], files["assets/search.js"] = build_nav_data(
        pages, {p.stem: set(p.env["links"]) for p in pages}
    )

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
