# El lenguaje de programación Rust — edición comunitaria en español

[Edición interactiva](https://jovanyvelez.github.io/libro_rust/) ·
[Edición clásica](https://jovanyvelez.github.io/libro_rust/clasico/) ·
[Repositorio](https://github.com/jovanyvelez/libro_rust)

Edición comunitaria en español de [*The Rust Programming Language*](https://doc.rust-lang.org/book/),
el libro oficial de Rust. El proyecto ofrece dos formas de leer la misma obra, generadas
a partir de una única traducción:

- **Edición clásica:** traducción fiel del libro oficial, con navegación, búsqueda y
  ejemplos originales. Funciona sin JavaScript y conserva la experiencia de lectura
  convencional.
- **Edición interactiva:** el mismo texto clásico, con una capa educativa opcional de
  cuestionarios, visualizaciones, ejercicios y retroalimentación pedagógica, además de
  recursos complementarios sobre la compilación y la lectura de diagnósticos.

La edición interactiva se publica en la raíz del sitio y la clásica en
`/clasico/`. La portada permite elegir edición y un selector permanente conserva el
capítulo y el ancla cuando existe una página equivalente. El progreso de la capa
interactiva se guarda solo en `localStorage`; no hay cuentas, telemetría ni servicios
externos.

Este repositorio es una adaptación independiente. **No es una publicación oficial del
proyecto Rust ni de Brown University.**

## Estado

La traducción clásica está completa: **114 unidades y 188 615 palabras**, con 33 unidades
revisadas de forma independiente y 81 verificadas de forma automatizada. La página
complementaria de compilación no forma parte de esas 114 unidades del original. La
candidata 1.0 incluye:

- **47 cuestionarios** en diez páginas de los capítulos 1, 3, 4 y 10;
- **30 preguntas adaptadas** del banco de Brown University y **17 actividades propias**;
- cobertura completa del capítulo 3: **20 de 20** preguntas de Brown;
- cinco visualizaciones estáticas, dos ejercicios con pistas y ocho fichas de diagnóstico;
- una introducción complementaria a la compilación y una guía de diagnóstico con anatomía,
  método de lectura y errores agrupados por conocimientos previos;
- portada con las dos ediciones, selector permanente y metadatos de publicación;
- progreso local con exportación, restablecimiento y enlace de continuación.

La cobertura de Brown es **30 de 222** preguntas. Las 192 restantes están clasificadas
pregunta a pregunta como pendientes, excluidas o duplicadas. No se presenta la cobertura
parcial como total. Consulta [`BROWN_QUIZ_INVENTORY.md`](BROWN_QUIZ_INVENTORY.md),
[`data/brown-quiz-inventory.json`](data/brown-quiz-inventory.json),
[`PROGRESS.md`](PROGRESS.md) e [`INTERACTIVE_STATUS.md`](INTERACTIVE_STATUS.md).

Comprobaciones principales ya superadas:

- `./scripts/build.sh` sin advertencias de HTML.
- 372 enlaces internos y 111 páginas con las anclas originales conservadas.
- Enlaces a la documentación oficial normalizados a `doc.rust-lang.org`; 30 destinos
  únicos comprobados con HTTP 200.
- Pruebas de navegador, Python y Rust; los detalles y la cifra vigente están en
  [`QA_REPORT.md`](QA_REPORT.md).
- Estructura, bloques de código y directivas verificados en las 114 unidades.
- Ejemplos de código compilados y ejecutados con `mdbook test`.
- Búsqueda comprobada con palabras acentuadas, `ñ`, términos en inglés y equivalentes en
  español.
- Auditoría terminológica sin incidencias y glosario del lector generado desde
  [`GLOSSARY.md`](GLOSSARY.md).
- La capa interactiva no realiza peticiones externas y pasa axe-core; la edición clásica
  funciona sin JavaScript.

## Fuente de verdad

| Dato | Valor |
|---|---|
| Repositorio original | <https://github.com/rust-lang/book> |
| Revisión fijada | `c976903459e37407cfa6964530ea3469957b3549` (25 de noviembre de 2026) |
| Edición del libro | 3.ª edición, Rust 2024 |
| Versión de Rust del texto | 1.99.1 (15 de octubre de 2026) |
| Rust del proyecto | 1.99 (archivo `rust-toolchain`) |
| mdBook | 0.5.1 |
| Banco de cuestionarios de Brown | `88250e0392cef0622f318e35469108d68694c1f7` |

La revisión se eligió por corresponder a la edición estable publicada en el sitio oficial
en el momento de iniciar el proyecto. `origin` apunta a la edición española; consulta
[`UPSTREAM.md`](UPSTREAM.md) para comparar revisiones oficiales.

## Las dos ediciones

### Edición clásica

Es la traducción del libro oficial. Conserva la estructura, los listados, las anclas y
las URLs del original, y no depende de JavaScript para leer, navegar o imprimir. La
portada clásica sigue siendo la página de título del libro. Incluye además la página
complementaria de compilación, marcada explícitamente como recurso adicional de esta
edición.

### Edición interactiva

Es la misma fuente clásica con una capa adicional que el lector activa cuando quiere.
Las actividades se intercalan junto a los conceptos que requieren y no sustituyen el
texto oficial. La capa se puede desactivar; el progreso se guarda solo en el navegador.
La portada nueva es una página estática: no carga el JavaScript de la capa; solo el
pequeño script del selector de edición, que es opcional y no interviene en la lectura.

## Procedencia y aportaciones de Brown University

El banco de cuestionarios de la edición experimental de Brown University se inventarió
con su revisión y sus licencias. Las adaptaciones conservan:

- el archivo, la revisión y el identificador de la pregunta original en `data-source`;
- la atribución al Cognitive Engineering Lab;
- la licencia dual MIT/Apache-2.0;
- la distinción entre preguntas integradas, pendientes, excluidas y duplicadas.

No se integran Aquascope ni `mdbook-quiz`. Las preguntas que dependen de la interfaz de
Aquascope se excluyen en lugar de convertirse en una versión pedagógicamente inferior.
La cobertura actual es 30/222 y se puede reproducir con
`scripts/inventory_brown_quizzes.py`.

## Política editorial

- Se conserva la estructura, los ejemplos, los listados y las anclas del libro oficial.
- El código, las palabras clave, los comandos y los mensajes del compilador no se
  traducen.
- Los comentarios de los listados oficiales se conservan en inglés por fidelidad; las
  explicaciones pedagógicas se ofrecen fuera del código.
- Los términos traducibles siguen [`GLOSSARY.md`](GLOSSARY.md) y
  [`STYLE_GUIDE.md`](STYLE_GUIDE.md).
- Las decisiones estructurales se registran en [`DECISIONS.md`](DECISIONS.md).
- Las actividades adicionales se identifican como material de esta edición y se validan
  con `rustc` cuando su comportamiento forma parte de la respuesta.
- No se publican cifras de cobertura que no se puedan verificar en el inventario.

## Estructura del proyecto

```text
.
├── book.toml                 # Configuración de mdBook (título, idioma, preprocesadores)
├── src/                      # Fuente del libro en español, con los nombres originales
│   ├── SUMMARY.md            # Índice y jerarquía del libro
│   ├── index.md              # Marcador de la portada interactiva
│   ├── como-funciona-la-compilacion.md  # Recurso complementario de compilación
│   ├── appendix-08-glosario.md  # Glosario del lector (generado)
│   └── acerca-de-esta-edicion.md
├── interactive/              # Capa educativa y portada de la edición interactiva
├── listings/                 # Listados de código originales, sin modificar
├── packages/
│   ├── trpl/                 # Crate de apoyo usado por los ejemplos
│   └── mdbook-trpl/          # Preprocesadores del libro (notas y listados)
├── theme/                    # Tema, localización, capa interactiva y selector de edición
├── tests/                    # Pruebas Playwright y regresiones Python
├── scripts/                  # Construcción, verificación, metadatos e inventario
├── data/                     # Anclas, estado, inventario de Brown y datos del sitio
├── reference/src/            # Fuente inglesa fijada para comparación y verificación
├── GLOSSARY.md               # Fuente de verdad terminológica
├── STYLE_GUIDE.md            # Guía de estilo y checklist
├── AGENTS.md                 # Contexto operativo para agentes
├── ARCHITECTURE.md           # Arquitectura clásica + interactiva
├── BROWN_ANALYSIS.md         # Evaluación de la edición de Brown
├── BROWN_QUIZ_INVENTORY.md   # Inventario y cobertura del banco de cuestionarios
├── PEDAGOGY.md               # Criterios pedagógicos
├── ROADMAP.md                # Plan de evolución
├── INTERACTIVE_STATUS.md     # Estado de la capa interactiva
├── QA_REPORT.md              # Línea base y resultados de calidad
├── PUBLISHING.md             # Publicación, metadatos y verificaciones previas
├── COMPATIBILITY.md          # Versiones y compatibilidad
├── DECISIONS.md              # Registro de decisiones
├── UPSTREAM.md               # Estrategia de sincronización
├── CREDITS.md                # Atribuciones
└── PROGRESS.md               # Seguimiento por unidad
```

## Requisitos

- Rust 1.99 (el archivo `rust-toolchain` lo selecciona automáticamente con `rustup`).
- mdBook 0.5.1.
- Python 3.10 o posterior, solo para los scripts de verificación y generación.
- Node.js 20 o posterior para las pruebas de navegador.

Instalación de las herramientas:

```bash
rustup toolchain install 1.99 --profile minimal -c rust-docs
cargo install mdbook --locked --version 0.5.1
npm ci
npx playwright install chromium
```

## Construcción

```bash
./scripts/build.sh
```

El resultado queda en `book/`, incluida la ruta `book/clasico/`. La capa interactiva está
oculta hasta que se activa desde el botón **Interactivo** o desde la portada. Para
reconstruir solo la variante estrictamente clásica:

```bash
./scripts/build-classic.sh
```

La variante clásica se copia también a `book/clasico/`, que se publica en `/clasico/`
dentro del mismo sitio. `scripts/finalize_site.py` añade después los metadatos, el
selector de edición, `sitemap.xml` y `robots.txt`.

Para previsualizar el sitio:

```bash
python3 -m http.server 8766 --bind 127.0.0.1 -d book
```

`mdbook build` ejecuta los preprocesadores `mdbook-trpl-note`, `mdbook-trpl-listing` y
`trpl-interactive`, que requieren compilar `packages/mdbook-trpl` con la toolchain fijada.
La primera compilación tarda unos segundos; las siguientes reutilizan la caché.

Usa los scripts para construir la salida final: además de mdBook, retiran los suplementos
de impresión y los recursos interactivos fuera de las páginas con actividades.
`mdbook build` y `mdbook serve` por sí solos generan una salida intermedia sin esa
finalización.

## Verificación

```bash
./scripts/verify.sh
```

El script realiza, como mínimo:

1. Genera el glosario del lector desde `GLOSSARY.md`.
2. Inyecta las anclas originales en los encabezados traducidos.
3. Comprueba la estructura de todas las unidades contra `reference/src` (si está
   disponible) o contra el mapa de anclas.
4. Construye el sitio con mdBook y finaliza el HTML (impresión, recursos y metadatos).
5. Comprueba enlaces internos, anclas y ausencia de textos sin traducir evidentes.
6. Valida la capa interactiva, los cuestionarios, los recursos y la variante clásica.
7. Ejecuta las pruebas Python y Rust.

Para una unidad concreta:

```bash
python3 scripts/verify_unit.py ch04-01-what-is-ownership.md
```

Para validar la capa interactiva y sus pruebas de navegador:

```bash
python3 scripts/check_interactive.py book
python3 scripts/check_interactive.py --classic book-classic
python3 -m unittest discover -s tests -p 'test_*.py'
npm run test:interactive
```

Para compilar y ejecutar las pruebas de todos los ejemplos de código:

```bash
./scripts/test_examples.sh
```

Este último comando usa explícitamente la toolchain 1.99 para que `trpl` y `rustdoc`
compartan la misma versión.

## Publicación y metadatos

El workflow **Edición en español** publica automáticamente cada push a la rama
`interactive` en GitHub Pages. `main` conserva la línea histórica clásica. No se debe
publicar ni hacer push sin autorización del responsable del proyecto; consulta
[`PUBLISHING.md`](PUBLISHING.md).

Estrategia de metadatos:

- ambas ediciones son indexables y tienen título y descripción propios;
- cada página declara un canónico autorreferente;
- las ediciones se enlazan con `rel="alternate"` sin canibalizar una en la otra;
- se generan Open Graph, `sitemap.xml` y `robots.txt` sin servicios de seguimiento ni
  herramientas comerciales de SEO;
- `print.html` y `404.html` quedan fuera de la indexación.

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

## Contribuir

1. Lee [`AGENTS.md`](AGENTS.md), [`STYLE_GUIDE.md`](STYLE_GUIDE.md),
   [`GLOSSARY.md`](GLOSSARY.md) y [`DECISIONS.md`](DECISIONS.md).
2. Abre una incidencia o propone un cambio pequeño y acotado.
3. Ejecuta la línea base antes de modificar: `git status --short`,
   `./scripts/build.sh` y `./scripts/verify.sh`.
4. Añade o actualiza pruebas antes de ampliar la capa interactiva.
5. Conserva URLs, anclas, ejemplos y licencias.
6. No añadas frameworks, dependencias, telemetría ni servicios externos sin justificarlo
   en [`DECISIONS.md`](DECISIONS.md).

Las correcciones editoriales, las adaptaciones de Brown y las mejoras de accesibilidad
son bienvenidas. La revisión independiente, las pruebas con estudiantes y las pruebas con
lectores de pantalla reales siguen pendientes; no se declaran como completadas.

## Licencia

El libro original y esta adaptación se distribuyen bajo licencia dual MIT/Apache-2.0.
Consulta [`LICENSE-MIT`](LICENSE-MIT), [`LICENSE-APACHE`](LICENSE-APACHE) y
[`COPYRIGHT`](COPYRIGHT). Las atribuciones completas, incluidas las del banco de
cuestionarios de Brown University, están en [`CREDITS.md`](CREDITS.md).

Rust y el logotipo de Rust son marcas del proyecto Rust. Los nombres de las herramientas
pertenecen a sus respectivos proyectos. Esta edición no reclama titularidad sobre ellos.

## Mantenimiento

El proyecto se mantiene de forma comunitaria. Las tareas de mantenimiento incluyen
detectar cambios upstream, revisar cuestionarios afectados por cambios del compilador,
actualizar dependencias de pruebas y publicar solo después de la validación completa.
Consulta [`ROADMAP.md`](ROADMAP.md) para las fases abiertas y [`QA_REPORT.md`](QA_REPORT.md)
para las limitaciones conocidas.
