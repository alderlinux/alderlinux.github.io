/* alderlinux.dev: theme switch, scrolled header state, and code copy buttons.
   Without script the site follows the system colour scheme and works normally. */
(function () {
  var button = document.querySelector("[data-theme-toggle]");
  if (button) {
    var root = document.documentElement;
    var order = ["", "light", "dark"];
    var names = { "": "Auto", light: "Light", dark: "Dark" };
    var speech = { "": "follows the system", light: "light", dark: "dark" };
    var icons = {
      "": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="5.5" stroke="currentColor" stroke-width="1.4"/><path d="M8 2.5a5.5 5.5 0 0 1 0 11Z" fill="currentColor"/></svg>',
      light: '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="3" stroke="currentColor" stroke-width="1.4"/><path d="M8 1.5v1.6M8 12.9v1.6M1.5 8h1.6M12.9 8h1.6M3.4 3.4l1.1 1.1M11.5 11.5l1.1 1.1M12.6 3.4l-1.1 1.1M4.5 11.5l-1.1 1.1" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>',
      dark: '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M13.2 9.8A5.5 5.5 0 0 1 6.2 2.8a5.6 5.6 0 1 0 7 7Z" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>'
    };
    function current() { return root.dataset.theme === "light" || root.dataset.theme === "dark" ? root.dataset.theme : ""; }
    function show() {
      var t = current();
      button.innerHTML = icons[t] + "<span>" + names[t] + "</span>";
      button.setAttribute("aria-label", "Colour scheme: " + speech[t] + ". Activate to change.");
    }
    button.hidden = false;
    show();
    button.addEventListener("click", function () {
      var next = order[(order.indexOf(current()) + 1) % order.length];
      if (next) root.dataset.theme = next; else delete root.dataset.theme;
      try { if (next) localStorage.setItem("alder-theme", next); else localStorage.removeItem("alder-theme"); } catch (e) {}
      show();
    });
  }

  var header = document.querySelector("[data-site-header]");
  if (header) {
    function onScroll() { header.classList.toggle("is-scrolled", window.scrollY > 12); }
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  if (navigator.clipboard) {
    document.querySelectorAll(".prose pre").forEach(function (pre) {
      var code = pre.querySelector("code");
      if (!code || !pre.parentNode) return;
      var wrap = document.createElement("div");
      wrap.className = "code-wrap";
      var bar = document.createElement("div");
      bar.className = "code-bar";
      var langMatch = (code.className || "").match(/language-([a-z0-9_-]+)/i);
      var label = document.createElement("span");
      label.className = "code-lang";
      label.textContent = langMatch ? langMatch[1] : "command";
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-btn";
      btn.textContent = "Copy";
      btn.setAttribute("aria-label", "Copy command to clipboard");
      var timer;
      btn.addEventListener("click", function () {
        navigator.clipboard.writeText(code.textContent).then(function () {
          btn.textContent = "Copied";
          btn.dataset.copied = "true";
          clearTimeout(timer);
          timer = setTimeout(function () {
            btn.textContent = "Copy";
            delete btn.dataset.copied;
          }, 1800);
        }).catch(function () {});
      });
      bar.append(label, btn);
      pre.parentNode.insertBefore(wrap, pre);
      wrap.append(bar, pre);
    });
  }
})();
