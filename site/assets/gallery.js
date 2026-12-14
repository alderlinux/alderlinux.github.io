/* alderlinux.dev: enlarge a gallery picture in a dialog. Without script each thumbnail is a link to the large picture. */
(function () {
  var galleries = document.querySelectorAll("[data-gallery]");
  if (!galleries.length || typeof HTMLDialogElement === "undefined") return;
  var links, active;
  var dialog = document.createElement("dialog");
  dialog.className = "lightbox";
  dialog.setAttribute("aria-label", "Enlarged picture");
  dialog.innerHTML =
    '<div class="lb-bar"><span class="lb-count" aria-live="polite"></span>' +
    '<button type="button" class="lb-prev" aria-label="Previous picture">←</button>' +
    '<button type="button" class="lb-next" aria-label="Next picture">→</button>' +
    '<button type="button" class="lb-close" aria-label="Close">Close</button></div>' +
    '<img class="lb-img" alt=""><p class="lb-caption"></p>';
  document.body.appendChild(dialog);
  var img = dialog.querySelector(".lb-img");
  var caption = dialog.querySelector(".lb-caption");
  var count = dialog.querySelector(".lb-count");
  var full = document.createElement("a");
  full.textContent = "Full size";
  var index = 0;

  function show(i) {
    index = (i + links.length) % links.length;
    var a = links[index];
    img.src = a.dataset.full;
    img.width = +a.dataset.w;
    img.height = +a.dataset.h;
    img.alt = a.querySelector("img").alt;
    caption.textContent = "";
    var tag = document.createElement("span");
    tag.className = "tag";
    tag.textContent = a.dataset.tag;
    caption.appendChild(tag);
    caption.appendChild(document.createTextNode(" " + a.dataset.caption + " "));
    full.href = a.dataset.full;
    caption.appendChild(full);
    count.textContent = (index + 1) + " of " + links.length;
  }
  galleries.forEach(function (gallery) {
    var group = gallery.querySelectorAll('a[data-full]');
    group.forEach(function (a, i) {
      a.addEventListener("click", function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        active = gallery;
        links = group;
        show(i);
        dialog.showModal();
        dialog.querySelector(".lb-close").focus();
      });
    });
  });
  dialog.querySelector(".lb-prev").addEventListener("click", function () { show(index - 1); });
  dialog.querySelector(".lb-next").addEventListener("click", function () { show(index + 1); });
  dialog.querySelector(".lb-close").addEventListener("click", function () { dialog.close(); });
  dialog.addEventListener("click", function (e) { if (e.target === dialog) dialog.close(); });
  dialog.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") { show(index - 1); e.preventDefault(); }
    if (e.key === "ArrowRight") { show(index + 1); e.preventDefault(); }
  });
  dialog.addEventListener("close", function () {
    active.dispatchEvent(new CustomEvent('show-slide', {detail: index}));
    links[index].focus();
  });
})();
