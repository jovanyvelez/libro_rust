# Informe de calidad

## 1. Línea base clásica

Fecha: 2026-12-08. Referencia local: etiqueta `baseline-edicion-clasica-2026-12-08`,
commit `d168a70`.

| Métrica | Valor |
|---|---|
| Tamaño del sitio | 16 MB |
| Archivos generados | 205 |
| Páginas HTML | 139 |
| `index.html` | 22 946 bytes |
| `ch04-01-what-is-ownership.html` | 58 655 bytes |
| `print.html` | 2 068 499 bytes |
| Índice de búsqueda | ~6,3 MB |
| `book.js` | 32 KB |
| `searcher.js` | 20 KB |
| `highlight.js` | 136 KB |

Comprobaciones iniciales:

- `./scripts/build.sh`: correcto.
- `./scripts/verify.sh`: correcto.
- 345 enlaces internos, 0 anclas rotas.
- 111 páginas con anclas originales.
- 114 unidades estructuralmente conformes.
- `mdbook test`: correcto.

Accesibilidad inicial de la página clásica `ch04-01` con axe-core:

- `aria-allowed-attr` en `#mdbook-sidebar-toggle`.
- `aria-valid-attr` por `aria-role` en las notas semánticas (corregido después en el
  preprocesador local).
- `scrollable-region-focusable` en `.language-console`.
- `target-size` en un enlace activo de la barra lateral.

La línea base no incluía pruebas de navegador ni auditoría axe automatizada; se
incorporaron durante esta evolución para poder comparar.

## 2. Resultado histórico tras el piloto

| Métrica | Antes | Después |
|---|---:|---:|
| `index.html` | 22 946 B | 23 091 B |
| `ch04-01` | 58 655 B | 73 735 B |
| `print.html` | 2 068 499 B | 2 072 626 B |
| CSS interactivo | — | 8 408 B |
| JS interactivo | — | 15 592 B |
| Cuestionarios | — | 7 |
| Visualizaciones | — | 3 |

Medición local del 2026-12-08 tras corregir la revisión. El incremento de `ch04-01`
frente a la variante clásica actual (58 790 B) es de **14 945 bytes** sin comprimir.
Frente a la línea base histórica también hay diferencias del tema y accesibilidad.
El CSS y JS interactivos solo se referencian en las cuatro páginas del piloto.
`print.html` no contiene los suplementos ni carga sus recursos. La variante clásica
elimina también los archivos generados de esos recursos; conserva `a11y.css` y `a11y.js`.

## 3. Pruebas del piloto antes de la consolidación

### Construcción y contenido

```text
./scripts/build.sh                         OK
./scripts/build-classic.sh                 OK
./scripts/verify.sh                        OK
./scripts/test_examples.sh                 OK
python3 scripts/check_interactive.py book  OK: 7 quizzes, 3 visualizaciones
```

- Enlaces internos: **346**, 0 rotos.
- Anclas: **111 páginas**.
- Unidades clásicas: **114**.
- La variante clásica no contiene `.trpl-layer`.
- `python3 scripts/check_interactive.py --classic book-classic`: correcto.
- `python3 scripts/stage_classic.py`: publica la copia clásica en `book/clasico/`; enlaces y
  anclas se comprueban también en esa ruta.
- 8 pruebas Python: siete regresiones del HTML generado y una con cinco casos contrastados
  contra rustc (E0382, E0502, E0106, copia de enteros y pánico por límite UTF-8).

### Navegador

```text
npm run test:interactive
23 passed
```

Cubre:

- capa oculta por defecto;
- activación, persistencia y desactivación;
- teclado;
- respuesta correcta e incorrecta;
- reintento;
- progreso persistente;
- visualizaciones por pasos;
- marcado de sección;
- enlace de continuación;
- móvil sin desbordamiento horizontal;
- ausencia de peticiones externas atribuibles a la capa;
- funcionamiento sin JavaScript;
- estructura accesible;
- recursos ausentes fuera del piloto y en la variante estrictamente clásica;
- edición clásica servida en `/clasico/` sin la capa interactiva;
- impresión sin suplementos;
- conservación de la reanudación durante la lectura clásica y seguimiento de anclas activo;
- bloques Rust sin playground ni ejecución externa;
- radios bloqueados después de comprobar y reactivados al reintentar.

