# Informe de calidad

> Las secciones 1–5 documentan la línea base histórica y el piloto. Las cifras
> vigentes de la candidata 1.0, tras la consolidación de la portada, el selector de
> edición y el lote de Brown, están en la sección 6.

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

## 6. Consolidación final de la candidata 1.0 (2026-12-08)

La referencia local `baseline-consolidacion-1.0` apunta a `35209b2`. La consolidación
final añade la portada con dos ediciones, el selector permanente, metadatos por página,
el lote completo del capítulo 3 de Brown y una auditoría del código de los cuestionarios.
La validación local se ejecutó sobre la rama `interactive`; **no se realizaron cambios
remotos ni se publicó desde este entorno durante esta intervención**.

| Criterio | Evidencia local y límite |
|---|---|
| Fidelidad y navegación | 114 unidades en el seguimiento; 372 enlaces internos y 111 páginas con anclas verificadas. No se editaron los capítulos clásicos ni los listados. Los añadidos editoriales están en la página «Acerca de esta edición», el glosario generado y la capa interactiva. |
| Cobertura | 47 cuestionarios en diez páginas (recurso de compilación, capítulos 3, 4 y 10); 5 diagramas, una tabla comparativa y 2 ejercicios con pistas. El capítulo 3 tiene cobertura completa de Brown (20/20). |
| Diagnósticos y práctica | 36 casos Rust dentro de la batería Python: 15 Tracing, 8 fragmentos de opción múltiple, 2 ejercicios, 8 diagnósticos del catálogo y 3 diagnósticos de anatomía (error de tipos, ayuda de mutabilidad y advertencia). `rustc --edition=2024` comprueba compilación, salida y línea del error primario; los diagnósticos de anatomía se comparan con la salida real. `mdbook test` también pasó. |
| Pruebas de navegador | **52 pruebas Playwright superadas** en Chromium. Cubren portada, selector de edición, metadatos, copia de código, teclado, móvil, temas claro/oscuro, cuestionarios de los tres tipos, selección múltiple, página de compilación, avisos del capítulo 1, persistencia, ausencia de peticiones externas y variante clásica. |
| Glosario, compilación y portada | Búsqueda en Chromium con `ownership` y `propiedad`; la portada presenta dos tarjetas y sus botones no generan navegación circular. La portada es estática: no carga `interactive.js`; solo el CSS de la capa y el pequeño `edition.js` del selector. El recurso de compilación enlaza desde el capítulo 1 y el glosario; `GLOSSARY.md` sigue siendo la fuente única. |
| Banco de Brown | 30 preguntas adaptadas de la revisión `88250e0`: 20 del capítulo 3, 6 del capítulo 4 y 4 del capítulo 10. Quedan 142 pendientes y 49 exclusiones documentadas; 1 está duplicada por una actividad propia. Inventario por pregunta en `BROWN_QUIZ_INVENTORY.md` y `data/brown-quiz-inventory.json`. |
| Recursos y privacidad | 425 archivos generados y 280 páginas HTML en el artefacto final, incluidas las dos ediciones. Las actividades no ejecutan código en el navegador. La edición base conserva su integración previa con el Playground. |
| Publicación y mantenimiento | `./scripts/build.sh` construye `book/` con `/clasico/`, metadatos, selector, `sitemap.xml` (274 URL), `robots.txt` y `og-cover.png`. El workflow publica automáticamente desde `interactive`; `main` se conserva como línea histórica. |
| Atribución | Licencias MIT y Apache del libro y del banco consultado de Brown comprobadas localmente; mdBook y herramientas de pruebas registrados en `CREDITS.md`. Aquascope y `mdbook-quiz` siguen sin incorporarse. |
| Cierre editorial | 33 unidades con revisión independiente registrada; 81 verificadas automáticamente y por muestreo. No se certifica una edición independiente nueva de esas 81 unidades. La revisión pedagógica realizada aquí es heurística. |

### Integridad del código de los cuestionarios

- Auditoría de todas las etiquetas `<code>` de la capa: 0 comillas tipográficas, 0
  apóstrofos tipográficos, 0 espacios duros o invisibles y 0 guiones Unicode en código.
- Comparación entre el HTML fuente y el HTML generado: las opciones, los textos y los
  fragmentos de código conservan su contenido e indentación.
- Prueba de navegador: el código mostrado y el copiado por el botón coinciden en dos
  bloques representativos, incluido el Tracing de Brown.
- La causa de las comillas tipográficas del informe externo **no se reprodujo** ni en el
  TOML de origen, ni en `interactive/*.html`, ni en el HTML publicado. No hay una opción
  de tipografía inteligente en mdBook que las introduzca. Se añadieron guardas para
  detectar cualquier regresión futura.
- Los enlaces a la documentación oficial se normalizan en la salida publicada: 30 destinos
  únicos de `reference`, `std`, `nomicon` y `unstable-book` respondieron HTTP 200.
