/* Localización mínima de la interfaz dinámica de mdBook.
 *
 * mdBook genera las cadenas de la búsqueda desde su propio JavaScript y no
 * ofrece una opción de configuración para traducirlas. Este archivo observa el
 * encabezado de resultados y traduce las cadenas conocidas sin modificar el
 * núcleo de mdBook. Si una futura versión cambia el formato, el texto original
 * seguirá siendo visible; no se oculta información.
 */
(function () {
    'use strict';

    const SEARCH_HEADER = 'mdbook-searchresults-header';

    function translateSearchHeader(text) {
        let match = text.match(/^No search results for '(.+)'\.$/);
        if (match) {
            return 'No se encontraron resultados para «' + match[1] + '».';
        }
        match = text.match(/^1 search result for '(.+)':$/);
        if (match) {
            return '1 resultado para «' + match[1] + '»:';
        }
        match = text.match(/^(\d+) search results for '(.+)':$/);
        if (match) {
            return match[1] + ' resultados para «' + match[2] + '»:';
        }
        return text;
    }

    function localizeSearchHeader() {
        const header = document.getElementById(SEARCH_HEADER);
        if (!header) {
            return;
        }
        const original = header.textContent;
        const translated = translateSearchHeader(original);
        if (translated !== original) {
            header.textContent = translated;
        }
    }

    function localizeTeasers(root) {
        root.querySelectorAll('[aria-label="Search Result Teaser"]').forEach(function (el) {
            el.setAttribute('aria-label', 'Fragmento del resultado de búsqueda');
        });
    }

    function start() {
        const header = document.getElementById(SEARCH_HEADER);
        if (header) {
            new MutationObserver(localizeSearchHeader).observe(header, {
                childList: true,
                characterData: true,
                subtree: true,
            });
            localizeSearchHeader();
        }

        const results = document.getElementById('mdbook-searchresults');
        if (results) {
            new MutationObserver(function () {
                localizeTeasers(results);
            }).observe(results, { childList: true, subtree: true });
            localizeTeasers(results);
        }

        // Refuerza el idioma si una plantilla personalizada no lo establece.
        if (document.documentElement.lang !== 'es') {
            document.documentElement.lang = 'es';
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', start, { once: true });
    } else {
        start();
    }
})();
