# Fundamentos pedagógicos

## 1. Principio rector

Las actividades deben ayudar a construir un modelo mental correcto de Rust, no a
coleccionar insignias. Cada incorporación debe responder a una dificultad conceptual
identificable y ofrecer una forma de comprobarla.

## 2. Estrategias utilizadas

- **Comprender y visualizar:** conserva la explicación clásica y sitúa la actividad junto
  al concepto. Una figura muestra qué cambia y cuál es la regla; su texto debe poder leerse
  por separado.
- **Anticipar, comprobar y reflexionar:** pide una predicción si el código es un caso nuevo;
  si la explicación ya muestra el desenlace, plantea una comprobación. La retroalimentación
  comenta el razonamiento elegido antes de dar la solución.
- **Aplicar y consolidar:** si hay un error frecuente que merezca práctica, propón una
  modificación breve con pistas separadas y una solución que el lector abra por decisión
  propia. No todas las secciones necesitan cada paso.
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

## 5. Progresión de la capa interactiva

1. **Pila y montículo:** separar la estructura fija del `String` de sus bytes.
2. **Movimiento:** observar que mover no copia el montículo y que invalida el origen.
3. **Copia:** contrastar `Copy` con `Clone` y con el movimiento.
4. **Préstamos:** pasar de una referencia a varias lecturas y a la exclusividad de escritura.
5. **Validez temporal:** comprender por qué una referencia no puede sobrevivir al valor.
6. **Slices:** entender puntero + longitud, la vista sin propiedad y los límites UTF-8.

## 6. Evaluación

Para la capa interactiva se distingue:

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

## 8. Cobertura pedagógica de la consolidación

Inventario heurístico basado en los objetivos, el orden de las secciones y los ejemplos
del texto. «Clásica» indica que los ejemplos o proyectos ya ofrecen la práctica señalada;
la dificultad de la tabla es una hipótesis editorial, no un resultado con estudiantes.

| Capítulo | Concepto y dificultad que conviene comprobar | Cobertura y decisión |
|---|---|---|
| 1. Primeros pasos | Distinguir código fuente, compilación, enlazado y ejecución; diferenciar `rustc` de Cargo y verificar la instalación. | Clásica: instalación y dos saludos verificables. Recurso complementario de compilación con 9 actividades y 2 visualizaciones, enlazado desde instalación, «¡Hola, mundo!» y Cargo. |
| 2. Adivinanzas | Separar entrada, conversión y decisiones de control. | Clásica: el proyecto incremental aporta práctica y errores reales. |
| 3. Conceptos comunes | Diferenciar sombreado y mutabilidad; expresión y sentencia; límites de tipos y control de flujo. | Cobertura completa de Brown (20/20) en variables, tipos, funciones y flujo de control; actividades intercaladas y diagnóstico E0308. |
| 4. Propiedad | Rastrear qué enlace puede usarse después de mover, prestar o cortar el valor. | Actividades intercaladas, diagramas, comparación movimiento/clonación/copia, ejercicios y preguntas adaptadas de Brown. |
| 5. Estructuras | Distinguir un método de una función asociada y razonar sobre `self`. | Clásica: el programa del rectángulo progresa de parámetros a métodos y deja variantes comparables. |
| 6. Enumeraciones | Identificar qué variantes cubre cada brazo y qué información se descarta. | Clásica: `Option`, `match` y control de flujo conciso cubren exhaustividad; una práctica cruzada con el cap. 19 es opcional. |
| 7. Módulos | Separar la visibilidad de la resolución de nombres. | Clásica: el ejemplo del restaurante permite cambiar rutas y comprobar accesos. |
| 8. Colecciones | Distinguir límites de bytes UTF-8 de índices de elementos. | Clásica con remisión desde el caso UTF-8 del capítulo 4. |
| 9. Errores | No confundir un `Err` recuperable con un `panic!`; propagar con `?`. | Clásica: apertura de archivos y comparaciones antes/después de `?`. |
| 10. Genéricos, traits y tiempos de vida | Leer restricciones como contratos; no confundir el tiempo de vida con prolongar un valor. | Fichas E0277, E0597 y E0106; un caso de aplicación de tiempos de vida priorizado por su continuidad con propiedad. |
| 11. Pruebas | Distinguir un fallo de aserción de un error de compilación; evitar falsos positivos. | Clásica: ejemplos de pruebas unitarias y de integración con resultados. |
| 12. E/S | Separar errores de configuración, ejecución y salida. | Clásica: proyecto con refactorización, pruebas y manejo de errores. |
| 13. Clausuras e iteradores | Rastrear capturas y distinguir adaptadores diferidos de consumidores. | Clásica: cambios sobre el proyecto de E/S y ejemplos de consumo; trazar capturas es ampliación opcional. |
| 14. Cargo | Distinguir perfiles de compilación, paquetes y espacios de trabajo. | Clásica: procedimientos reproducibles; no se exige publicar para practicar. |
| 15. Punteros inteligentes | Separar propiedad, conteo de referencias y comprobación dinámica de préstamos. | Clásica: `Box`, `Rc`, `RefCell` y ciclos se contrastan; trazar el conteo sería una ampliación. |
| 16. Concurrencia | Diferenciar transferir un valor y compartirlo de forma coordinada. | Clásica: paso de mensajes y estado compartido ofrecen dos implementaciones; no se presupone un orden de ejecución. |
| 17. Asincronía | Distinguir crear un *future* de impulsarlo y separar ámbitos de tareas e hilos. | Clásica: los ejemplos progresan de un *future* a *streams*; un trazado futuro requeriría casos comprobados. |
| 18. Orientación a objetos | Distinguir objetos trait, encapsulación y estado representado por tipos. | Clásica: los diseños del flujo de publicación permiten comparar compromisos. |
| 19. Patrones | Distinguir coincidencia refutable, sombreado y desestructuración. | Clásica: el repertorio de casos permite usarla como referencia tras el capítulo 6. |
| 20. Características avanzadas | Entender que `unsafe` exige invariantes y que la comprobación de tipos continúa. | Clásica: prioriza la lectura de contratos; material práctico adicional exigiría revisión específica. |
| 21. Proyecto final | Integrar propiedad, coordinación de tareas y terminación ordenada. | Clásica: el proyecto es la aplicación acumulativa. |

Los apéndices se mantienen como consulta. El glosario ofrece entradas en ambos idiomas y
enlaces contextuales en conceptos de propiedad seleccionados; las fichas de diagnóstico
agrupan ejemplos breves sin duplicar capítulos.
