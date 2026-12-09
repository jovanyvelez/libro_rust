# Arquitectura de la edición interactiva

## 1. Decisión principal

Se mantiene **una sola fuente Markdown** y **una sola edición clásica** en `src/`. La capa
interactiva se inyecta durante la construcción mediante un preprocesador local de mdBook y
permanece oculta por defecto. El lector puede activarla sin cambiar de URL y sin perder su
posición de lectura.

```text
src/*.md  ──►  mdBook  ──►  libro clásico
                    │
                    └── + interactive/*.html (preprocesador local)
                              └── capa opcional, oculta por defecto
```

La variante estrictamente clásica se obtiene con:

```bash
./scripts/build-classic.sh
```

El script también copia esa variante a `book/clasico/`; el artefacto de Pages publica la
raíz con la capa opcional y `/clasico/` como edición estrictamente clásica.

## 2. Componentes

| Componente | Responsabilidad |
|---|---|
| `src/` | Texto clásico y ejemplos oficiales. No se contamina con contenido interactivo. |
| `interactive/manifest.json` | Mapa capítulo → archivos de la capa; metadatos del recorrido. |
| `interactive/*.html` | Actividades, explicaciones, visualizaciones y avisos adicionales. |
| `interactive/portada.html` | Portada de la edición interactiva con las dos tarjetas y los créditos. |
| `interactive/ch01-*-notice.html` | Avisos discretos que enlazan al recurso de compilación desde el capítulo 1. |
| `scripts/mdbook_interactive.py` | Preprocesador que añade la capa y sustituye la portada; retira la portada de la variante clásica. |
| `scripts/finalize_interactive.py` | Retira suplementos de `print.html`, referencias fuera de las páginas con actividades y recursos de la variante estrictamente clásica; marca la edición en `<html>`. |
| `scripts/finalize_site.py` | Añade metadatos, canónico, Open Graph, selector de edición, `sitemap.xml`, `robots.txt` y la imagen social. |
| `scripts/stage_classic.py` | Copia la variante clásica a `book/clasico/` y corrige su URL absoluta de 404. |
| `theme/interactive.css` | Estilos de la capa, quizzes, visualizaciones, panel de progreso y portada. |
| `theme/interactive.js` | Activación del modo, quizzes, visualizaciones y progreso local. |
| `theme/edition.css` | Estilos del selector permanente entre ediciones. |
| `theme/edition.js` | Conserva el ancla al cambiar de edición. |
| `theme/a11y.js` | Correcciones de accesibilidad del tema base (barra lateral y código desplazable). |
| `theme/a11y.css` | Correcciones visuales de accesibilidad compartidas por ambas variantes. |
| `scripts/check_interactive.py` | Validación de manifiesto, preguntas, opciones, respuestas, procedencia y enlaces. |
| `tests/` | Pruebas Playwright de comportamiento, persistencia, teclado, portada, metadatos y accesibilidad. |

## 3. Flujo de una página

1. mdBook carga el capítulo clásico.
2. `mdbook-trpl-note` y `mdbook-trpl-listing` procesan el contenido original.
3. `mdbook-interactive` usa `<!-- trpl-before: ID -->` y `<!-- /trpl-before -->` en los
   suplementos para insertar un bloque antes de un encabezado existente. Falla si el ancla
   no identifica un encabezado único. El material sin marcador queda al final.
4. Los scripts de construcción ejecutan `finalize_interactive.py`: eliminan los bloques
   delimitados por comentarios de `print.html` y las referencias a los recursos interactivos
   en páginas sin capa. La variante clásica elimina también esos archivos generados.
   El HTML de las actividades entra con `.interactive-only`, que CSS oculta por defecto.
5. La portada se genera desde `interactive/portada.html` y se sustituye en `index.md`
   durante el preprocesado. En la variante clásica se elimina esa página del libro; por
   eso `/clasico/` conserva la página de título original.
6. En el navegador, `theme/interactive.js` detecta si hay capa interactiva. Si existe:
   - añade el botón **Interactivo**;
   - añade el panel **Tu progreso** en la barra lateral;
   - restaura la preferencia de modo desde `localStorage`;
   - inicializa quizzes, visualizaciones y botones de finalización.
7. `theme/edition.js` conserva el ancla actual en los enlaces del selector de edición. El
   HTML estático ya contiene enlaces utilizables sin JavaScript; el script solo los mejora.
8. Si el lector nunca activa el modo, la experiencia es la clásica. Si JavaScript está
   desactivado, la capa sigue oculta y la lectura clásica funciona.

## 4. Por qué no se duplicó el libro

Alternativas evaluadas:

