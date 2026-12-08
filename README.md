# El lenguaje de programación Rust — edición en español

Edición comunitaria en español de [*The Rust Programming Language*](https://doc.rust-lang.org/book/),
el libro oficial de Rust. El objetivo es ofrecer una traducción completa, técnicamente
fiel y natural, manteniendo la estructura, los ejemplos y la experiencia de navegación
del original.

Este repositorio es una adaptación independiente. **No es una publicación oficial del
proyecto Rust.**

## Estado

La traducción integral clásica está completa: 114 unidades y 188 615 palabras, con 33
unidades revisadas de forma independiente. Además, el capítulo 4 incorpora un **piloto
interactivo opcional**: 7 cuestionarios, 3 visualizaciones y progreso local. La edición
clásica sigue siendo el modo predeterminado. Consulta [`PROGRESS.md`](PROGRESS.md) e
[`INTERACTIVE_STATUS.md`](INTERACTIVE_STATUS.md).

> **Estado de desarrollo:** esta evolución vive en la rama local `interactive`. No se ha
> publicado ni se ha hecho push de estos cambios; la autorización de publicación debe ser
> explícita.

Comprobaciones principales ya superadas:

- `mdbook build` sin advertencias de HTML.
- 346 enlaces internos y 111 páginas con las anclas originales conservadas.
- Estructura, bloques de código y directivas verificados en las 114 unidades.
- Ejemplos de código compilados y ejecutados con `mdbook test`.
- Búsqueda comprobada con palabras acentuadas, `ñ`, términos en inglés y equivalentes en español.
- Auditoría terminológica sin incidencias y glosario del lector generado desde `GLOSSARY.md`.
- Piloto interactivo comprobado con 7 cuestionarios, 3 visualizaciones y 23 pruebas de navegador.
- La capa interactiva no realiza peticiones externas y pasa axe-core; la edición clásica funciona sin JavaScript.

## Fuente de verdad

| Dato | Valor |
|---|---|
| Repositorio | <https://github.com/rust-lang/book> |
| Revisión fijada | `c976903459e37407cfa6964530ea3469957b3549` (25 de noviembre de 2026) |
| Edición del libro | 3.ª edición, Rust 2024 |
| Versión de Rust asumida | 1.99.1 (15 de octubre de 2026) |
| mdBook | 0.5.1 |
| Rust del proyecto | 1.99 (archivo `rust-toolchain`) |

La revisión se eligió por corresponder a la edición estable publicada en el sitio oficial
en el momento de iniciar el proyecto. El repositorio conserva el remoto `origin` del
proyecto original para facilitar la comparación y la sincronización.

## Estructura del proyecto

```text
.
├── book.toml                 # Configuración de mdBook (título, idioma, preprocesadores)
├── src/                      # Fuente del libro en español, con los nombres originales
│   ├── SUMMARY.md            # Índice y jerarquía del libro
│   ├── appendix-08-glosario.md  # Glosario del lector (generado)
│   └── acerca-de-esta-edicion.md
├── listings/                 # Listados de código originales, sin modificar
├── packages/
│   ├── trpl/                 # Crate de apoyo usado por los ejemplos
│   └── mdbook-trpl/          # Preprocesadores del libro (notas y listados)
├── theme/                    # Tema, localización e interfaz interactiva
├── interactive/              # Capa educativa opcional (piloto del capítulo 4)
├── tests/                    # Pruebas Playwright de la capa interactiva
├── scripts/                  # Construcción, verificación y sincronización
├── reference/src/            # Fuente inglesa fijada para comparación y verificación
├── data/heading-ids.json     # Anclas originales por página
├── GLOSSARY.md               # Fuente de verdad terminológica
├── STYLE_GUIDE.md            # Guía de estilo y checklist
├── TRANSLATION_BRIEF.md      # Instrucciones para traductores
├── REVIEW_BRIEF.md           # Instrucciones para revisores
├── PUBLISHING.md             # Publicación y verificaciones previas
├── AGENTS.md                 # Contexto operativo para agentes
├── ARCHITECTURE.md           # Arquitectura clásica + interactiva
├── BROWN_ANALYSIS.md         # Evaluación de la edición de Brown
├── PEDAGOGY.md               # Criterios pedagógicos
├── ROADMAP.md                # Plan de evolución
├── INTERACTIVE_STATUS.md     # Estado del piloto
├── PILOT_REPORT.md           # Informe del piloto
├── QA_REPORT.md              # Línea base y resultados de calidad
├── COMPATIBILITY.md          # Versiones y compatibilidad
├── DECISIONS.md              # Registro de decisiones
├── UPSTREAM.md               # Estrategia de sincronización
├── CREDITS.md                # Atribuciones
├── COMMUNITY.md              # Preparación para reconocimiento comunitario
└── PROGRESS.md               # Seguimiento por unidad
```

Los archivos Markdown conservan los nombres y las rutas del repositorio oficial. Las
páginas adicionales de la edición española están identificadas como tales.

## Requisitos

- Rust 1.99 (el archivo `rust-toolchain` lo selecciona automáticamente con `rustup`).
- mdBook 0.5.1.
- Python 3.10 o posterior, solo para los scripts de verificación y generación.

Instalación de las herramientas:

```bash
rustup toolchain install 1.99 --profile minimal -c rust-docs
cargo install mdbook --locked --version 0.5.1
```

También puedes descargar el binario oficial de mdBook 0.5.1 desde sus
[releases](https://github.com/rust-lang/mdBook/releases/tag/v0.5.1).

## Construcción

```bash
./scripts/build.sh
```

El resultado queda en `book/`. La capa interactiva está oculta hasta que se activa desde el botón **Interactivo**. Para construir la variante estrictamente clásica:

```bash
./scripts/build-classic.sh
```

La variante clásica se copia también a `book/clasico/`, que se publica en `/clasico/` dentro
del mismo sitio.

Para previsualizar el sitio:

```bash
python3 -m http.server 8766 --bind 127.0.0.1 -d book
```

`mdbook build` ejecuta los preprocesadores `mdbook-trpl-note` y `mdbook-trpl-listing`,
que requieren compilar `packages/mdbook-trpl` con la toolchain fijada. La primera
compilación tarda unos segundos; las siguientes reutilizan la caché.

Usa los scripts para construir la salida final: además de mdBook, retiran los suplementos
de impresión y los recursos interactivos fuera del piloto. `mdbook build` y `mdbook serve`
por sí solos generan una salida intermedia sin esa finalización.

## Verificación

```bash
./scripts/verify.sh
```

El script realiza, como mínimo:

1. Genera el glosario del lector desde `GLOSSARY.md`.
2. Inyecta las anclas originales en los encabezados traducidos.
3. Comprueba la estructura de todas las unidades contra `reference/src` (si está
   disponible) o contra el mapa de anclas.
4. Construye el sitio con mdBook y finaliza el HTML (impresión y recursos).
5. Comprueba enlaces internos, anclas y ausencia de textos sin traducir evidentes.

Para una unidad concreta:

```bash
python3 scripts/verify_unit.py ch04-01-what-is-ownership.md
```

Para validar la capa interactiva y sus pruebas de navegador:

```bash
python3 scripts/check_interactive.py book
npm ci
npx playwright install chromium
npm run test:interactive
```

Para compilar y ejecutar las pruebas de todos los ejemplos de código:

```bash
./scripts/test_examples.sh
```

Este último comando usa explícitamente la toolchain 1.99 para que `trpl` y
`rustdoc` compartan la misma versión.

## Sincronización con el original

El repositorio parte del historial oficial. Para preparar una actualización:

```bash
./scripts/sync-upstream.sh
```

El script crea una rama `sync/upstream-AAAA-MM-DD` y fusiona `upstream/main`. Resuelve los
conflictos conservando la traducción, actualiza `reference/src/`, regenera las anclas y
ejecuta las verificaciones. La rama de trabajo actual es `main`; no se publica nada desde el
script.

## Decisiones de localización

- **Idioma HTML:** `language = "es"` en `book.toml`; mdBook genera `lang="es"`.
- **Interfaz:** se localizan plantillas y cadenas de JavaScript mediante
  `theme/index.hbs`, `theme/book.js` y `theme/i18n.js`. No se modifica el núcleo de
  mdBook.
- **Notas:** el preprocesador `mdbook-trpl-note` acepta `Note:` y `Nota:`.
- **Listados:** `mdbook-trpl-listing` muestra «Archivo:» y «Listado N.º:»; las etiquetas
  `<Listing>` y sus atributos `number` y `file-name` no se traducen.
- **Anclas:** se conservan los identificadores ingleses de los encabezados mediante
  `{#...}` para no romper enlaces.
- **Código:** no se traduce; los comentarios permanecen en inglés.
- **Enlaces externos:** se conservan las URL originales.

## Licencia

El libro original y esta adaptación se distribuyen bajo licencia dual MIT/Apache-2.0.
Consulta [`LICENSE-MIT`](LICENSE-MIT), [`LICENSE-APACHE`](LICENSE-APACHE) y
[`COPYRIGHT`](COPYRIGHT).
