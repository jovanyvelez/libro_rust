# El lenguaje de programación Rust — edición en español

Edición comunitaria en español de [*The Rust Programming Language*](https://doc.rust-lang.org/book/),
el libro oficial de Rust. El objetivo es ofrecer una traducción completa, técnicamente
fiel y natural, manteniendo la estructura, los ejemplos y la experiencia de navegación
del original.

Este repositorio es una adaptación independiente. **No es una publicación oficial del
proyecto Rust.**

## Estado

La traducción integral clásica está completa: 114 unidades y 188 615 palabras, con 33
unidades revisadas de forma independiente. La candidata 1.0 incluye actividades
opcionales de propiedad (capítulo 4), tiempos de vida (capítulo 10) y una prueba breve
de mutabilidad (capítulo 3), ocho fichas de diagnóstico y una portada con acceso directo a la experiencia interactiva. La edición
clásica sigue siendo el modo predeterminado. Consulta [`PROGRESS.md`](PROGRESS.md) e
[`INTERACTIVE_STATUS.md`](INTERACTIVE_STATUS.md).

El sitio público se despliega automáticamente desde `interactive`; `main` conserva la
línea histórica clásica. La edición estrictamente clásica se mantiene en `/clasico/`.

Comprobaciones principales ya superadas:

- `./scripts/build.sh` sin advertencias de HTML.
- 357 enlaces internos y 111 páginas con las anclas originales conservadas.
- 31 pruebas de navegador y 8 pruebas Python; 18 casos contrastados con `rustc`.
- Estructura, bloques de código y directivas verificados en las 114 unidades.
- Ejemplos de código compilados y ejecutados con `mdbook test`.
- Búsqueda comprobada con palabras acentuadas, `ñ`, términos en inglés y equivalentes en español.
- Auditoría terminológica sin incidencias y glosario del lector generado desde `GLOSSARY.md`.
- Once cuestionarios de tres tipos, tres visualizaciones, una tabla comparativa y dos ejercicios con pistas.
- La capa interactiva no realiza peticiones externas y pasa axe-core; la edición clásica funciona sin JavaScript.
- Los comentarios de los listados oficiales se conservan en inglés por fidelidad; las explicaciones pedagógicas se ofrecen fuera del código, sin alterar los ejemplos.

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
en el momento de iniciar el proyecto. `origin` apunta a la edición española; consulta
[`UPSTREAM.md`](UPSTREAM.md) para comparar revisiones oficiales.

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
├── interactive/              # Capa educativa opcional (capítulos 3, 4 y 10)
├── tests/                    # Pruebas Playwright y regresiones Python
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
├── BROWN_QUIZ_INVENTORY.md   # Inventario del banco de cuestionarios
├── PEDAGOGY.md               # Criterios pedagógicos
├── ROADMAP.md                # Plan de evolución
├── INTERACTIVE_STATUS.md     # Estado de la capa interactiva
├── PILOT_REPORT.md           # Informe del piloto y su consolidación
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

El resultado queda en `book/`, incluida la ruta `book/clasico/`. La capa interactiva está
oculta hasta que se activa desde el botón **Interactivo** o desde el enlace de la portada.
Para reconstruir solo la variante estrictamente clásica:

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
de impresión y los recursos interactivos fuera de las páginas con actividades. `mdbook build`
y `mdbook serve` por sí solos generan una salida intermedia sin esa finalización.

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
python3 scripts/check_interactive.py --classic book-classic
python3 -m unittest discover -s tests -p 'test_*.py'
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

El historial local no acredita una ascendencia común con `rust-lang/book`, así que no se
recomienda fusionar automáticamente. Para comparar dos revisiones oficiales fijadas:

```bash
./scripts/sync-upstream.sh SHA_NUEVA SHA_BASE
```

El script obtiene las revisiones desde la URL oficial, muestra el delta y no crea ramas,
fusiona ni publica. La base predeterminada es la revisión fijada del proyecto. Aplica
manualmente los cambios sobre la traducción y conserva las anclas; consulta
[`UPSTREAM.md`](UPSTREAM.md).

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
