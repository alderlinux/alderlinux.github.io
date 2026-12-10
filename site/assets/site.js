/* alderlinux.dev: the colour-scheme switch. Without script the site follows the system. */
(function () {
  var button = document.querySelector("[data-theme-toggle]");
  if (!button) return;
  var root = document.documentElement;
  var order = ["", "light", "dark"];
  var names = { "": "Auto", light: "Light", dark: "Dark" };
  var speech = { "": "follows the system", light: "light", dark: "dark" };
  function current() { return root.dataset.theme === "light" || root.dataset.theme === "dark" ? root.dataset.theme : ""; }
  function show() {
    var t = current();
    button.textContent = names[t];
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
})();
