# Inventario del banco de cuestionarios de Brown University

**Estado: integración parcial verificable.** Esta consolidación incorpora **30 de las
222 preguntas** del banco. El capítulo 3 queda cubierto por completo (20/20); los
capítulos 4 y 10 tienen una selección editorial. Las 192 restantes están clasificadas
una a una en `data/brown-quiz-inventory.json` como pendientes, excluidas o duplicadas.
Este documento no presenta la cobertura parcial como cobertura total.

## Fuente y licencia

- Repositorio: <https://github.com/cognitive-engineering-lab/rust-book>
- Revisión fijada: `88250e0392cef0622f318e35469108d68694c1f7` (2026-05-04)
- Directorio de cuestionarios: `quizzes/`
- Licencia del repositorio fuente: dual MIT/Apache-2.0, con aviso de copyright del
  Rust Project Developers. Nuestra edición usa la misma licencia dual.
- `mdbook-quiz` y Aquascope se evaluaron como alternativas y no se integraron. No se
  copia su interfaz ni se presenta el material como oficial de Brown University.

## Totales del banco

| Métrica | Valor |
|---|---:|
| Archivos TOML | 93 |
| Preguntas | 222 |
| Multiple Choice de una respuesta | 102 |
| Multiple Choice de varias respuestas | 39 |
| Tracing | 64 |
| Short Answer | 17 |
| Preguntas con Aquascope | 7 |
| Preguntas con sintaxis `@Perm` | 1 |

El banco incluye un archivo de demostración (`example-quiz.toml`, 1 pregunta). Las
cifras lo incluyen y el JSON lo identifica por archivo.

## Cobertura por estado

| Estado | Preguntas | Significado |
|---|---:|---|
| Integradas | 30 | Traducidas, adaptadas y con trazabilidad de origen. |
| Pendientes | 142 | Pertenecen a capítulos sin capa interactiva o a secciones que se adaptarán en otro lote. |
| Excluidas | 49 | Aquascope, secciones propias de Brown sin equivalente o archivo de demostración. |
| Duplicadas | 1 | Una actividad propia cubre el mismo concepto con mayor precisión. |

### Capítulos con cobertura completa

| Capítulo | Integradas / total |
|---|---:|
| 3. Variables, tipos, funciones y flujo de control | 20 / 20 |

### Capítulos con selección editorial

| Capítulo | Integradas / total | Criterio |
|---|---:|---|
| 4. Propiedad, préstamos y slices | 6 / 31 | Se incorporaron las preguntas que encajan con las secciones 4.1, 4.2 y 4.3 y que no dependen de Aquascope. |
| 10. Tiempos de vida | 4 / 18 | Se incorporaron las preguntas de la sección 10.3 sobre propósito, firmas, elisión y `'static`. |

## Preguntas integradas

