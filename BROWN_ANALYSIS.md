# Análisis de la edición experimental de Brown University

## 1. Objeto y método

Se estudió el repositorio [cognitive-engineering-lab/rust-book](https://github.com/cognitive-engineering-lab/rust-book)
en la revisión `88250e0392cef0622f318e35469108d68694c1f7` (4 de mayo de 2026), junto con
[mdbook-quiz](https://github.com/cognitive-engineering-lab/mdbook-quiz) y
[Aquascope](https://github.com/cognitive-engineering-lab/aquascope).

La revisión se clonó sin modificar. No se construyó el sitio completo porque requiere
instalar una toolchain nightly con `rustc-dev`, `miri` y varios binarios de investigación.
Sí se inspeccionaron el árbol, la configuración de mdBook, los preprocesadores, los
cuestionarios, las extensiones JavaScript y las licencias. La limitación se registra en
`COMPATIBILITY.md`.

La base de Aquascope se describe en Crichton, Gray y Krishnamurthi, «A Grounded Conceptual
Model for Ownership Types in Rust», *Proc. ACM Program. Lang.* 7 (OOPSLA2), 2023,
DOI `10.1145/3622841`. Es evidencia del proyecto de Brown, no de nuestra adaptación.

## 2. Arquitectura observada

- Es un fork de `rust-lang/book` con el texto del libro modificado en varios capítulos.
- Usa mdBook **0.5.2** y Rust **1.90**.
- Preprocesador `mdbook-quiz` **0.5.0** para incrustar cuestionarios desde archivos TOML.
- Preprocesador `mdbook-aquascope` **0.4.0** para incrustar visualizaciones.
- Aquascope necesita una toolchain nightly específica (`nightly-2026-05-01`), `rust-src`,
  `rustc-dev`, `llvm-tools-preview` y `miri`; los binarios se instalan en CI con `patchelf`.
- Extensiones JavaScript en React/TypeScript: cuestionarios, resaltado y feedback,
  formulario de consentimiento y telemetría.
- `book.toml` activa feedback, pero deja comentados telemetría y consentimiento. El código
  de feedback contiene llamadas opcionales a `window.telemetry`; no se debe asumir que el
  sitio publicado no tenga telemetría solo porque una línea esté comentada.
- Los cuestionarios se guardan en `quizzes/*.toml`: **93 archivos y 225 preguntas**
  (144 de elección múltiple, 64 de trazado y 17 de respuesta corta).
- **72 capítulos** contienen directivas `{{#quiz ...}}`; **11 capítulos** contienen bloques
  `aquascope`.

## 3. Matriz de evaluación

| Funcionalidad | Descripción y objetivo pedagógico | Evidencia / fundamento | Beneficio | Compatibilidad | Dependencias y complejidad | Mantenimiento | Rendimiento | Accesibilidad | Localización | GitHub Pages | Licencia | Riesgos | Decisión |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cuestionarios incrustados | Preguntas formativas dentro del texto para recuperación activa y detección de errores conceptuales. | Uso extensivo en la edición de Brown; tipos MultipleChoice, ShortAnswer y Tracing. | Alto: convierte la lectura pasiva en práctica. | Media: el preprocesador es independiente, pero su UI es inglesa y su formato de feedback es limitado. | Binario `mdbook-quiz`, React y assets generados. | Medio: hay que fijar versión y adaptar el preprocesador. | Bajo por pregunta; el bundle React es mayor que una solución propia. | No verificada por nosotros. | La UI requeriría parchear el JavaScript; los TOML sí son traducibles. | Sí, genera estático. | MIT/Apache-2.0. | Dependencia de un proyecto de investigación y de una UI no localizada. | **Implementar alternativa propia**, conservando la idea de preguntas y contexto. |
| Feedback por pregunta | Explicar por qué la respuesta es correcta o incorrecta. | `context` en el esquema de mdbook-quiz. | Alto: evita el ensayo-error ciego. | Media: el esquema solo ofrece un contexto general; no feedback por distractor. | Parte del preprocesador. | Bajo. | Bajo. | Debe diseñarse con cuidado. | Traducible. | Sí. | MIT/Apache-2.0. | Un contexto genérico puede no corregir el modelo mental equivocado. | **Adaptar con feedback por opción** en nuestra implementación. |
| Preguntas de trazado | El estudiante predice estados de memoria o ejecución paso a paso. | 64 preguntas de trazado en Brown. | Alto para propiedad y préstamos. | Baja: el editor de trazado es complejo y específico. | UI React, validación de secuencias, assets. | Alto. | Medio. | Requiere teclado y alternativa textual. | Alta. | Sí. | MIT/Apache-2.0. | Difícil de mantener y de hacer accesible sin un rediseño. | **Posponer**; el piloto usa comprobación de resultados y visualizaciones guiadas. |
| `cache-answers` | Guardar respuestas en `localStorage`. | Configuración de mdbook-quiz. | Medio: permite retomar. | Alta como idea. | Ninguna adicional. | Bajo. | Bajo. | Debe ofrecer borrado. | Mensajes localizables. | Sí. | MIT/Apache-2.0. | Privacidad si se comparte el dispositivo. | **Incorporar una versión propia** junto al progreso global, con restablecimiento y exportación. |
| Pantalla completa del quiz | Aislar la actividad del resto de la página. | `fullscreen = true` en Brown. | Bajo/medio. | Alta. | CSS/JS. | Bajo. | Bajo. | Puede desorientar y romper el contexto de lectura. | Fácil. | Sí. | MIT/Apache-2.0. | Interrumpe la lectura y oculta el texto de referencia. | **Descartar** para este libro. |
| Validación y diccionario | Validar preguntas y revisar ortografía. | `validate = true`, `more-words`. | Medio para mantenimiento. | Alta como idea. | Preprocesador y diccionario. | Medio. | Bajo. | No aplica. | Sí. | Sí. | MIT/Apache-2.0. | El diccionario inglés no sirve para español. | **Adaptar**: validación propia y revisión editorial. |
| Visualizaciones Aquascope | Diagramas interactivos de memoria, permisos, préstamos y ejecución. | Investigación publicada y uso en capítulos de propiedad de Brown. | Muy alto para conceptos difíciles. | Baja: toolchain nightly, `rustc-dev`, `miri` y versiones fijas; no es estable para nuestro Rust 1.99. | Varios binarios, frontend JS/WASM, toolchain especial. | Alto. | Alto si se carga en cada página. | Requiere alternativa textual y teclado. | La UI y las leyendas están en inglés. | Posible si se precalcula, pero frágil. | MIT. | Investigación, no software estable; reproducibilidad y seguridad de la cadena de herramientas. | **Posponer / implementar alternativa estática** para el piloto. |
| Modelo de permisos | Reformulación de propiedad y préstamos en términos de permisos de lectura/escritura/propiedad. | Base conceptual de Brown; evidencia en su capítulo 4. | Alto: ayuda a razonar sobre préstamos. | Alta como explicación adicional; no requiere runtime. | Ninguna. | Bajo. | Bajo. | Debe identificarse como modelo pedagógico, no como implementación literal. | Alta. | Sí. | Contenido propio, inspirado y atribuido. | Puede confundirse con el modelo real del compilador si no se matiza. | **Adaptar** como «Profundización» opcional. |
| Capítulo de propiedad reescrito | Sustitución completa de la explicación oficial por seguridad, permisos y ejecución. | Cambios sustanciales en Brown. | Alto, pero cambia la secuencia oficial. | Baja respecto de nuestra política de fidelidad y sincronización. | Mucho contenido nuevo y dependiente de visualizaciones. | Alto. | Bajo. | Depende del diseño. | Alto. | Sí. | Contenido de Brown con licencia MIT/Apache. | Rompe la comparación con upstream y la promesa de edición fiel. | **No sustituir**; usar solo capas adicionales claramente marcadas. |
| Feedback/resaltado | Permite subrayar y enviar comentarios. | Extensión de Brown. | Bajo para nuestro piloto. | Media. | React, almacenamiento local y posible telemetría. | Alto. | Medio. | Debe ser accesible. | Alta. | Sí. | MIT/Apache-2.0. | Privacidad y complejidad. | **Descartar** en esta fase. |
| Telemetría / consentimiento | Recogida de datos de uso. | Presente en el repositorio de Brown, desactivada en su configuración actual. | Ninguno para nuestros objetivos. | Contradice nuestras reglas. | Servicio externo. | Alto. | Bajo. | Riesgo de privacidad. | No aplica. | Sí. | MIT/Apache-2.0 (código). | Incumple privacidad y naturaleza abierta. | **Descartar**. |
| React / pnpm / cadena JS | Bundles de componentes interactivos. | Stack de Brown. | Medio. | Media. | Node, pnpm, build JS. | Alto. | Bundle mayor. | Depende. | Depende. | Sí. | MIT/Apache-2.0. | Complejidad innecesaria para un piloto pequeño. | **No adoptar**; usar JavaScript sin dependencias. |
| Progreso global | Conservar capítulos, actividades y último punto leído. | Brown solo cachea respuestas de quiz; no ofrece un panel global claro. | Alto. | Alta. | `localStorage`. | Bajo. | Bajo. | Debe ser accesible y borrable. | Alta. | Sí. | Propio. | El progreso local no equivale a dominio. | **Implementar** en el piloto. |

## 4. Licencias y atribución

- El libro de Brown es un fork del libro oficial y conserva las licencias
  MIT/Apache-2.0 del proyecto Rust.
- `mdbook-quiz` usa licencia MIT/Apache-2.0.
- Aquascope usa licencia MIT.
- Las extensiones JavaScript de Brown forman parte del mismo repositorio y se acogen a
  las licencias del proyecto, salvo que un archivo indique otra cosa.
- Nuestra implementación no copia código de Brown. Adapta ideas pedagógicas y escribe
  contenido propio en español; las referencias a Brown se documentan en `CREDITS.md`.
- No se presenta este proyecto como una publicación oficial de Rust ni de Brown
  University.

## 5. Conclusiones

1. **Cuestionarios:** la idea es valiosa, pero `mdbook-quiz` no satisface nuestros
   requisitos de localización, feedback por distractor, accesibilidad y bajo coste. Se
   implementa una alternativa estática propia.
2. **Visualizaciones:** Aquascope es la aportación más difícil de sustituir. Para el
   piloto se implementan visualizaciones estáticas y accesibles de pila/montículo,
   préstamos y slices, con una descripción textual. La integración de Aquascope queda
   documentada como línea futura condicionada a una cadena reproducible.
3. **Modelo de permisos:** se adapta como profundización opcional, no como reemplazo del
   texto oficial.
4. **Telemetría y feedback remoto:** se descartan por privacidad, mantenimiento y falta de
   necesidad pedagógica.
5. **Progreso:** se implementa de forma local, transparente y restablecible.

La evaluación es una revisión técnica y heurística, no un estudio con estudiantes. No se
atribuyen a nuestra adaptación resultados de aprendizaje de Brown.


## 8. Inventario del banco de cuestionarios

La revisión `88250e0` de la edición experimental contiene **93 archivos TOML y 222
preguntas**: 141 de opción múltiple (39 con varias respuestas), 64 de *tracing* y 17 de
respuesta corta. Ocupan 22 527 palabras de enunciados, respuestas y contexto. El
inventario verificable, con hashes y marcadores, está en
[`BROWN_QUIZ_INVENTORY.md`](BROWN_QUIZ_INVENTORY.md) y
[`data/brown-quiz-inventory.json`](data/brown-quiz-inventory.json).

La licencia dual MIT/Apache-2.0 permite la adaptación. La integración completa
requiere traducir y validar el resto del banco. La consolidación actual incorpora **30
preguntas** y los tres tipos de pregunta: el capítulo 3 está completo (20/20) y los
capítulos 4 y 10 tienen una selección editorial. **La cobertura total no está terminada**:
quedan 142 preguntas pendientes y 49 exclusiones documentadas. El estado de cada pregunta
está en [`BROWN_QUIZ_INVENTORY.md`](BROWN_QUIZ_INVENTORY.md).
