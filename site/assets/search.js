/* Search over the docs. The index is fetched the first time the box is used. */
(function () {
  var form = document.querySelector("[data-search]");
  if (!form) return;
  var input = form.querySelector("input"), list = form.querySelector("[data-results]");
  var index = null, loading = false;
  form.hidden = false;
  form.addEventListener("submit", function (e) { e.preventDefault(); });

  function load() {
    if (index || loading) return;
    loading = true;
    fetch("/assets/search.json").then(function (r) { return r.json(); }).then(function (d) {
      index = d;
      if (input.value) run();
    }).catch(function () { loading = false; });
  }
  function words(s) { return s.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean); }
  function run() {
    if (!index) return;
    var q = words(input.value);
    list.textContent = "";
    if (!q.length) { list.hidden = true; return; }
    var hits = [];
    index.forEach(function (e) {
      var title = (e.t + " " + e.h).toLowerCase(), body = e.x.toLowerCase(), score = 0;
      for (var i = 0; i < q.length; i++) {
        var inTitle = title.indexOf(q[i]) >= 0, inBody = body.indexOf(q[i]) >= 0;
        if (!inTitle && !inBody) return;
        score += (e.h && e.h.toLowerCase().indexOf(q[i]) >= 0 ? 6 : 0) + (inTitle ? 4 : 0) + (inBody ? 1 : 0);
      }
      if (e.h) score += 1; else score -= 1;
      hits.push({ e: e, score: score });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    hits.slice(0, 8).forEach(function (h) {
      var li = document.createElement("li"), a = document.createElement("a"), s = document.createElement("small");
      a.href = h.e.u;
      a.textContent = h.e.h || h.e.t;
      s.textContent = h.e.h ? h.e.t : "Page";
      a.appendChild(s);
      li.appendChild(a);
      list.appendChild(li);
    });
    if (!hits.length) { var li = document.createElement("li"); li.className = "none"; li.textContent = "Nothing found."; list.appendChild(li); }
    list.hidden = false;
  }
  input.addEventListener("input", function () { load(); run(); });
  input.addEventListener("focus", load);
  input.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { input.value = ""; list.hidden = true; }
    if (e.key === "ArrowDown" && !list.hidden) { var a = list.querySelector("a"); if (a) { e.preventDefault(); a.focus(); } }
  });
  list.addEventListener("keydown", function (e) {
    var a = document.activeElement;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      var li = a.closest("li"), t = e.key === "ArrowDown" ? li.nextElementSibling : li.previousElementSibling;
      e.preventDefault();
      if (t) t.querySelector("a").focus(); else input.focus();
    }
    if (e.key === "Escape") { input.focus(); }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); input.focus(); }
  });
})();
