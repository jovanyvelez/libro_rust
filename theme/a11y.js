/* Mejoras de accesibilidad del tema base que no alteran el contenido del libro. */
(function () {
    'use strict';

    function makeSidebarToggleKeyboardOperable() {
        const toggle = document.getElementById('mdbook-sidebar-toggle');
        const checkbox = document.getElementById('mdbook-sidebar-toggle-anchor');
        if (!toggle || !checkbox || toggle.dataset.trplKeyboard === '1') return;
        toggle.dataset.trplKeyboard = '1';
        toggle.addEventListener('keydown', function (event) {
            if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault();
                checkbox.click();
            }
        });
    }

    function makeScrollableCodeFocusable() {
        document.querySelectorAll('pre code').forEach(function (code) {
            if (code.scrollWidth > code.clientWidth + 1) {
                if (!code.hasAttribute('tabindex')) code.setAttribute('tabindex', '0');
                code.setAttribute('aria-label', 'Bloque de código desplazable; usa las flechas para recorrerlo.');
            }
        });
    }

    function apply() {
        makeSidebarToggleKeyboardOperable();
        makeScrollableCodeFocusable();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', apply, { once: true });
    } else {
        apply();
    }
    window.addEventListener('load', apply, { once: true });
    let pending = false;
    window.addEventListener('resize', function () {
        if (pending) return;
        pending = true;
        window.requestAnimationFrame(function () {
            pending = false;
            makeScrollableCodeFocusable();
        });
    });
})();
