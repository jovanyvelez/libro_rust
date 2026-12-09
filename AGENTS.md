# AGENTS.md — Contexto operativo del proyecto

Este archivo es la entrada obligatoria para cualquier agente que trabaje en esta
edición española de *The Rust Programming Language*. No sustituye a `README.md`,
`STYLE_GUIDE.md`, `GLOSSARY.md` ni `PROGRESS.md`.

## Misión actual

Mantener y evolucionar dos experiencias sobre una misma fuente:

1. **Edición clásica:** traducción fiel del libro oficial, lectura convencional,
   URLs existentes y sincronización sencilla con upstream.
2. **Edición interactiva opcional:** capa educativa adicional construida sobre el
   mismo contenido, activable por el lector, sin cuentas ni servicios externos.

La fuente de verdad del contenido oficial es:

- Repositorio: `rust-lang/book`
- Revisión fijada: `c976903459e37407cfa6964530ea3469957b3549`
- Edición: Rust 2024
- Rust del texto: 1.99.1
- mdBook: 0.5.1

No se debe sustituir la traducción propia por otra traducción comunitaria.

## Estado de partida

- Rama de trabajo: `interactive`.
- Etiqueta de referencia clásica: `baseline-edicion-clasica-2026-12-08`.
- La traducción clásica está completa y verificada estructuralmente.
- La capa interactiva cubre una introducción complementaria a la compilación, el capítulo 3
  completo, la propiedad (capítulo 4), los slices y los tiempos de vida (capítulo 10). Se
  amplía solo con evidencia de uso y sin duplicar el texto clásico.

Antes de cambiar algo, ejecuta:

```bash
git status --short
./scripts/build.sh
./scripts/verify.sh
```

## Arquitectura resumida

- La fuente clásica sigue en `src/*.md`. **No se añaden directivas interactivas
  dentro de esos archivos.**
- La capa interactiva vive en `interactive/`.
- `scripts/mdbook_interactive.py` es un preprocesador local de mdBook que añade
  los archivos de `interactive/` en capítulos indicados en `interactive/manifest.json`,
  junto a encabezados clásicos mediante marcadores en los propios suplementos. La sección
  `notices` del manifiesto inserta avisos `.trpl-notice` sin capa ni `data-chapter-id`.
- El HTML añadido empieza con la clase `.interactive-only`, oculta por defecto.
  `theme/interactive.js` y `theme/interactive.css` implementan el modo opcional,
  los cuestionarios, las visualizaciones y el progreso local. `theme/a11y.js` contiene
  correcciones de accesibilidad del tema base.
- `TRPL_INTERACTIVE=0` construye una variante estrictamente clásica.
- Los scripts de construcción ejecutan `scripts/finalize_interactive.py` después de
  mdBook: retiran los suplementos de impresión y las referencias a recursos interactivos
  fuera de las páginas con actividades; la portada conserva el CSS interactivo, no
  `interactive.js`; los avisos usan `edition.css`. `mdbook build` aislado genera una salida
  intermedia, no publicable.
- `scripts/finalize_site.py` se ejecuta después de copiar la variante clásica: añade
  metadatos por página, canónico, Open Graph, el selector de edición, `sitemap.xml`,
  `robots.txt`, la imagen social y la normalización de enlaces a la documentación
  oficial. `theme/edition.js` conserva el ancla al cambiar de edición; no toca
  `localStorage`.
- La edición por defecto (`book/`) conserva el texto clásico y añade la capa
  interactiva oculta; el lector decide activarla. La portada nueva presenta las dos
  ediciones. `build-classic.sh` publica además una copia estrictamente clásica en
  `book/clasico/` y en `/clasico/`; esa copia conserva la página de título clásica.
- Las URLs públicas existentes no cambian. La nueva página complementaria tiene su propia
  URL; no se crean páginas nuevas para las actividades.

Documentación detallada: `ARCHITECTURE.md`, `BROWN_ANALYSIS.md`,
`PEDAGOGY.md`, `INTERACTIVE_STATUS.md`, `COMPATIBILITY.md`.

## Comandos

```bash
./scripts/build.sh            # glosario + anclas + sitio con capa interactiva
./scripts/build-classic.sh    # variante sin capa interactiva en book-classic/
./scripts/verify.sh           # validación integral (incluye capa interactiva)
./scripts/test_examples.sh    # mdbook test de los ejemplos Rust
npm ci                        # dependencias de las pruebas de navegador
npx playwright install chromium
npm run test:interactive      # pruebas de navegador, accesibilidad y modo clásico
python3 scripts/check_interactive.py book
python3 scripts/check_interactive.py --classic book-classic
python3 -m unittest discover -s tests -p 'test_*.py'
```

En local, para probar el sitio:

```bash
python3 -m http.server 8766 --bind 127.0.0.1 -d book
```

## Reglas no negociables

1. No modificar los ejemplos originales ni los archivos de `listings/`.
2. No romper las anclas: los encabezados clásicos conservan sus IDs en inglés.
3. La capa interactiva no puede introducir `<h1>`…`<h6>`: usa elementos con
   `role="heading"` para no alterar el mapa de anclas.
4. No introducir telemetría, cuentas, rastreadores ni servicios externos.
5. El progreso se guarda solo en `localStorage`; debe poder restablecerse.
6. La edición clásica debe funcionar sin JavaScript.
7. No publicar, hacer push ni modificar repositorios externos sin autorización
   explícita del responsable del proyecto.
8. No incorporar una herramienta solo porque exista en Brown University:
   justificarla en `BROWN_ANALYSIS.md`.
9. Toda decisión estructural debe quedar en `DECISIONS.md`.
10. Mantener actualizados `PROGRESS.md`, `INTERACTIVE_STATUS.md` y `QA_REPORT.md`.

## Convenciones de contenido interactivo

- Los archivos de la capa son HTML dentro de `interactive/`.
- Cada capítulo interactivo debe declarar `data-chapter-id`, un
  `aria-labelledby` y un botón `data-complete-chapter`.
- Los avisos del capítulo 1 no declaran `data-chapter-id`; usan `.trpl-notice`, se
  insertan en ambas ediciones y se retiran de la impresión. La sección `notices` del
  manifiesto es la única vía para insertarlos.
- Cada cuestionario debe declarar `data-quiz-id`, un `data-explanation` y un
  `<legend>`. Las preguntas de una sola respuesta tienen exactamente una opción
  `data-correct="true"`; las de selección múltiple declaran dos o más y al menos un
  distractor.
- Cada opción debe tener `data-feedback` con una explicación específica, no solo
  «correcto» o «incorrecto».
- Las visualizaciones deben tener al menos dos pasos, controles accesibles y una
  descripción textual en `.trpl-viz-fallback`.
- Los enlaces internos de la capa se validan con `scripts/check_interactive.py`
  después de construir el sitio.

## Qué no hacer

- No duplicar el libro en una segunda carpeta de Markdown.
- No reemplazar la traducción por `RustLangES/rust-book-es`.
- No integrar telemetría, formularios de consentimiento ni feedback remoto de
  Brown.
- No usar un servidor de ejecución arbitraria de Rust.
- No declarar conformidad WCAG completa con una sola herramienta automática.

## Cómo continuar

1. Lee `INTERACTIVE_STATUS.md` y `ROADMAP.md`.
2. Comprueba `git status` y la rama.
3. Ejecuta la línea base de verificación.
4. Trabaja en iteraciones pequeñas.
5. Añade o actualiza pruebas antes de ampliar la capa.
6. Actualiza la documentación al terminar.
