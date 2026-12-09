# Estado de la edición interactiva

**Actualizado:** 2026-12-08

## Cobertura de la candidata 1.0

| Unidad | Capa | Cuestionarios | Visualizaciones | Estado |
|---|---|---:|---:|---|
| `como-funciona-la-compilacion.md` | Compilación, enlazado, ejecución y diagnóstico | 9 | 2 | Implementado |
| `ch03-01-variables-and-mutability.md` | Mutabilidad, constantes y sombreado | 7 | 0 | Implementado |
| `ch03-02-data-types.md` | Límites, desbordamiento, arrays y tuplas | 5 | 0 | Implementado |
| `ch03-03-how-functions-work.md` | Parámetros, bloques y expresiones | 4 | 0 | Implementado |
| `ch03-05-control-flow.md` | Condiciones, etiquetas y bucles | 4 | 0 | Implementado |
| `ch04-00-understanding-ownership.md` | Introducción al modo y al recorrido | 0 | 0 | Implementado |
| `ch04-01-what-is-ownership.md` | Pila/montículo, movimiento y copia | 6 | 1 | Implementado |
| `ch04-02-references-and-borrowing.md` | Permisos, conflictos y referencias colgantes | 3 | 1 | Implementado |
| `ch04-03-slices.md` | Vistas, préstamos y límites UTF-8 | 4 | 1 | Implementado |
| `ch10-03-lifetime-syntax.md` | Tiempos de vida, firmas y elisión | 5 | 0 | Implementado |

## Funcionalidades implementadas

- [x] Modo interactivo opcional, persistente y desactivable.
- [x] Capa intercalada en el capítulo 1, el capítulo 3 completo, el capítulo 4 y los tiempos de vida; acceso directo desde la portada y desde los avisos del capítulo 1.
- [x] Edición clásica intacta y funcional sin JavaScript.
- [x] 47 cuestionarios (30 adaptados de Brown y 17 propios) y dos ejercicios con pistas.
- [x] Los tres tipos de Brown soportados en la interfaz: opción múltiple (una o varias
      respuestas), respuesta corta y Tracing con salida estándar o línea de error.
- [x] 5 visualizaciones estáticas con pasos y descripción textual.
- [x] Progreso local de capítulos y actividades.
- [x] Exportación y restablecimiento del progreso.
- [x] Enlace para continuar en la última sección visitada.
- [x] Portada estática con las dos ediciones y selector permanente entre ellas.
- [x] Selector de edición que conserva capítulo y ancla cuando existe equivalencia.
- [x] Metadatos por página, canónico, Open Graph, sitemap y selector de edición.
- [x] Pruebas Playwright de interacción, persistencia, teclado, móvil, modo clásico y
      ausencia de peticiones externas de la capa.
- [x] Validación automatizada de preguntas, respuestas, retroalimentación y enlaces.
- [x] Recursos interactivos limitados a las páginas con capa; variante estrictamente
      clásica e impresión sin suplementos ni referencias a esos recursos.
- [x] Validación del HTML generado y de fragmentos de cuestionarios, ejercicios y
      diagnósticos con rustc.
- [x] Auditoría de caracteres tipográficos y espacios invisibles en el código de los
      cuestionarios.
- [x] Bloques Rust sin playground ni ejecución externa; las respuestas se comprueban
      después de responder y los radios o casillas se bloquean hasta reintentar.
- [x] Visitas clásicas sin modificación del progreso; anclas recordadas en modo activo.
- [x] Modelo de memoria presentado como abstracción, y respuestas distribuidas entre las
      cuatro posiciones.
- [x] Introducción complementaria a la compilación con comparación entre Python,
      JavaScript y Rust, y anatomía de diagnósticos con método de lectura en ocho pasos.
- [x] Guía de errores agrupada por prerrequisitos, con las anclas públicas anteriores
      conservadas.
- [x] Avisos del recurso de compilación en instalación, «¡Hola, mundo!» y Cargo;
      visibles solo en la edición interactiva y ausentes de la impresión.

## Cobertura de Brown

- Preguntas del banco original: **222** en **93** archivos TOML.
- Preguntas integradas: **30**.
  - Capítulo 3: **20 de 20**.
  - Capítulo 4: **6 de 31**.
  - Capítulo 10: **4 de 18**.
- Pendientes: **142** (capítulos sin capa interactiva o lotes posteriores).
- Excluidas: **49** (Aquascope, secciones propias de Brown y demostración).
- Duplicadas: **1** (cubierta por una actividad propia).
- Cada integración conserva archivo, revisión e ID de origen en `data-source`.
- Inventario verificable: `BROWN_QUIZ_INVENTORY.md` y `data/brown-quiz-inventory.json`.

## Pendiente

- [ ] Revisión editorial independiente de los textos interactivos por una persona distinta
      de quien los redactó.
- [ ] Validación con estudiantes reales.
- [ ] Pruebas con lector de pantalla real (NVDA, JAWS o VoiceOver).
- [ ] Resto del banco de Brown: 142 preguntas pendientes, 49 exclusiones documentadas y
      1 duplicada por una actividad propia.
- [ ] Ampliaciones opcionales según la cobertura de `PEDAGOGY.md`; no se añaden sin
      evidencia de uso real.
- [ ] Integración o descarte definitivo de Aquascope.
- [ ] Evaluación de notas personales.

## Decisiones vigentes

- No se usa `mdbook-quiz`; ver `BROWN_ANALYSIS.md`.
- No se usa Aquascope; las visualizaciones son estáticas y propias. Las preguntas que
  dependen de su interfaz se excluyen en lugar de degradarse.
- No hay telemetría, cuentas ni servicios externos. Los bloques de la capa llevan
  `noplayground` y no se ejecutan desde el navegador.
- El modo clásico es el estado predeterminado de la capa.
- Las URLs existentes no cambian. La portada nueva es la primera página de la edición
  interactiva; la edición clásica conserva la suya.
- Los bloques se intercalan con anclas clásicas. Las preguntas son de comprobación o de
  anticipación ante un caso nuevo.

## Métricas

- Cuestionarios: **47**.
- Visualizaciones: **5**.
- Páginas con capa: **10**: nueve de los capítulos 3, 4 y 10, más el recurso
  complementario de compilación.
- Fichas de diagnóstico: **8**, en el artículo «Acerca de esta edición».
- Avisos del capítulo 1: **3**, en instalación, «¡Hola, mundo!» y Cargo; solo en la
  edición interactiva y ausentes de la impresión.
- Pruebas Playwright y Python: ver `QA_REPORT.md` para la cifra vigente.
- La portada es HTML estático: solo carga la hoja de estilos de la capa y el pequeño
  script del selector de edición; no carga el JavaScript de los cuestionarios.
- Peticiones externas atribuibles a la capa: **0**.
- Peticiones externas de la edición base que se conservan: el playground de Rust de los
  ejemplos clásicos, ya existente antes de esta evolución.