Playwright reconstruye ambas variantes y arranca servidores propios en 18766 y 18767.
No reutiliza servidores existentes; un puerto ocupado hace fallar la ejecución.

### Accesibilidad

- axe-core sobre la capa interactiva: **0 violaciones** con etiquetas WCAG 2.0/2.1/2.2 A y AA.
- axe-core sobre las cuatro páginas del piloto con el modo activo: **0 violaciones**.
- Los diagramas de memoria tienen grupos nombrados y cabeceras con rol; la tabla de permisos
  incluye `caption` y `scope`.
- Se corrigieron los problemas heredados detectados en la línea base:
  - las notas usan `role="note"` en lugar de `aria-role`;
  - el control de la barra lateral tiene rol de botón y navegación por teclado;
  - los bloques de código desplazables reciben foco y una etiqueta;
  - el enlace activo de la barra lateral alcanza el tamaño táctil mínimo.
- La auditoría final corrigió el contraste de enlaces en los temas oscuros; axe no
  detectó infracciones en la portada, `/clasico/` y la página de tiempos de vida en
  viewport móvil y tema oscuro.

No se declara conformidad WCAG completa: la auditoría automatizada no sustituye la revisión
manual con lectores de pantalla ni las pruebas con personas.

## 4. Rendimiento y privacidad

- Sin frameworks, fuentes adicionales ni servicios de terceros para la capa.
- Sin peticiones de red iniciadas por `interactive.js`.
- Sin telemetría, cuentas ni cookies.
- Progreso en `localStorage`, con exportación y restablecimiento.
- `prefers-reduced-motion` respetado; no hay animaciones decorativas.
- El sitio sigue siendo estático y compatible con GitHub Pages.

Las peticiones a `play.rust-lang.org` que aparecen al cargar algunas páginas provienen del
playground clásico de mdBook y existían antes de esta evolución. No forman parte de la capa
interactiva.

## 5. Limitaciones

- No hay estudio con estudiantes reales.
- No hay prueba con lector de pantalla real.
- No hay medición en hardware modesto ni perfil de red lento.
- El análisis de Brown es una inspección del repositorio, no una reproducción completa de su
  sitio.
- La revisión editorial independiente de los textos interactivos está pendiente.

## 6. Consolidación de la versión 1.0

La referencia local `baseline-consolidacion-1.0` apunta a `35209b2`. Antes de editar se
confirmaron HTTP 200 para la portada, la página de propiedad y `/clasico/` en el sitio
público; se verificaron construcción, ejemplos de Rust y 23 pruebas de navegador en
Chromium. La primera ejecución de navegador se vio impedida por un servidor de pruebas
que había quedado tras la interrupción; al cerrarlo, la misma batería completó.

| Criterio | Evidencia local y límite |
|---|---|
| Fidelidad y navegación | 114 unidades en el seguimiento; 357 enlaces internos y 111 páginas con anclas verificadas. No se editaron los capítulos clásicos ni los listados. Los añadidos editoriales están en la página «Acerca de esta edición» y en el glosario generado. |
| Cobertura | Revisión heurística por capítulo en `PEDAGOGY.md`. Propiedad, tiempos de vida y una prueba de mutabilidad: 11 cuestionarios, 3 diagramas, una tabla comparativa y 2 ejercicios con pistas. Los demás capítulos aprovechan los ejemplos y proyectos clásicos. |
| Diagnósticos y práctica | 18 comprobaciones con `rustc` 1.99.1 dentro de la batería Python: 10 fragmentos de actividades y 8 diagnósticos, con código y mensaje original verificados. `mdbook test` también pasó. |
| Pruebas de navegador | 32 pruebas Playwright superadas en Chromium. Sin infracciones detectadas por axe en las seis páginas con actividades y en el paso auditado del diagrama oscuro. Incluye sesión nueva sin progreso heredado, exportación y restablecimiento. |
| Glosario y portada | Búsqueda en Chromium con `ownership` y `propiedad`; enlace directo al diagrama desde la portada, sin scripts interactivos en la portada. `GLOSSARY.md` sigue siendo la fuente única. |
| Banco de Brown | Primer lote de 3 preguntas adaptadas (respuesta corta, Tracing y opción única), con los tres tipos y trazabilidad en `BROWN_QUIZ_INVENTORY.md`; quedan 219 preguntas de la revisión `88250e0`. |
| Recursos y privacidad | 6218 referencias locales a recursos HTML (imágenes, scripts, hojas de estilo e iframes) comprobadas en el artefacto, sin archivos faltantes. Las actividades no ejecutan código en el navegador. La edición base conserva su integración previa con el Playground. |
| Publicación y mantenimiento | `./scripts/build.sh` construye `book/` con `/clasico/`. El artefacto se probó localmente. Publicación manual documentada en `PUBLISHING.md`; sin ejecución remota para esta consolidación. |
| Atribución | Licencias MIT y Apache del libro y de la copia consultada de Brown comprobadas localmente; mdBook y herramientas de pruebas registrados en `CREDITS.md`. Aquascope y `mdbook-quiz` siguen sin incorporarse. |
| Cierre editorial | 33 unidades con revisión independiente registrada; 81 verificadas automáticamente y por muestreo. No se certifica una edición independiente nueva de esas 81 unidades. La revisión pedagógica realizada aquí es heurística. |

