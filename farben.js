// „Deine Farbe“: Der Abschnitt bleibt beim Scrollen stehen und wechselt die
// Farben durch. Ohne Skript, bei reduzierter Bewegung oder in sehr niedrigen
// Fenstern bleibt es beim Anklicken.
(() => {
  const section = document.querySelector('.color-scroll');
  const radios = [...section.querySelectorAll('input')];
  const media = matchMedia('(min-height: 560px) and (prefers-reduced-motion: no-preference)');
  let step = -1;

  const distance = () => section.offsetHeight - innerHeight;

  function update() {
    if (!media.matches) return;
    const progress = Math.min(1, Math.max(0, -section.getBoundingClientRect().top / distance()));
    const next = Math.min(radios.length - 1, Math.floor(progress * radios.length));
    if (next !== step) radios[(step = next)].checked = true;
  }

  function setup() {
    section.classList.toggle('pinned', media.matches);
    step = -1;
    update();
  }

  // Ein Klick springt an die passende Stelle, damit das Weiterscrollen dort anknüpft.
  radios.forEach((radio, i) => radio.addEventListener('change', () => {
    if (!media.matches) return;
    const top = section.getBoundingClientRect().top + scrollY;
    step = i;
    scrollTo(0, top + ((i + 0.5) / radios.length) * distance());
  }));

  addEventListener('scroll', update, { passive: true });
  addEventListener('resize', update);
  media.addEventListener('change', setup);
  setup();
})();

// „Dein Jahr in Zahlen“: Der Abschnitt bleibt stehen und der lange Screenshot
// läuft im iPhone durch. Ist das Bild nicht höher als der Bildschirm, passiert
// nichts.
(() => {
  const section = document.querySelector('.stat-scroll');
  const screen = section.querySelector('.viewport');
  const image = screen.querySelector('img');
  const media = matchMedia('(min-height: 560px) and (prefers-reduced-motion: no-preference)');
  let overflow = 0;

  function update() {
    const distance = section.offsetHeight - innerHeight;
    const progress = overflow && distance > 0
      ? Math.min(1, Math.max(0, -section.getBoundingClientRect().top / distance))
      : 0;
    image.style.transform = `translateY(${-progress * overflow}px)`;
  }

  function setup() {
    overflow = media.matches ? Math.max(0, image.offsetHeight - screen.offsetHeight) : 0;
    if (overflow < 2) overflow = 0;
    section.classList.toggle('pinned', overflow > 0);
    // Erst nach dem Festhalten messen: Das Handy kann dabei kleiner werden.
    if (overflow) overflow = image.offsetHeight - screen.offsetHeight;
    section.style.height = overflow ? `${innerHeight + overflow * 1.6}px` : '';
    update();
  }

  image.addEventListener('load', setup);
  addEventListener('load', setup);
  addEventListener('resize', setup);
  addEventListener('scroll', update, { passive: true });
  media.addEventListener('change', setup);
  setup();
})();