- La anatomía de diagnósticos se comprueba contra la salida real de `rustc 1.99`:
  `E0308` con `expected`/`found`, `E0384` con un bloque `help` y una advertencia de
  variable sin usar. Los fragmentos del catálogo conservan sus 8 anclas públicas.

### Tamaño de la salida

Bytes de HTML sin comprimir y con gzip local (`mtime=0`), antes → después. El dato de
gzip mide tamaño, no latencia ni experiencia en una red real.

| Página | Bytes HTML | Bytes gzip |
|---|---:|---:|
| Portada interactiva | 28 351 | 7 961 |
| Compilación (recurso) | 69 446 | 17 000 |
| Propiedad | 87 335 | 23 470 |
| Tiempos de vida | 89 169 | 21 804 |
| Mutabilidad (cap. 3) | 55 083 | 13 951 |
| Impresión | 2 106 144 | 500 276 |

El artefacto final ocupa 32 MB e incluye las dos ediciones; la copia clásica ocupa 16 MB.
La portada carga el CSS de la capa y `edition.js` (selector), pero no `interactive.js`. Las pruebas de navegador cubren
el uso sin JavaScript, el modo oscuro en pantalla estrecha y los controles mediante
teclado. Las regresiones nuevas detectaron contraste insuficiente en el enlace activo del
índice en los temas `navy` y `ayu`, y un solapamiento del selector de edición con la tabla
de contenidos; ambos se corrigieron. También se corrigió una carrera del script de mdBook
que podía producir un `TypeError` intermitente al cargar los metadatos del playground. No
se probó con estudiantes, lectores de pantalla ni dispositivos físicos, y no se declara
conformidad WCAG completa.

La consulta al libro oficial y a la introducción de Brown respondió HTTP 200;
`book.rustlang-es.org` devolvió HTTP 403 desde este entorno. Eso no permite determinar
si el sitio es accesible desde otros clientes. No se ha verificado una sincronización
con una revisión oficial posterior.

### Registro de la auditoría final

- **Alcance:** mejora pedagógica acotada a la introducción a la compilación y a la guía
  de diagnósticos, sin dependencias nuevas, sin cambios en los listados y sin rehacer la
  arquitectura. Punto de comparación: `baseline-consolidacion-1.0` (`35209b2`).
- **Contenido clásico:** `git diff` no muestra cambios en `src/ch*` ni en `listings/`.
  Las fuentes editoriales modificadas son `src/index.md` (marcador de portada),
  `src/SUMMARY.md` (entrada de portada y del recurso), `src/title-page.md` (enlace de
  traducciones), `src/acerca-de-esta-edicion.md` (guía de diagnósticos),
  `src/como-funciona-la-compilacion.md` (recurso nuevo), `GLOSSARY.md` y el glosario
  generado; además de `interactive/` para las actividades y los avisos.
- **Comentarios pedagógicos:** los listados oficiales conservan sus comentarios en inglés,
  como exige la política de fidelidad; las aclaraciones se ofrecen en prosa fuera del
  código. No había comentarios pedagógicos propios que requirieran traducción.
- **Portada:** las dos tarjetas enlazan a `/clasico/` y al primer capítulo; el botón
  interactivo no apunta a la propia portada. La portada no carga `interactive.js`; solo
  el CSS de la capa y `edition.js`, y la prueba de sesión nueva verifica que no hay
  progreso heredado.
- **Comprobaciones ejecutadas:** `./scripts/verify.sh`, `./scripts/test_examples.sh`,
  `npm run test:interactive` (52 pruebas) y 19 pruebas Python. Los resultados concretos
  son los de la tabla anterior.
- **Defectos corregidos:** enlace `../reference/const_eval.html` roto en GitHub Pages y
  normalización de los demás enlaces `../std`, `../nomicon` y `../unstable-book` a
  `doc.rust-lang.org`; falta de una explicación del modelo de compilación antes de los
  diagnósticos; guía de errores sin anatomía ni orden por prerrequisitos; enlace
  `[traducciones]` sin resolver; títulos de diagnóstico con marcas Markdown; carrera de
  metadatos del playground; contraste del enlace activo del índice en temas oscuros;
  solapamiento del selector de edición con la tabla de contenidos; omisión de las
  preguntas de tipos de datos del capítulo 3; falta de pruebas para selección múltiple y
  errores de línea; documentación y conteos desactualizados.
- **Problema no reproducido:** las comillas tipográficas en código no aparecen en el TOML
  de origen, en la capa ni en el HTML publicado; se añadieron guardas automatizadas.
- **Mejoras opcionales, no bloqueantes:** estudio con estudiantes, pruebas con lector de
  pantalla real, revisión editorial independiente de las 81 unidades no revisadas,
  ampliación de actividades a otros capítulos y evaluación de notas personales. No se
  presentan como completadas.
