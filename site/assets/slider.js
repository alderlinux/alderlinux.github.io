/* Native scrolling and real links also work without this script. No timed advances. */
document.querySelectorAll('[data-slider]').forEach(function (slider) {
  const track = slider.querySelector('[data-slides]');
  const slides = Array.from(track.children);
  if (slides.length < 2) return;
  const bar = document.createElement('div');
  bar.className = 'slider-bar';
  bar.innerHTML = '<button type="button" aria-label="Previous slide">←</button>' +
    '<select aria-label="Choose slide"></select><span class="counter" aria-live="polite"></span>' +
    '<button type="button" aria-label="Next slide">→</button>';
  const [prev, choices, counter, next] = bar.children;
  slides.forEach(function (slide, i) {
    choices.add(new Option(slide.querySelector('[data-full]').dataset.title, i));
  });
  slider.prepend(bar);

  // The wide desktop tour can show every choice at once. Both controls
  // follow the same scroll position, including swipes and lightbox changes.
  const buttons = [];
  const kind = document.createElement('span');
  if (slides.every(slide => slide.dataset.tourLabel)) {
    const row = document.createElement('div');
    row.className = 'tour-choices';
    slides.forEach(function (slide, i) {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = slide.dataset.tourLabel;
      button.onclick = () => go(i);
      row.appendChild(button);
      buttons.push(button);
    });
    row.appendChild(kind);
    slider.prepend(row);
  }

  let current = -1;
  function select(i) {
    if (current === i) return;
    current = i;
    choices.selectedIndex = i;
    buttons.forEach((button, j) => button.setAttribute('aria-pressed', String(i === j)));
    if (buttons.length) kind.textContent = slides[i].querySelector('[data-full]').dataset.tag;
    counter.textContent = (i + 1) + ' / ' + slides.length;
    slides.forEach(function (slide, j) {
      slide.querySelectorAll('a').forEach(function (link) { link.tabIndex = i === j ? 0 : -1; });
    });
  }
  function sync() {
    const i = Math.round(track.scrollLeft / (track.clientWidth || 1));
    select(Math.max(0, Math.min(slides.length - 1, i)));
  }
  function go(i) {
    select((i + slides.length) % slides.length);
    track.scrollLeft = current * track.clientWidth;
    // Don't leave focus on an offscreen link after using a shortcut.
    if (track.contains(document.activeElement) && document.activeElement !== track) {
      slides[current].querySelector('[data-full]').focus({preventScroll: true});
    }
  }
  prev.onclick = () => go(current - 1);
  next.onclick = () => go(current + 1);
  choices.onchange = () => go(choices.selectedIndex);
  track.addEventListener('keydown', function (event) {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    switch (event.key) {
      case 'ArrowLeft': go(current - 1); break;
      case 'ArrowRight': go(current + 1); break;
      case 'Home': go(0); break;
      case 'End': go(slides.length - 1); break;
      default: return;
    }
    event.preventDefault();
  });
  track.addEventListener('scroll', sync, {passive: true});
  slider.addEventListener('show-slide', event => go(event.detail));
  sync();
});
