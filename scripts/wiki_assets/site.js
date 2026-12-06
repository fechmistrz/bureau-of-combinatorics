/* Skrypt serwisu: menu z działami, paleta Ctrl+K, podgląd linków, mapa linków, spis treści,
   wzory (KaTeX) i okienko „Wygląd”. Dane o stronach pochodzą z assets/nav.js (window.WIKI),
   pełny tekst z assets/search.js (window.WIKI_TEXT, ładowany przy pierwszym szukaniu).
   Oba to zwykłe skrypty, a nie fetch, więc wszystko działa też przy otwarciu z dysku (file://). */
(function () {
  "use strict";

  const html = document.documentElement;
  const body = document.body;
  const root = body.getAttribute("data-root") || "";
  const W = window.WIKI || { sections: [], pages: [] };
  const $ = (sel, ctx) => (ctx || document).querySelector(sel);
  const $$ = (sel, ctx) => Array.from((ctx || document).querySelectorAll(sel));
  const SVG = "http://www.w3.org/2000/svg";

  const store = {
    get(key) { try { return localStorage.getItem("wiki-" + key); } catch (e) { return null; } },
    set(key, value) { try { localStorage.setItem("wiki-" + key, value); } catch (e) { /* tryb prywatny */ } },
  };
  const fold = (text) => text.toLowerCase().replace(/ł/g, "l").normalize("NFD").replace(/[̀-ͯ]/g, "");
  const esc = (text) => text.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const urlOf = (href) => (href || "").split("#")[0].replace(/^(\.\.\/)+/, "").replace(/^historia\//, "");
  const byUrl = {};
  W.pages.forEach((page, i) => { byUrl[page.u] = i; });
  const currentUrl = body.getAttribute("data-page") ? body.getAttribute("data-page") + ".html" : "";
  const currentIndex = currentUrl in byUrl ? byUrl[currentUrl] : -1;

  // --- Wygląd: wariant, kolor, rozmiar tekstu, szerokość -------------------------------------
  // Wartości trafiają do atrybutów data-* na <html> (patrz BOOT_SCRIPT w render_wiki.py i skins.css).
  $$("input[data-setting]").forEach((input) => {
    const key = input.getAttribute("data-setting");
    input.checked = html.dataset[key] === input.value;
    input.addEventListener("change", () => {
      if (!input.checked) return;
      html.dataset[key] = input.value;
      store.set(key, input.value);
      if (key === "skin") {
        const link = $("#skin-fonts");
        if (link && window.WIKI_FONTS && window.WIKI_FONTS[input.value]) link.href = window.WIKI_FONTS[input.value];
      }
      if (key === "theme") {
        const dark = input.value === "dark" || (input.value === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
        html.dataset.mode = dark ? "dark" : "light";
      }
    });
  });

  // --- Szuflady i okna: menu, prawy panel, wygląd, paleta ------------------------------------
  const palette = $("#palette");
  const paletteInput = $("#palette-q");
  const paletteList = $("#palette-list");

  function setPanel(name, on) {
    if (name === "palette") {
      palette.hidden = !on;
      html.dataset.palette = on ? "on" : "off";
      if (on) { paletteInput.value = ""; renderPalette(""); paletteInput.focus(); }
      return;
    }
    html.dataset[name] = on ? "on" : "off";
    if (on && name === "sidebar") html.dataset.rail = "off";
    if (on && name === "rail") html.dataset.sidebar = "off";
  }
  $$("[data-open]").forEach((el) => el.addEventListener("click", () => setPanel(el.getAttribute("data-open"), true)));
  $$("[data-close]").forEach((el) => el.addEventListener("click", () => {
    el.getAttribute("data-close").split(" ").forEach((name) => setPanel(name, false));
  }));
  $$("[data-toggle]").forEach((el) => el.addEventListener("click", (event) => {
    event.stopPropagation();
    const name = el.getAttribute("data-toggle");
    setPanel(name, html.dataset[name] !== "on");
  }));
  document.addEventListener("click", (event) => {
    if (html.dataset.appearance !== "on") return;
    if (event.target.closest(".appearance-panel") || event.target.closest("[data-toggle='appearance']")) return;
    setPanel("appearance", false);
  });
  // Po wybraniu strony z menu na wąskim ekranie szuflada zamyka się sama.
  $$(".sidebar a, .rail a").forEach((a) => a.addEventListener("click", () => { setPanel("sidebar", false); setPanel("rail", false); }));
  $$("[data-print]").forEach((a) => a.addEventListener("click", (event) => { event.preventDefault(); window.print(); }));

  document.addEventListener("keydown", (event) => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(event.target.tagName) || event.target.isContentEditable;
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      setPanel("palette", html.dataset.palette !== "on");
    } else if (event.key === "/" && !typing && html.dataset.palette !== "on") {
      event.preventDefault();
      setPanel("palette", true);
    } else if (event.key === "Escape") {
      if (html.dataset.palette === "on") setPanel("palette", false);
      else ["appearance", "sidebar", "rail"].forEach((name) => setPanel(name, false));
      hideCard();
    }
  });

  // --- Wzory (KaTeX) ------------------------------------------------------------------------
  function renderMath(container) {
    if (typeof katex === "undefined") return;
    $$(".math", container).forEach((el) => {
      if (el.dataset.done) return;
      el.dataset.done = "1";
      katex.render(el.textContent, el, { displayMode: el.classList.contains("block"), throwOnError: false });
    });
  }
  renderMath(document);

  // --- Menu boczne: działy rozwijane, strony dosypywane z nav.js ----------------------------
  const tree = $(".tree");
  const openKeys = new Set(JSON.parse(store.get("tree") || "[]"));

  function fillSection(details) {
    const list = $("ul", details);
    if (!list || !list.hasAttribute("data-lazy")) return;
    list.removeAttribute("data-lazy");
    const section = +details.getAttribute("data-i");
    list.innerHTML = W.pages
      .filter((p) => p.s === section)
      .map((p) => `<li><a href="${root}${p.u}">${esc(p.t)}</a></li>`)
      .join("");
  }
  if (tree) {
    $$(".tree-sec", tree).forEach((details) => {
      const section = W.sections[+details.getAttribute("data-i")];
      if (section && openKeys.has(section.k) && !details.open) details.open = true;
      if (details.open) fillSection(details);
      details.addEventListener("toggle", () => {
        if (details.open) fillSection(details);
        if (!section) return;
        details.open ? openKeys.add(section.k) : openKeys.delete(section.k);
        store.set("tree", JSON.stringify(Array.from(openKeys)));
      });
    });
    const sidebarEl = $(".sidebar");
    try { sidebarEl.scrollTop = +sessionStorage.getItem("wiki-sbscroll") || 0; } catch (e) { /* brak sessionStorage */ }
    window.addEventListener("pagehide", () => { try { sessionStorage.setItem("wiki-sbscroll", String(sidebarEl.scrollTop)); } catch (e) { /* brak */ } });
    const here = $("a[aria-current='page']", tree);
    if (here) {
      const r = here.getBoundingClientRect();
      if (r.bottom > window.innerHeight - 60 || r.top < 60) here.scrollIntoView({ block: "center" });
    }
  }

  const random = $("[data-random]");
  if (random) {
    random.addEventListener("click", () => {
      const choices = W.pages.map((p, i) => i).filter((i) => i !== currentIndex);
      if (choices.length) window.location.href = root + W.pages[choices[Math.floor(Math.random() * choices.length)]].u;
    });
  }

  // Ostatnio oglądane strony (do pustej palety).
  const recent = JSON.parse(store.get("recent") || "[]");
  if (currentUrl && body.getAttribute("data-kind") === "note") {
    const next = [currentUrl].concat(recent.filter((u) => u !== currentUrl)).slice(0, 8);
    store.set("recent", JSON.stringify(next));
  }

  // --- Pasek postępu czytania i spis treści ------------------------------------------------
  const bar = $(".progress i");
  const tocLinks = $$(".toc a[href^='#']");
  const byId = {};
  tocLinks.forEach((a) => { byId[decodeURIComponent(a.getAttribute("href").slice(1))] = a; });
  const headings = $$(".content h2[id], .content h3[id]").filter((h) => byId[h.id]);
  let ticking = false;
  function onScroll() {
    ticking = false;
    if (bar) {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = "scaleX(" + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ")";
    }
    if (tocLinks.length) {
      let current = byId.top;
      headings.forEach((h) => { if (h.getBoundingClientRect().top <= 90) current = byId[h.id]; });
      tocLinks.forEach((a) => a.classList.toggle("active", a === current));
    }
  }
  window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  // Linki do sekcji (znaczek # przy najechaniu na nagłówek).
  $$(".content h2[id], .content h3[id], .content h4[id]").forEach((h) => {
    const a = document.createElement("a");
    a.className = "anchor";
    a.href = "#" + h.id;
    a.textContent = "#";
    a.setAttribute("aria-label", "Link do tej sekcji");
    h.insertBefore(a, h.firstChild);
  });

  // --- Podgląd linku po najechaniu: tytuł, dział i pierwsze zdania -------------------------
  const card = document.createElement("div");
  card.className = "hovercard";
  card.setAttribute("role", "tooltip");
  document.body.appendChild(card);
  let cardTimer = 0;
  let cardFor = null;

  function hideCard() {
    clearTimeout(cardTimer);
    card.classList.remove("show");
    cardFor = null;
  }
  function placeCard(anchor) {
    const r = anchor.getBoundingClientRect();
    const w = card.offsetWidth;
    const h = card.offsetHeight;
    let left = Math.max(8, Math.min(window.innerWidth - w - 8, r.left));
    let top = r.bottom + 8;
    if (top + h > window.innerHeight - 8 && r.top - h - 8 > 8) top = r.top - h - 8;
    card.style.left = left + "px";
    card.style.top = top + "px";
  }
  function showCard(anchor, content) {
    card.innerHTML = content;
    renderMath(card);
    card.classList.add("show");
    placeCard(anchor);
    cardFor = anchor;
  }
  function pageCard(index) {
    const p = W.pages[index];
    const sec = W.sections[p.s];
    const incoming = W.pages.reduce((n, q) => n + (q.o.indexOf(index) >= 0 ? 1 : 0), 0);
    const foot = incoming ? `<p class="hc-foot">${incoming} ${incoming === 1 ? "link wstecz" : "linków wstecz"}</p>` : "";
    return (
      `<div class="hc-sec" data-c="${p.s % 8}"><span class="dot"></span>${esc(sec ? sec.n : "")}</div>` +
      `<p class="hc-title">${esc(p.t)}</p>` + (p.e ? `<p class="hc-text">${p.e}</p>` : "") + foot
    );
  }
  if (matchMedia("(hover: hover)").matches) {
    document.addEventListener("mouseover", (event) => {
      const link = event.target.closest("a.wikilink[href], .footnote-ref a");
      if (!link || link === cardFor) return;
      let content = "";
      if (link.closest(".footnote-ref")) {
        const note = document.getElementById(decodeURIComponent((link.getAttribute("href") || "").slice(1)));
        if (!note) return;
        const clone = note.cloneNode(true);
        $$(".footnote-backref", clone).forEach((el) => el.remove());
        content = `<p class="hc-sec">Przypis</p><div class="hc-text">${clone.innerHTML}</div>`;
      } else {
        const index = byUrl[urlOf(link.getAttribute("href"))];
        if (index === undefined || index === currentIndex && !(link.getAttribute("href") || "").includes("#")) return;
        content = pageCard(index);
      }
      clearTimeout(cardTimer);
      cardTimer = setTimeout(() => showCard(link, content), 220);
    });
    document.addEventListener("mouseout", (event) => {
      if (event.target.closest("a.wikilink[href], .footnote-ref a")) hideCard();
    });
    document.addEventListener("scroll", hideCard, { passive: true });
  }

  // --- Mapa linków wokół bieżącej strony ----------------------------------------------------
  const graphBlock = $("[data-graph]");
  if (graphBlock && currentIndex >= 0) {
    const out = new Set(W.pages[currentIndex].o);
    const into = new Set();
    W.pages.forEach((p, i) => { if (i !== currentIndex && p.o.indexOf(currentIndex) >= 0) into.add(i); });
    const ids = Array.from(new Set(Array.from(out).concat(Array.from(into))));
    if (ids.length) {
      const cap = 12;
      ids.sort((a, b) => (into.has(b) && out.has(b) ? 1 : 0) - (into.has(a) && out.has(a) ? 1 : 0));
      const shown = ids.slice(0, cap);
      const hidden = ids.length - shown.length;
      const cx = 150, cy = 128, rx = 56, ry = 88;
      const svg = document.createElementNS(SVG, "svg");
      svg.setAttribute("viewBox", "0 0 300 256");
      const make = (name, attrs) => {
        const el = document.createElementNS(SVG, name);
        Object.keys(attrs).forEach((k) => el.setAttribute(k, attrs[k]));
        return el;
      };
      const clip = (s) => (s.length > 15 ? s.slice(0, 14) + "…" : s);
      const lines = make("g", {});
      const nodes = make("g", {});
      shown.forEach((id, k) => {
        const angle = -Math.PI / 2 + (2 * Math.PI * k) / shown.length;
        const cos = Math.cos(angle);
        const sin = Math.sin(angle);
        const x = cx + rx * cos;
        const y = cy + ry * sin;
        lines.appendChild(make("line", { x1: cx, y1: cy, x2: x.toFixed(1), y2: y.toFixed(1), class: out.has(id) ? "out" : "in" }));
        const g = make("a", { href: root + W.pages[id].u, class: "node", "data-c": String(W.pages[id].s % 8) });
        const title = make("title", {});
        title.textContent = W.pages[id].t;
        g.appendChild(title);
        g.appendChild(make("circle", { cx: x.toFixed(1), cy: y.toFixed(1), r: 5.5 }));
        // Etykieta na zewnątrz okręgu: po bokach obok punktu, u góry i na dole nad lub pod nim.
        const side = Math.abs(cos) > 0.35;
        const label = make("text", {
          x: (x + (side ? (cos > 0 ? 10 : -10) : 0)).toFixed(1),
          y: (y + (side ? 3.5 : sin > 0 ? 17 : -10)).toFixed(1),
          "text-anchor": side ? (cos > 0 ? "start" : "end") : "middle",
        });
        label.textContent = clip(W.pages[id].t);
        g.appendChild(label);
        nodes.appendChild(g);
      });
      const self = make("g", { class: "node self" });
      self.appendChild(make("circle", { cx, cy, r: 8 }));
      const selfLabel = make("text", { x: cx, y: cy + 21, "text-anchor": "middle" });
      selfLabel.textContent = clip(W.pages[currentIndex].t);
      self.appendChild(selfLabel);
      svg.appendChild(lines);
      svg.appendChild(nodes);
      svg.appendChild(self);
      if (hidden > 0) {
        const more = make("text", { x: 292, y: 250, "text-anchor": "end" });
        more.setAttribute("style", "font:500 11px sans-serif;fill:var(--faint)");
        more.textContent = "+" + hidden + " więcej";
        svg.appendChild(more);
      }
      $(".graph", graphBlock).appendChild(svg);
      graphBlock.hidden = false;
      // Etykiety skracamy do miejsca, jakie mają w obrazku (zależy od kroju pisma wariantu).
      $$("text", svg).forEach((label) => {
        if (label.classList.contains("more") || !label.getComputedTextLength) return;
        const x = +label.getAttribute("x");
        const anchor = label.getAttribute("text-anchor");
        const room = anchor === "start" ? 300 - x - 4 : anchor === "end" ? x - 4 : 2 * Math.min(x, 300 - x) - 8;
        let text = label.textContent;
        while (text.length > 4 && label.getComputedTextLength() > room) {
          text = text.replace(/…$/, "").slice(0, -1) + "…";
          label.textContent = text;
        }
      });
    }
  }

  // --- Paleta wyszukiwania (Ctrl+K) ---------------------------------------------------------
  let folded = null;
  let textRequested = false;
  let items = [];
  let selected = 0;

  const waiters = [];
  function withText(done) {
    if (folded) { done(); return; }
    waiters.push(done);
    if (textRequested) return;
    textRequested = true;
    const script = document.createElement("script");
    script.src = root + "assets/search.js";
    const ready = (data) => { folded = data; waiters.splice(0).forEach((fn) => fn()); };
    script.onload = () => ready((window.WIKI_TEXT || []).map(fold));
    script.onerror = () => ready([]);
    document.head.appendChild(script);
  }

  function titleScore(page, words, fq) {
    const f = page.f || (page.f = fold(page.t));
    if (!words.every((w) => f.indexOf(w) >= 0)) {
      if (words.length === 1 && fq.length >= 2) {  // dopasowanie „rozrzucone”, np. „lfb” dla „Liczby Fibonacciego”
        let at = 0;
        for (const ch of fq) { at = f.indexOf(ch, at); if (at < 0) return -1; at++; }
        return 4;
      }
      return -1;
    }
    if (f.indexOf(fq) === 0) return 0;
    if (f.indexOf(" " + fq) >= 0) return 1;
    return 2;
  }

  function highlight(text, foldedText, words) {
    const marks = [];
    words.forEach((w) => {
      let at = foldedText.indexOf(w);
      while (at >= 0 && marks.length < 40) { marks.push([at, at + w.length]); at = foldedText.indexOf(w, at + w.length); }
    });
    marks.sort((a, b) => a[0] - b[0]);
    let out = "";
    let pos = 0;
    marks.forEach(([s, e]) => {
      if (s < pos) return;
      out += esc(text.slice(pos, s)) + "<mark>" + esc(text.slice(s, e)) + "</mark>";
      pos = e;
    });
    return out + esc(text.slice(pos));
  }

  function itemHtml(index, snippet) {
    const p = W.pages[index];
    const sec = W.sections[p.s];
    return (
      `<li role="option"><a href="${root}${p.u}"><span class="pl-row"><span class="pl-title">${esc(p.t)}</span>` +
      `<span class="pl-sec">${esc(sec ? sec.n : "")}</span></span>${snippet ? `<span class="pl-snip">${snippet}</span>` : ""}</a></li>`
    );
  }

  function draw(parts) {
    paletteList.innerHTML = parts.join("");
    items = $$("a", paletteList);
    selected = 0;
    mark();
  }
  function mark() {
    items.forEach((a, i) => a.classList.toggle("sel", i === selected));
    if (items[selected]) items[selected].scrollIntoView({ block: "nearest" });
  }

  function renderPalette(query) {
    const q = query.trim();
    if (!q) {
      const parts = [];
      const seen = recent.filter((u) => u !== currentUrl && u in byUrl).slice(0, 6);
      if (seen.length) {
        parts.push('<li class="group">Ostatnio oglądane</li>');
        seen.forEach((u) => parts.push(itemHtml(byUrl[u], "")));
      }
      parts.push('<li class="group">Działy</li>');
      W.sections.forEach((s, i) => {
        const href = s.h ? root + s.h : root + "wszystkie.html";
        parts.push(`<li role="option"><a href="${href}"><span class="pl-row"><span class="pl-title">${esc(s.n)}</span><span class="pl-sec">${s.c} stron</span></span></a></li>`);
      });
      draw(parts);
      return;
    }
    const fq = fold(q);
    const words = fq.split(/\s+/).filter(Boolean);
    let titled = [];
    W.pages.forEach((p, i) => { const s = titleScore(p, words, fq); if (s >= 0 && s < 4) titled.push([s, i]); });
    if (!titled.length) W.pages.forEach((p, i) => { if (titleScore(p, words, fq) === 4) titled.push([4, i]); });  // rozrzucone litery tylko, gdy nic lepszego nie ma
    titled.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const parts = [];
    if (titled.length) {
      parts.push('<li class="group">Strony</li>');
      titled.slice(0, 8).forEach(([, i]) => parts.push(itemHtml(i, "")));
    }
    const skip = new Set(titled.slice(0, 8).map((t) => t[1]));
    const finish = () => {
      const content = [];
      if (folded && folded.length) {
        for (let i = 0; i < folded.length && content.length < 8; i++) {
          if (skip.has(i)) continue;
          const f = folded[i];
          if (!words.every((w) => f.indexOf(w) >= 0)) continue;
          const at = f.indexOf(words[0]);
          const from = Math.max(0, at - 50);
          const to = Math.min(f.length, at + 130);
          const raw = (window.WIKI_TEXT[i] || "").slice(from, to);
          content.push(itemHtml(i, (from > 0 ? "… " : "") + highlight(raw, f.slice(from, to), words) + (to < f.length ? " …" : "")));
        }
      }
      const all = parts.slice();
      if (content.length) { all.push('<li class="group">W treści</li>'); content.forEach((c) => all.push(c)); }
      if (all.length === 0) all.push('<li class="empty">Nic nie znaleziono. Spróbuj krótszego fragmentu.</li>');
      if (paletteInput.value.trim() === q) draw(all);
    };
    if (parts.length) draw(parts);
    withText(finish);
  }

  paletteInput.addEventListener("input", () => renderPalette(paletteInput.value));
  paletteInput.addEventListener("keydown", (event) => {
    if (event.key === "ArrowDown") { event.preventDefault(); selected = Math.min(items.length - 1, selected + 1); mark(); }
    else if (event.key === "ArrowUp") { event.preventDefault(); selected = Math.max(0, selected - 1); mark(); }
    else if (event.key === "Enter" && items[selected]) { event.preventDefault(); window.location.href = items[selected].href; }
  });
  paletteList.addEventListener("mousemove", (event) => {
    const a = event.target.closest("a");
    const i = items.indexOf(a);
    if (i >= 0 && i !== selected) { selected = i; mark(); }
  });

  // --- Lista wszystkich stron: filtr ----------------------------------------------------------
  const filter = $("#page-filter");
  if (filter) {
    const sections = $$(".all-sec");
    const empty = $(".empty-note");
    filter.addEventListener("input", () => {
      const words = fold(filter.value).split(/\s+/).filter(Boolean);
      let any = false;
      sections.forEach((sec) => {
        let shown = 0;
        $$("li", sec).forEach((li) => {
          const ok = words.every((w) => fold(li.textContent).indexOf(w) >= 0);
          li.hidden = !ok;
          if (ok) shown++;
        });
        sec.hidden = shown === 0;
        if (shown) any = true;
      });
      if (empty) empty.hidden = any;
    });
  }
})();