### Tamaño de la salida

Bytes de HTML sin comprimir y con gzip local (`mtime=0`), antes → después. El dato de
gzip mide tamaño, no latencia ni experiencia en una red real.

| Página | Bytes HTML | Bytes gzip |
|---|---:|---:|
| Portada | 23 091 → 23 943 | 6680 → 7034 |
| Propiedad | 73 735 → 78 818 | 20 692 → 21 988 |
| Tiempos de vida | 72 449 → 75 909 | 18 435 → 19 470 |
| Mutabilidad (cap. 3) | — → 38 063 | — → 11 362 |
| Impresión | 2 072 626 → 2 079 455 | 489 260 → 491 337 |

El aumento en impresión incluye las fichas estáticas de diagnóstico; no incluye las
actividades interactivas. El CSS y el JS de la capa suman 7619 bytes en gzip y no se
cargan en la portada ni en las páginas sin actividades. Las pruebas de navegador cubren el uso sin JavaScript, el modo
oscuro en pantalla estrecha y los controles mediante teclado. Las regresiones nuevas
detectaron contraste insuficiente en el diagrama oscuro y un solapamiento del índice con
los botones de progreso. Se corrigieron los colores y el panel quedó dentro de la zona
desplazable del índice. También se corrigió una carrera del script de mdBook que
podía producir un `TypeError` intermitente al cargar los metadatos del playground. No se probó con estudiantes,
lectores de pantalla ni dispositivos físicos, y no se declara conformidad WCAG completa.

La consulta al libro oficial y a la introducción de Brown respondió HTTP 200;
`book.rustlang-es.org` devolvió HTTP 403 desde este entorno. Eso no permite determinar
si el sitio es accesible desde otros clientes. No se ha verificado una sincronización
con una revisión oficial posterior.

### Registro de la auditoría final

- **Alcance:** auditoría de lanzamiento de la candidata 1.0, sin nuevas funcionalidades,
  dependencias ni cambios arquitectónicos. Punto de comparación:
  `baseline-consolidacion-1.0` (`35209b2`).
- **Contenido clásico:** `git diff` no muestra cambios en `src/ch*` ni en `listings/`.
  Las únicas fuentes editoriales modificadas son `src/acerca-de-esta-edicion.md` y el
  glosario generado desde `GLOSSARY.md`.
- **Comentarios pedagógicos:** los listados oficiales conservan sus comentarios en inglés,
  como exige la política de fidelidad; las aclaraciones se ofrecen en prosa fuera del
  código. No había comentarios pedagógicos propios que requirieran traducción.
- **Portada:** el aviso enlaza directamente al modo interactivo, sin cargar CSS/JS de la
  capa desde la portada. La prueba de sesión nueva verifica que no hay progreso heredado.
- **Comprobaciones ejecutadas:** `./scripts/verify.sh`, `./scripts/test_examples.sh`,
  `npm run test:interactive` y las comprobaciones de recursos del artefacto. Los
  resultados concretos son los de la tabla anterior.
- **Defectos corregidos:** contraste del diagrama en tema oscuro, solapamiento del panel
  de progreso con el índice, documentación de sincronización desactualizada y conteos
  editoriales/estadísticos obsoletos.
- **Mejoras opcionales, no bloqueantes:** estudio con estudiantes, pruebas con lector de
  pantalla real, revisión editorial independiente de las 81 unidades no revisadas,
  ampliación de actividades y evaluación de notas personales. No se presentan como
  completadas.
