# Inventario del banco de cuestionarios de Brown University

**Estado: inventario realizado; integración no realizada.** Este documento no
presenta el banco como incorporado. Describe el alcance verificado y la brecha
técnica que debe resolverse antes de copiar o traducir preguntas.

## Fuente y licencia

- Repositorio: <https://github.com/cognitive-engineering-lab/rust-book>
- Revisión: `88250e0392cef0622f318e35469108d68694c1f7` (2026-05-04)
- Directorio de cuestionarios: `quizzes/`
- Licencia del repositorio fuente: dual MIT/Apache-2.0, con aviso de copyright del
  Rust Project Developers. La misma licencia dual se aplica a nuestra edición.
- `mdbook-quiz`, evaluado como alternativa, también usa MIT/Apache-2.0.
- Cualquier incorporación debe conservar la atribución al Cognitive Engineering Lab
  y registrar el archivo, el commit y las modificaciones de cada pregunta.

## Totales

| Métrica | Valor |
|---|---:|
| Archivos TOML | 93 |
| Preguntas | 222 |
| Palabras en enunciados, respuestas y contexto | 22527 |
| Marcadores `{#quiz}` en el libro original | 93 |
| Archivos con correspondencia directa a un capítulo nuestro | 80 |
| Archivos sin capítulo equivalente directo | 13 |

El banco incluye un archivo de demostración (`example-quiz.toml`, 1 pregunta).
Las cifras totales lo incluyen y se identifican por archivo en el JSON.

### Tipos de pregunta

| Tipo | Preguntas | Soporte actual |
|---|---:|---|
| Multiple Choice, una respuesta | 102 | Sí |
| Multiple Choice, varias respuestas | 39 | No |
| Tracing | 64 | No |
| Short Answer | 17 | No |

### Dependencias especiales

- 7 preguntas contienen bloques o sintaxis de Aquascope.
- 1 pregunta usa la sintaxis `@Perm` de Brown.
- Varias explicaciones enlazan a capítulos o anclas propias de la edición de Brown.
- 13 archivos no tienen un capítulo equivalente directo en nuestra edición:
  `ch04-03-fixing-ownership-errors-sec1-idioms.toml`, `ch04-03-fixing-ownership-errors-sec2-safety.toml`, `ch04-04-slices.toml`, `ch04-05-ownership-recap.toml`, `ch06-04-inventory.toml`, `ch08-04-inventory.toml`, `ch10-04-inventory.toml`, `ch17-04-inventory.toml`, `ch17-05-design-challenge-dispatch.toml`, `ch17-05-design-challenge-intermediates.toml`, `ch17-05-design-challenge-references.toml`, `ch17-05-design-challenge-trait-trees.toml`, `example-quiz.toml`.

## Cobertura por capítulo de Brown

| Capítulo | Archivos | Preguntas |
|---|---:|---:|
| async-01-futures-and-syntax | 1 | 2 |
| async-02-concurrency-with-async | 1 | 3 |
| async-03-more-futures | 1 | 3 |
| async-04-streams | 1 | 2 |
| async-05-traits-for-async | 1 | 2 |
| ch01 | 3 | 4 |
| ch03 | 9 | 20 |
| ch04 | 9 | 31 |
| ch05 | 4 | 10 |
| ch06 | 4 | 14 |
| ch07 | 6 | 11 |
| ch08 | 6 | 17 |
| ch09 | 4 | 6 |
| ch10 | 6 | 18 |
| ch11 | 3 | 5 |
| ch13 | 3 | 9 |
| ch14 | 4 | 7 |
| ch15 | 6 | 11 |
| ch16 | 4 | 7 |
| ch17 | 8 | 19 |
| ch18 | 3 | 7 |
| ch19 | 5 | 13 |
| example-quiz | 1 | 1 |

## Comparación de estrategias

| Criterio | A. Adaptar a nuestro motor | B. Integrar mdbook-quiz |
|---|---|---|
| Tipos | Requiere implementar multi-selección, Short Answer y Tracing. | Ya soporta los tres. |
| Identidad y privacidad | Conserva la capa, el progreso y el estilo actuales. | Añade interfaz, build JS y un segundo modelo de progreso. |
| Traducción | Se integra en HTML/TOML propio. | Hay que localizar la UI además del contenido. |
| Accesibilidad | Se mantiene el contrato y las pruebas actuales. | Requiere auditar un frontend nuevo. |
| Mantenimiento | Un solo motor propio; más código de tipos. | Dependencia externa y cadena de build adicional. |
| GitHub Pages | Sin cambios de despliegue. | Requiere verificar assets y build. |

**Recomendación:** opción A, extender el motor existente, si se autoriza una fase
de integración. No se ha añadido `mdbook-quiz` ni se ha duplicado el motor.

## Bloqueos para una integración completa

1. **Tipos:** el motor actual solo valida una opción correcta por pregunta.
2. **Volumen:** hay 22 527 palabras de contenido que requieren traducción editorial y
   revisión técnica, no una traducción automática sin revisión.
3. **Ubicación:** 93 marcadores y 13 archivos sin correspondencia directa; varias
   preguntas dependen de capítulos de Brown que no existen en nuestra secuencia.
4. **Validación:** los programas de Tracing y los fragmentos de código deben comprobarse
   con nuestra toolchain; no todos son ejecutables directamente por usar Aquascope.
5. **Licencia:** la licencia permite adaptar, pero exige conservar avisos y atribución;
   no hay una licencia adicional que autorice a presentar el material como oficial de
   Brown.

## Artefactos verificables

- [`data/brown-quiz-inventory.json`](data/brown-quiz-inventory.json): inventario completo,
  con SHA-256, tipos, banderas de dependencias, marcadores y pregunta por pregunta.
- [`scripts/inventory_brown_quizzes.py`](scripts/inventory_brown_quizzes.py): regenera el
  JSON a partir de un clon del repositorio fuente.

## Decisión de esta intervención

No se copiaron ni tradujeron preguntas en esta pasada. Una integración parcial silenciosa
haría imposible afirmar que se cubrió el banco y dejaría dos niveles de calidad. La
candidata 1.0 permanece intacta. La siguiente fase debe acordar un alcance verificable:
empezar por el capítulo 4, implementar los tres tipos o priorizar un subconjunto, y
registrar cada exclusión.
