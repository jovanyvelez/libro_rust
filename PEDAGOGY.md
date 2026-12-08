# Fundamentos pedagógicos

## 1. Principio rector

Las actividades deben ayudar a construir un modelo mental correcto de Rust, no a
coleccionar insignias. Cada incorporación debe responder a una dificultad conceptual
identificable y ofrecer una forma de comprobarla.

## 2. Estrategias utilizadas

- **Predicción antes de explicación, cuando la posición lo permite:** el estudiante intenta
  predecir el resultado antes de leer la respuesta. En este piloto la capa se añade al final
  del capítulo, después de la explicación clásica; por eso los cuestionarios se presentan
  como comprobación y no se atribuyen una predicción genuina.
- **Recuperación activa:** preguntas breves al final del capítulo piloto, después de la
  explicación clásica.
- **Feedback específico por error:** cada distractor explica la concepción equivocada que
  representa, en lugar de limitarse a decir «incorrecto».
- **Transferencia entre representaciones:** código, diagrama de memoria y explicación
  textual del mismo fenómeno.
- **Contraste de casos válidos e inválidos:** préstamos compatibles frente a conflictos;
  movimiento frente a copia; slices y límites UTF-8.
- **Autorregulación:** el lector puede reintentar, consultar el apartado original,
  restablecer su progreso y decidir si quiere usar el modo interactivo.

## 3. Qué se evita

- Preguntas cuya respuesta se pueda adivinar por la gramática o por eliminación evidente.
- Pistas visuales que revelen la respuesta cuando se pide una predicción; si la actividad
  es de comprobación, la explicación puede precederla.
- Gamificación con puntos, rachas, presión temporal o comparaciones públicas.
- Muros de "correcto/incorrecto" sin explicación.
- Sobrecarga de cajas y avisos que interrumpan la lectura.
- Presentar una visualización como una copia literal de las estructuras internas del
  compilador.

## 4. Modelo de permisos

La profundización de préstamos usa un modelo pedagógico de permisos de lectura, escritura y
propiedad. Es una abstracción didáctica, no una descripción literal de `rustc`. Se avisa de
ello en la propia actividad. La regla que se enseña es:

> Muchas lecturas simultáneas o una escritura exclusiva, pero no ambas incompatibles sobre
> la misma región mientras el préstamo esté activo.

El modelo ayuda a razonar, pero el estudiante debe seguir consultando el texto oficial y los
mensajes del compilador.

## 5. Progresión del piloto

1. **Pila y montículo:** separar la estructura fija del `String` de sus bytes.
2. **Movimiento:** observar que mover no copia el montículo y que invalida el origen.
3. **Copia:** contrastar `Copy` con `Clone` y con el movimiento.
4. **Préstamos:** pasar de una referencia a varias lecturas y a la exclusividad de escritura.
5. **Validez temporal:** comprender por qué una referencia no puede sobrevivir al valor.
6. **Slices:** entender puntero + longitud, la vista sin propiedad y los límites UTF-8.

## 6. Evaluación

Para el piloto se distingue:

- **Revisión heurística:** claridad, secuencia, carga cognitiva y correspondencia con el
  texto oficial.
- **Pruebas técnicas:** construcción, enlaces, anclas, quizzes, visualizaciones,
  persistencia, teclado, móvil y accesibilidad automatizada.
- **Validación con estudiantes:** no realizada. No se presentan resultados inventados.

El informe `PILOT_REPORT.md` registra las dos primeras y declara explícitamente la ausencia
de la tercera.

## 7. Criterios para ampliar

Una actividad se incorpora a otro capítulo solo si:

1. cubre un error conceptual frecuente o una distinción que el texto oficial no enfatiza;
2. tiene feedback específico y verificable;
3. no requiere una dependencia pesada ni un servicio externo;
4. funciona con teclado, lector de pantalla y sin JavaScript para el contenido clásico;
5. puede mantenerse cuando cambie el capítulo oficial;
6. aporta más que una simple pregunta de memorización.