| ID local | Archivo de origen | ID de origen | Tipo | Página |
|---|---|---|---|---|
| `brown-ch03-01-mut` | `ch03-01-variables-and-mutability-sec1-variables.toml` | `dcf53c67…` | ShortAnswer | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-01-immutable` | `ch03-01-variables-and-mutability-sec1-variables.toml` | `8bd8d8bc…` | MultipleChoice | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-01-mut-tracing` | `ch03-01-variables-and-mutability-sec1-variables.toml` | `77f9f143…` | Tracing | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-01-const-global` | `ch03-01-variables-and-mutability-sec2-constants.toml` | `a48e524e…` | MultipleChoice | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-01-const-tracing` | `ch03-01-variables-and-mutability-sec2-constants.toml` | `d209784f…` | Tracing | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-01-shadow-tracing` | `ch03-01-variables-and-mutability-sec3-shadowing.toml` | `dca33d34…` | Tracing | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-01-shadow-type` | `ch03-01-variables-and-mutability-sec3-shadowing.toml` | `15b9d091…` | Tracing | `ch03-01-variables-and-mutability.html` |
| `brown-ch03-02-i128-max` | `ch03-02-data-types-sec1-scalar.toml` | `e582f00a…` | MultipleChoice | `ch03-02-data-types.html` |
| `brown-ch03-02-u8-underflow` | `ch03-02-data-types-sec1-scalar.toml` | `3a92246b…` | MultipleChoice | `ch03-02-data-types.html` |
| `brown-ch03-02-fsize` | `ch03-02-data-types-sec1-scalar.toml` | `9bcac1a1…` | Tracing | `ch03-02-data-types.html` |
| `brown-ch03-02-array-mixed` | `ch03-02-data-types-sec2-compound.toml` | `30212501…` | Tracing | `ch03-02-data-types.html` |
| `brown-ch03-02-tuple-array` | `ch03-02-data-types-sec2-compound.toml` | `4e632a23…` | Tracing | `ch03-02-data-types.html` |
| `brown-ch03-03-fn-keyword` | `ch03-03-functions-sec1-parameters.toml` | `8e2d2cd0…` | ShortAnswer | `ch03-03-how-functions-work.html` |
| `brown-ch03-03-param-type` | `ch03-03-functions-sec1-parameters.toml` | `bbcac2a0…` | Tracing | `ch03-03-how-functions-work.html` |
| `brown-ch03-03-block-expression` | `ch03-03-functions-sec2-expressions.toml` | `e816708d…` | MultipleChoice | `ch03-03-how-functions-work.html` |
| `brown-ch03-03-block-arg` | `ch03-03-functions-sec2-expressions.toml` | `42671602…` | Tracing | `ch03-03-how-functions-work.html` |
| `brown-ch03-05-if-expression` | `ch03-05-control-flow-sec1-if.toml` | `5ae11501…` | MultipleChoice | `ch03-05-control-flow.html` |
| `brown-ch03-05-if-nonbool` | `ch03-05-control-flow-sec1-if.toml` | `4e07358c…` | Tracing | `ch03-05-control-flow.html` |
| `brown-ch03-05-loop-label` | `ch03-05-control-flow-sec2-loops.toml` | `c5b27431…` | MultipleChoice | `ch03-05-control-flow.html` |
| `brown-ch03-05-for-sum` | `ch03-05-control-flow-sec2-loops.toml` | `46a52842…` | Tracing | `ch03-05-control-flow.html` |
| `brown-ch04-01-move-tracing` | `ch04-01-ownership-sec2-moves.toml` | `94425a4e…` | Tracing | `ch04-01-what-is-ownership.html` |
| `brown-ch04-01-if-move` | `ch04-01-ownership-sec2-moves.toml` | `c00e3638…` | Tracing | `ch04-01-what-is-ownership.html` |
| `brown-ch04-01-ub-multiselect` | `ch04-01-ownership-sec2-moves.toml` | `f7d67c11…` | MultipleChoice (varias) | `ch04-01-what-is-ownership.html` |
| `brown-ch04-02-round-all` | `ch04-05-ownership-recap.toml` | `1ec0098c…` | MultipleChoice | `ch04-02-references-and-borrowing.html` |
| `brown-ch04-03-str-size` | `ch04-04-slices.toml` | `7fbda6e4…` | MultipleChoice | `ch04-03-slices.html` |
| `brown-ch04-03-as-bytes-mutate` | `ch04-04-slices.toml` | `adcfc154…` | Tracing | `ch04-03-slices.html` |
| `brown-ch10-03-purpose` | `ch10-03-lifetimes-sec1.toml` | `8b7f93c3…` | MultipleChoice | `ch10-03-lifetime-syntax.html` |
| `brown-ch10-03-shortest` | `ch10-03-lifetimes-sec1.toml` | `77cf924a…` | Tracing | `ch10-03-lifetime-syntax.html` |
| `brown-ch10-03-baz-elision` | `ch10-03-lifetimes-sec2.toml` | `e521409a…` | MultipleChoice | `ch10-03-lifetime-syntax.html` |
| `brown-ch10-03-static` | `ch10-03-lifetimes-sec2.toml` | `a91417cd…` | MultipleChoice | `ch10-03-lifetime-syntax.html` |

Los identificadores completos, los SHA-256, los enunciados originales y el estado de
cada una de las 222 preguntas están en `data/brown-quiz-inventory.json`. Cada
adaptación conserva el archivo, la revisión y el ID de origen en su atributo
`data-source`.

## Exclusiones justificadas

| Grupo | Preguntas | Motivo |
|---|---:|---|
| Aquascope o `@Perm` | 7 | Requieren una interfaz que el motor local no reproduce; no se convierten en una versión pedagógicamente inferior. |
| Secciones propias de Brown | 41 | `ch04-03-fixing-ownership-errors`, `ch06-04`, `ch08-04`, `ch10-04`, `ch17-04` y los desafíos `ch17-05` no existen en la secuencia del libro oficial. |
| Archivo de demostración | 1 | `example-quiz.toml` no forma parte del libro. |
| Duplicada | 1 | La actividad propia `ch04-01-stack-heap` cubre el mismo concepto con un modelo más preciso. |

## Pendientes

Las 142 preguntas pendientes se concentran en:

- capítulos sin capa interactiva (la mayoría de los capítulos 1, 2, 5–9, 11, 13–21);
- secciones directamente mapeadas pero aún no adaptadas, como `ch04-02-references-sec3-safety` y el resto de `ch04-05-ownership-recap`;
- una pregunta de `ch04-01-ownership-sec2-moves` sobre comportamiento indefinido que no se duplica con la selección múltiple integrada.

Añadir capas interactivas a todos esos capítulos sería un ciclo de expansión funcional
nuevo, no una corrección de esta consolidación. El JSON permite filtrar por archivo,
tipo, estado y motivo para planificar el siguiente lote.

## Verificación reproducible

```bash
python3 scripts/inventory_brown_quizzes.py --source /tmp/opencode/brown-book
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/check_interactive.py book
./scripts/test_examples.sh
```

La prueba de Rust compila y ejecuta todos los cuestionarios de Tracing integrados y
comprueba la línea del error primario con `rustc --edition=2024`. La validación de la
capa comprueba que cada `data-source` apunta a una pregunta real del inventario y que
no hay duplicados.
