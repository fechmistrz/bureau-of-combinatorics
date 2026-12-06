/* Skrypt serwisu: panel „Wygląd”, spis treści, KaTeX, wyszukiwarka, druk. */
(function () {
  "use strict";

  var html = document.documentElement;
  var root = document.body.getAttribute("data-root") || "";

  function save(key, value) {
    try { localStorage.setItem("wiki-" + key, value); } catch (e) { /* tryb prywatny itp. */ }
  }

  // --- Wygląd: rozmiar tekstu, szerokość, kolor -----------------------------
  // Wartości trafiają do atrybutów data-* na <html> (patrz BOOT_SCRIPT w render_wiki.py i style.css).
  document.querySelectorAll("input[data-setting]").forEach(function (input) {
    var key = input.getAttribute("data-setting");
    input.checked = html.dataset[key] === input.value;
    input.addEventListener("change", function () {
      if (!input.checked) return;
      html.dataset[key] = input.value;
      save(key, input.value);
    });
  });

  function setPanel(name, visible) {
    html.dataset[name] = visible ? "on" : "off";
    if (name === "toc") save(name, visible ? "on" : "off");  // okienko „Wygląd” startuje zawsze zamknięte
  }
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setPanel("appearance", false);
  });
  document.addEventListener("click", function (event) {
    if (html.dataset.appearance !== "on") return;
    if (event.target.closest(".appearance-panel") || event.target.closest("[data-toggle='appearance']")) return;
    setPanel("appearance", false);
  });
  document.querySelectorAll("[data-hide]").forEach(function (button) {
    button.addEventListener("click", function () { setPanel(button.getAttribute("data-hide"), false); });
  });
  document.querySelectorAll("[data-toggle]").forEach(function (button) {
    button.addEventListener("click", function () {
      var name = button.getAttribute("data-toggle");
      setPanel(name, html.dataset[name] !== "on");
    });
  });

  document.querySelectorAll("[data-print]").forEach(function (link) {
    link.addEventListener("click", function (event) { event.preventDefault(); window.print(); });
  });

  // --- Matematyka (KaTeX ładowany osobno tylko na stronach, które mają wzory) -
  if (typeof katex !== "undefined") {
    document.querySelectorAll(".math").forEach(function (el) {
      katex.render(el.textContent, el, {
        displayMode: el.classList.contains("block"),
        throwOnError: false
      });
    });
  }

  // --- Spis treści: podświetlanie bieżącej sekcji ----------------------------
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (tocLinks.length) {
    var byId = {};
    tocLinks.forEach(function (a) {
      byId[decodeURIComponent(a.getAttribute("href").slice(1))] = a;
    });
    var headings = Array.prototype.slice
      .call(document.querySelectorAll(".content h2[id], .content h3[id]"))
      .filter(function (h) { return byId[h.id]; });
    var scheduled = false;
    var update = function () {
      scheduled = false;
      var current = byId.top;
      headings.forEach(function (h) {
        if (h.getBoundingClientRect().top <= 80) current = byId[h.id];
      });
      tocLinks.forEach(function (a) { a.classList.toggle("active", a === current); });
    };
    window.addEventListener("scroll", function () {
      if (!scheduled) { scheduled = true; window.requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  // --- Wyszukiwarka: tytuły, potem treść (assets/search.json) ----------------
  var form = document.querySelector(".search");
  if (!form) return;
  var input = form.querySelector("input");
  var list = form.querySelector(".search-results");
  var data = null;

  function fold(text) {
    return text.toLowerCase().replace(/ł/g, "l").normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function load(done) {
    if (data) { done(); return; }
    fetch(root + "assets/search.json")
      .then(function (response) { return response.json(); })
      .then(function (json) { data = json; done(); })
      .catch(function () { /* brak indeksu: wyszukiwarka po prostu nic nie zwraca */ });
  }

  function item(page, note) {
    var li = document.createElement("li");
    var a = document.createElement("a");
    a.href = root + page.u;
    a.appendChild(document.createTextNode(page.t));
    var small = document.createElement("small");
    small.textContent = note;
    a.appendChild(small);
    li.appendChild(a);
    return li;
  }

  function show(query) {
    var q = fold(query.trim());
    list.textContent = "";
    if (!q) { list.hidden = true; return; }
    var inTitle = [];
    var inText = [];
    data.forEach(function (page) {
      if (page.f.indexOf(q) !== -1) inTitle.push(page);
      else if (page.x.indexOf(q) !== -1) inText.push(page);
    });
    inTitle.sort(function (a, b) {
      return (a.f.indexOf(q) === 0 ? 0 : 1) - (b.f.indexOf(q) === 0 ? 0 : 1);
    });
    inTitle.slice(0, 10).forEach(function (page) { list.appendChild(item(page, page.s)); });
    inText.slice(0, 10).forEach(function (page) {
      list.appendChild(item(page, page.s ? page.s + " · w treści" : "w treści"));
    });
    if (!list.firstChild) {
      var empty = document.createElement("li");
      empty.className = "empty";
      empty.textContent = "Brak wyników";
      list.appendChild(empty);
    }
    list.hidden = false;
  }

  input.addEventListener("input", function () { load(function () { show(input.value); }); });
  input.addEventListener("focus", function () { if (input.value) load(function () { show(input.value); }); });
  input.addEventListener("keydown", function (event) {
    if (event.key === "Escape") { list.hidden = true; }
    if (event.key === "ArrowDown") {
      var first = list.querySelector("a");
      if (first) { event.preventDefault(); first.focus(); }
    }
  });
  list.addEventListener("keydown", function (event) {
    var focused = document.activeElement;
    var li = focused && focused.parentNode;
    if (event.key === "ArrowDown" && li && li.nextSibling) { event.preventDefault(); li.nextSibling.firstChild.focus(); }
    if (event.key === "ArrowUp") {
      event.preventDefault();
      if (li && li.previousSibling) li.previousSibling.firstChild.focus(); else input.focus();
    }
    if (event.key === "Escape") { list.hidden = true; input.focus(); }
  });
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var first = list.querySelector("a");
    if (first) window.location.href = first.href;
  });
  document.addEventListener("click", function (event) {
    if (!form.contains(event.target)) list.hidden = true;
  });
})();
