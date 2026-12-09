/*
 * Selector de edición: conserva el capítulo y el ancla al cambiar de edición.
 * El HTML final ya contiene enlaces estáticos utilizables sin JavaScript.
 */
(function () {
  'use strict';

  const switcher = document.querySelector('[data-edition-switcher]');
  if (!switcher) return;

  const classic = switcher.querySelector('[data-edition-link="classic"]');
  const interactive = switcher.querySelector('[data-edition-link="interactive"]');
  const current = switcher.querySelector('[aria-current="page"]');
  if (!classic || !interactive || !current) return;

  const other = current === classic ? interactive : classic;

  function update() {
    const hash = window.location.hash;
    const base = other.getAttribute('href').split('#')[0];
    other.setAttribute('href', hash ? base + hash : base);
    other.title = 'Abrir esta página en la edición ' + (other === classic ? 'clásica' : 'interactiva');
    other.setAttribute('aria-label', other.title);
    current.title = 'Ya estás en la edición ' + (current === classic ? 'clásica' : 'interactiva');
  }

  update();
  window.addEventListener('hashchange', update);
})();
