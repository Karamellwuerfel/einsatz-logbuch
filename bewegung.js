// Dezente Bewegung: Elemente blenden beim ersten Hineinscrollen ein. Ohne
// Skript oder bei reduzierter Bewegung ist alles sofort sichtbar.
(() => {
  if (!('IntersectionObserver' in window) || !matchMedia('(prefers-reduced-motion: no-preference)').matches) return;

  const targets = document.querySelectorAll(
    'main h2.big, section.wrap h2.big, .slab h2, .orgs li, .bento > *, .fan > *, .facts > div, .compare, .faq details, .faq-group, .cta');

  const observer = new IntersectionObserver(entries => {
    let delay = 0;
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      entry.target.style.transitionDelay = `${delay}ms`;
      delay += 80;
      entry.target.classList.add('in');
      // Danach wieder frei für Hover-Effekte, ohne Verzögerung.
      setTimeout(() => {
        entry.target.classList.remove('reveal', 'in');
        entry.target.style.transitionDelay = '';
      }, delay + 800);
    });
  }, { rootMargin: '0px 0px -8% 0px' });

  targets.forEach(el => {
    // Was schon zu sehen ist, bleibt stehen, damit nichts aufblitzt.
    if (el.getBoundingClientRect().top < innerHeight) return;
    el.classList.add('reveal');
    observer.observe(el);
  });
})();

// Auf Android steht Google Play zuerst, sonst bleibt der App Store vorn.
if (/Android/i.test(navigator.userAgent)) {
  document.querySelectorAll('.stores').forEach(stores => stores.append(stores.firstElementChild));
}

// Sprungmarken auf derselben Seite: weich, aber zügig anfahren. Wer selbst
// scrollt, bricht die Fahrt ab.
(() => {
  if (!matchMedia('(prefers-reduced-motion: no-preference)').matches) return;
  const path = url => url.pathname.replace(/index\.html$/, '');
  let frame = 0;
  const stop = () => cancelAnimationFrame(frame);
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(type => addEventListener(type, stop, { passive: true }));

  document.addEventListener('click', event => {
    const link = event.target.closest('a[href*="#"]');
    if (!link || event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey) return;
    const url = new URL(link.href);
    const target = url.hash && document.getElementById(url.hash.slice(1));
    if (!target || path(url) !== path(location)) return;
    event.preventDefault();
    stop();

    const offset = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
    const from = scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    const to = Math.min(max, Math.max(0, target.getBoundingClientRect().top + from - offset));
    const start = performance.now();
    const step = now => {
      const t = Math.min(1, (now - start) / 450);
      const eased = t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2;
      scrollTo(0, from + (to - from) * eased);
      if (t < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
    history.pushState(null, '', url.hash);
  });
})();