| Alternativa | Ventajas | Problemas | Resultado |
|---|---|---|---|
| Duplicar `src/` en `src-interactive/` | Separación total. | Duplica mantenimiento, traducciones y sincronización. | Descartada. |
| Rama o repositorio separado | Aislamiento. | Duplica publicación y enlaces. | Descartada. |
| Preprocesador que inyecta una capa oculta | Una fuente, URLs estables, modo opcional, sin duplicar texto. | El HTML adicional viaja en las páginas con actividades. | **Elegida.** |
| Sustituir el sitio por una SPA | Interactividad total. | Rompe la naturaleza de libro, la accesibilidad y la sincronización. | Descartada. |
| Integrar mdbook-quiz/Aquascope | Funcionalidades ya hechas. | UI inglesa, dependencias pesadas, toolchain nightly y menor control del feedback. | Descartadas para esta capa; ver `BROWN_ANALYSIS.md`. |

## 5. Contrato del contenido interactivo

- No se añaden encabezados `<h1>`…`<h6>`; se usan elementos con `role="heading"` para no
  alterar los IDs de ancla del libro clásico.
- Cada capítulo de la capa declara `data-chapter-id` y `aria-labelledby`.
- Los avisos del capítulo 1 no declaran `data-chapter-id`: son fragmentos `.trpl-notice`
  estáticos, visibles en ambas ediciones, y se retiran de la impresión.
- Cada quiz declara `data-quiz-id`, `data-explanation` y un `<legend>`. Las preguntas de
  una sola respuesta tienen exactamente una opción `data-correct="true"`; las de selección
  múltiple declaran dos o más y al menos un distractor.
- Cada opción tiene `data-feedback`; el feedback no se limita a «correcto/incorrecto».
- Las preguntas de Brown declaran `data-source` con revisión, archivo e identificador; el
  validador compara ese origen con el inventario y rechaza duplicados.
- Cada visualización tiene al menos dos pasos, botones accesibles y una descripción textual
  en `.trpl-viz-fallback`.
- El preprocesador falla si un archivo del manifiesto no existe, para detectar drift tras
  una actualización upstream.
- Los bloques `language-rust` de la capa llevan `noplayground`; no se ofrece ejecución
  externa ni un botón que pueda resolver el cuestionario. El validador comprueba tanto el
  origen como el `pre.playground` generado.

## 6. Estado y privacidad

- Clave de modo: `trpl-es-interactive-v1`.
- Clave de progreso: `trpl-es-progress-v1`.
- Datos guardados: capítulos completados, quizzes correctos, intentos, última ruta y fecha.
- Solo se actualiza la última ruta (incluidas sus anclas) con el modo interactivo activo;
  la lectura clásica no crea progreso ni sobrescribe el punto de reanudación.
- No se envía nada a un servidor. No hay cuentas ni telemetría.
- El lector puede exportar el JSON o restablecerlo.
- Completar una sección no se presenta como evidencia de dominio.

## 7. Rendimiento

- CSS adicional de la capa: ~15 KB; JS adicional: ~23 KB, sin dependencias.
- El selector de edición añade ~1,4 KB de CSS y ~1,1 KB de JS, compartidos por ambas
  ediciones.
- Los capítulos 3, 4 y 10 reciben suplementos en nueve páginas; el recurso de compilación
  añade una décima. La portada es HTML estático y solo carga el CSS de la capa y
  `edition.js` (selector), no `interactive.js`.
- Los componentes no cargan fuentes, frameworks ni servicios remotos.
- Los recursos interactivos se cargan únicamente en páginas con controles interactivos y
  en la portada (solo CSS).
- `print.html` no contiene los suplementos ni carga sus recursos.
- `theme/a11y.js` añade foco a los bloques de código desplazables y operabilidad por teclado
  al control de la barra lateral; no introduce dependencias.

Usa `./scripts/build.sh`, `./scripts/verify.sh` o `./scripts/build-classic.sh` para obtener
la salida final. `mdbook build` por sí solo produce una salida intermedia sin finalizar;
no debe publicarse directamente. Después de `mdbook serve`, cada reconstrucción también
requiere finalización; para probar la salida final se recomienda el servidor estático
indicado en `AGENTS.md`.

## 8. Alternativas futuras

- **Precálculo de Aquascope:** generar HTML/SVG estático durante la construcción con una
  toolchain fijada y publicar solo el resultado. Requiere validar la licencia, la
  reproducibilidad y el tamaño. No se adopta en esta entrega.
- **mdbook-quiz localizado:** se podría forkear el frontend y sustituir sus cadenas, pero
  el coste de mantenimiento y el feedback por distractor siguen siendo superiores a la
  solución actual.
- **Notas personales:** se evaluarán después de esta entrega; requieren un diseño de privacidad
  y accesibilidad específico. No se implementan todavía.
- **Exportación/importación completa:** la exportación ya existe; la importación se
  pospone para no introducir validaciones de archivos y riesgos de datos innecesarios.
