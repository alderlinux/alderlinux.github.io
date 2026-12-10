/* The homepage slider. The markup is a strip you can scroll without this script; this adds the
   arrows, the dots, the keys and a slow autoplay that stops for good once you take over. */
(function () {
  var root = document.querySelector("[data-slider]");
  if (!root) return;
  var track = root.querySelector("[data-slides]");
  var slides = Array.prototype.slice.call(track.children);
  var n = slides.length;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  var index = 0, timer = null, userStopped = false, visible = false, hovering = false;

  var bar = document.createElement("div");
  bar.className = "slider-bar";
  bar.innerHTML =
    '<button type="button" class="nav prev" aria-label="Previous mockup" aria-controls="slider-track"><span aria-hidden="true">&#8249;</span></button>' +
    '<div class="dots"></div>' +
    '<button type="button" class="nav next" aria-label="Next mockup"><span aria-hidden="true">&#8250;</span></button>' +
    '<span class="counter" aria-hidden="true"></span>' +
    '<button type="button" class="play" aria-pressed="false">Pause</button>';
  root.appendChild(bar);
  var prev = bar.querySelector(".prev"), next = bar.querySelector(".next");
  var dots = bar.querySelector(".dots"), counter = bar.querySelector(".counter"), play = bar.querySelector(".play");
  slides.forEach(function (s, i) {
    var b = document.createElement("button");
    b.type = "button";
    b.setAttribute("aria-label", "Show mockup " + (i + 1) + " of " + n + ": " + s.getAttribute("aria-label").replace(/^\d+ of \d+: /, ""));
    b.addEventListener("click", function () { stop(); go(i); });
    dots.appendChild(b);
  });
  track.removeAttribute("aria-label");
  track.setAttribute("aria-label", "Mockups. Use the arrow keys, or swipe.");
  track.setAttribute("aria-live", "off");

  function show(i) {
    index = i;
    Array.prototype.forEach.call(dots.children, function (d, k) {
      if (k === i) d.setAttribute("aria-current", "true"); else d.removeAttribute("aria-current");
    });
    counter.textContent = (i + 1) + " / " + n;
    prev.disabled = i === 0;
    next.disabled = i === n - 1;
  }
  function go(i, instant) {
    i = Math.max(0, Math.min(n - 1, i));
    track.scrollTo({ left: i * track.clientWidth, behavior: instant || reduced.matches ? "auto" : "smooth" });
    show(i);
  }
  /* The scroll position is the truth: it also follows a swipe, a drag of the scrollbar and the keys. */
  var raf = 0;
  track.addEventListener("scroll", function () {
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(function () {
      var i = Math.round(track.scrollLeft / (track.clientWidth || 1));
      if (i !== index && i >= 0 && i < n) show(i);
    });
  }, { passive: true });
  /* A touch, a wheel or a key press is the visitor taking over. */
  ["pointerdown", "touchstart", "wheel"].forEach(function (ev) { track.addEventListener(ev, stop, { passive: true }); });
  prev.addEventListener("click", function () { stop(); go(index - 1); });
  next.addEventListener("click", function () { stop(); go(index + 1); });
  root.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    var t = e.target, typing = t.tagName === "INPUT" || t.tagName === "TEXTAREA";
    if (typing) return;
    var to = e.key === "ArrowLeft" ? index - 1 : e.key === "ArrowRight" ? index + 1 : e.key === "Home" ? 0 : e.key === "End" ? n - 1 : null;
    if (to === null) return;
    e.preventDefault();
    stop();
    go(to);
  });
  window.addEventListener("resize", function () { go(index, true); });

  /* Autoplay: only when motion is welcome, the slider is on screen, and nobody is using it. */
  function tick() {
    if (!visible || hovering || document.hidden || root.contains(document.activeElement)) return;
    go(index === n - 1 ? 0 : index + 1);
  }
  function start() {
    if (timer || userStopped || reduced.matches) return;
    timer = setInterval(tick, 6000);
    play.textContent = "Pause";
    play.setAttribute("aria-pressed", "false");
  }
  function pause() { clearInterval(timer); timer = null; }
  function stop() {
    userStopped = true;
    pause();
    play.textContent = "Play";
    play.setAttribute("aria-pressed", "true");
  }
  play.addEventListener("click", function () {
    if (timer) { stop(); } else { userStopped = false; start(); }
  });
  root.addEventListener("mouseenter", function () { hovering = true; });
  root.addEventListener("mouseleave", function () { hovering = false; });
  function motion() { if (reduced.matches) { pause(); play.hidden = true; } else { play.hidden = false; if (!userStopped) start(); } }
  if (reduced.addEventListener) reduced.addEventListener("change", motion);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; }, { threshold: 0.4 }).observe(root);
  } else { visible = true; }

  show(0);
  motion();
  if (reduced.matches) { userStopped = true; }
})();
