/* The screenshots scroll sideways without this script. It adds named tabs, or previous and next buttons, and arrow keys. */
document.querySelectorAll('[data-slider]').forEach(function (slider) {
  const track = slider.querySelector('[data-slides]');
  const slides = Array.from(track.children);
  if (slides.length < 2) return;
  const named = slides.every(function (slide) { return slide.dataset.name; });
  const bar = document.createElement('div');
  let tabs = [], counter;
  if (named) {
    // The tour: one button for each picture, by name.
    bar.className = 'slider-tabs';
    tabs = slides.map(function (slide, i) {
      const tab = document.createElement('button');
      tab.type = 'button';
      tab.textContent = slide.dataset.name;
      tab.onclick = () => go(i);
      bar.append(tab);
      return tab;
    });
    slider.prepend(bar);
  } else {
    bar.className = 'slider-bar';
    bar.innerHTML = '<button type="button" aria-label="Previous screenshot">←</button>' +
      '<span class="counter" aria-live="polite"></span>' +
      '<button type="button" aria-label="Next screenshot">→</button>';
    counter = bar.children[1];
    bar.children[0].onclick = () => go(current - 1);
    bar.children[2].onclick = () => go(current + 1);
    slider.append(bar);
  }

  let current = -1;
  function select(i) {
    if (current === i) return;
    current = i;
    if (counter) counter.textContent = (i + 1) + ' / ' + slides.length;
    tabs.forEach((tab, j) => tab.setAttribute('aria-pressed', i === j));
    slides.forEach(function (slide, j) {
      slide.querySelector('a').tabIndex = i === j ? 0 : -1;
    });
  }
  function sync() {
    const i = Math.round(track.scrollLeft / (track.clientWidth || 1));
    select(Math.max(0, Math.min(slides.length - 1, i)));
  }
  function go(i) {
    select((i + slides.length) % slides.length);
    track.scrollLeft = current * track.clientWidth;
    if (track.contains(document.activeElement) && document.activeElement !== track) {
      slides[current].querySelector('a').focus({preventScroll: true});
    }
  }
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
  sync();
});
