/* The screenshots scroll sideways without this script. It adds named tabs or
   previous/next buttons, arrow keys, and a lightweight native <dialog> lightbox. */
(function () {
  var dialog, lbImg, lbCap, lbCount, lbPrev, lbNext, activeSlides, activeIndex;

  function ensureLightbox() {
    if (dialog) return dialog;
    dialog = document.createElement("dialog");
    dialog.className = "lightbox";
    dialog.tabIndex = -1;
    dialog.setAttribute("aria-label", "Screenshot preview");
    dialog.innerHTML =
      '<div class="lb-head">' +
        '<span class="lb-count" aria-live="polite"></span>' +
        '<div class="lb-actions">' +
          '<button type="button" class="lb-prev" aria-label="Previous screenshot">←</button>' +
          '<button type="button" class="lb-next" aria-label="Next screenshot">→</button>' +
          '<button type="button" class="lb-close" aria-label="Close preview">×</button>' +
        '</div>' +
      '</div>' +
      '<figure class="lb-body"><img alt=""><figcaption></figcaption></figure>';
    document.body.appendChild(dialog);
    lbImg = dialog.querySelector("img");
    lbCap = dialog.querySelector("figcaption");
    lbCount = dialog.querySelector(".lb-count");
    lbPrev = dialog.querySelector(".lb-prev");
    lbNext = dialog.querySelector(".lb-next");
    dialog.querySelector(".lb-close").onclick = function () { dialog.close(); };
    lbPrev.onclick = function () { showLightbox(activeIndex - 1); };
    lbNext.onclick = function () { showLightbox(activeIndex + 1); };
    dialog.addEventListener("click", function (e) {
      if (e.target === dialog) dialog.close();
    });
    dialog.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); showLightbox(activeIndex - 1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); showLightbox(activeIndex + 1); }
    });
    return dialog;
  }

  function showLightbox(i) {
    if (!activeSlides || !activeSlides.length) return;
    activeIndex = (i + activeSlides.length) % activeSlides.length;
    var slide = activeSlides[activeIndex];
    var link = slide.querySelector("a");
    var img = slide.querySelector("img");
    var cap = slide.querySelector("figcaption");
    lbImg.src = link.getAttribute("href");
    lbImg.alt = img ? img.alt : "";
    lbCap.textContent = cap ? cap.textContent : "";
    lbCount.textContent = (activeIndex + 1) + " / " + activeSlides.length;
    var single = activeSlides.length < 2;
    lbPrev.hidden = single;
    lbNext.hidden = single;
  }

  document.querySelectorAll("[data-slider]").forEach(function (slider) {
    var track = slider.querySelector("[data-slides]");
    var slides = Array.from(track.children);
    if (!slides.length) return;

    if (typeof HTMLDialogElement === "function") {
      slides.forEach(function (slide, idx) {
        var link = slide.querySelector("a");
        if (!link) return;
        link.addEventListener("click", function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
          e.preventDefault();
          ensureLightbox();
          activeSlides = slides;
          showLightbox(idx);
          dialog.showModal();
          dialog.focus({ preventScroll: true });
        });
      });
    }

    if (slides.length < 2) return;
    var named = slides.every(function (slide) { return slide.dataset.name; });
    var tabs = [], counter;

    if (named) {
      var head = document.createElement("div");
      head.className = "slider-head";
      var bar = document.createElement("div");
      bar.className = "slider-tabs";
      tabs = slides.map(function (slide, i) {
        var tab = document.createElement("button");
        tab.type = "button";
        tab.textContent = slide.dataset.name;
        tab.onclick = function () { go(i); };
        bar.append(tab);
        return tab;
      });
      var step = document.createElement("div");
      step.className = "slider-step";
      step.innerHTML =
        '<button type="button" aria-label="Previous screenshot">←</button>' +
        '<span class="counter" aria-live="polite"></span>' +
        '<button type="button" aria-label="Next screenshot">→</button>';
      counter = step.children[1];
      step.children[0].onclick = function () { go(current - 1); };
      step.children[2].onclick = function () { go(current + 1); };
      head.append(bar, step);
      slider.prepend(head);
    } else {
      var controls = document.createElement("div");
      controls.className = "slider-bar";
      controls.innerHTML =
        '<button type="button" aria-label="Previous screenshot">←</button>' +
        '<span class="counter" aria-live="polite"></span>' +
        '<button type="button" aria-label="Next screenshot">→</button>';
      counter = controls.children[1];
      controls.children[0].onclick = function () { go(current - 1); };
      controls.children[2].onclick = function () { go(current + 1); };
      slider.append(controls);
    }

    var current = -1;
    function select(i) {
      if (current === i) return;
      current = i;
      if (counter) counter.textContent = (i + 1) + " / " + slides.length;
      tabs.forEach(function (tab, j) { tab.setAttribute("aria-pressed", String(i === j)); });
      slides.forEach(function (slide, j) {
        slide.querySelector("a").tabIndex = i === j ? 0 : -1;
      });
    }
    function sync() {
      var i = Math.round(track.scrollLeft / (track.clientWidth || 1));
      select(Math.max(0, Math.min(slides.length - 1, i)));
    }
    function go(i) {
      select((i + slides.length) % slides.length);
      var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      track.scrollTo({ left: current * track.clientWidth, behavior: reduced ? "auto" : "smooth" });
      if (track.contains(document.activeElement) && document.activeElement !== track) {
        slides[current].querySelector("a").focus({ preventScroll: true });
      }
    }
    track.addEventListener("keydown", function (event) {
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      switch (event.key) {
        case "ArrowLeft": go(current - 1); break;
        case "ArrowRight": go(current + 1); break;
        case "Home": go(0); break;
        case "End": go(slides.length - 1); break;
        default: return;
      }
      event.preventDefault();
    });
    track.addEventListener("scroll", sync, { passive: true });
    sync();
  });
})();
