# Informe de la capa interactiva

## 1. Alcance

Piloto original del capítulo 4, ampliado en la consolidación al capítulo 10:

- `ch03-01-variables-and-mutability.md`: prueba breve de una respuesta corta.
- `ch04-00-understanding-ownership.md`: presentación del modo y del recorrido.
- `ch04-01-what-is-ownership.md`: pila/montículo, movimiento, clonación y copia.
- `ch04-02-references-and-borrowing.md`: permisos, conflictos y referencias colgantes.
- `ch04-03-slices.md`: vistas, préstamos y límites UTF-8.
- `ch10-03-lifetime-syntax.md`: tiempo de vida del retorno y préstamo de entrada.

La edición clásica no se modificó. La capa se inserta con el preprocesador local junto a
los conceptos correspondientes y queda oculta hasta que el lector la activa.

## 2. Contenido implementado

- 11 cuestionarios: 8 propios y 3 adaptados de Brown (opción única, respuesta corta y Tracing).
- 3 visualizaciones por pasos:
  - movimiento de un `String` y sus metadatos;
  - lecturas compartidas frente a escritura exclusiva;
  - dos slices sobre el mismo `String`.
- Profundizaciones breves: pila/montículo, permisos, slices y tiempos de vida.
- Comparación de movimiento, clonación y copia.
- Dos ejercicios con pistas y solución explicada.
- Ocho fichas de diagnóstico con mensajes originales de `rustc`.
- Primer lote de Brown con los tres tipos de pregunta.
- Panel de progreso local con exportación y restablecimiento.
- Enlace para continuar en la última sección visitada.

## 3. Validación técnica

La validación se ejecutó en el entorno de desarrollo con Rust 1.99.1, mdBook 0.5.1, Node
24, Playwright 1.65.2 y axe-core 4.10.2.

| Comprobación | Resultado |
|---|---|
| `./scripts/build.sh` con capa interactiva y finalización | Correcto, sin advertencias de HTML |
| `./scripts/build-classic.sh` | Correcto; variante sin capa |
| Enlaces internos | 357 comprobados, 0 rotos |
| Anclas originales | 111 páginas correctas |
| Estructura clásica | 114 unidades correctas |
| `mdbook test` | Todos los ejemplos pasan |
| `check_interactive.py` | 11 quizzes y 3 visualizaciones válidos |
| Playwright: interacción, progreso y reanudación | 14 pruebas correctas |
| Playwright: accesibilidad y estructura | 4 pruebas correctas |
| Playwright: páginas con capa | 6 pruebas correctas |
| Playwright: sin JavaScript | 1 prueba correcta |
| Playwright: portada, búsqueda, aislamiento e impresión | 6 pruebas correctas |
| Python: salida generada y fragmentos Rust | 8 pruebas correctas (18 casos Rust) |
| axe-core sobre las seis páginas con capa | 0 violaciones detectadas |

Total: **31 pruebas de navegador** correctas, más **8 pruebas Python**.

La revisión técnica corrigió las afirmaciones sobre ubicación y copia física de `String`.
Los diagramas se identifican como modelos pedagógicos. Las respuestas correctas ocupan
posiciones variadas; las pruebas seleccionan opciones por su texto, no por su posición.
Los bloques Rust llevan `noplayground`; el validador rechaza un `pre.playground` generado
dentro de la capa. El feedback muestra primero el error de la opción elegida y bloquea los
radios hasta reintentar. Los cuestionarios se etiquetan como comprobación, no como
predicción cuando el texto ya muestra el resultado. En la consolidación los bloques se
intercalan, se añaden ejercicios sobre clonación y retorno por valor, y se contrasta
`Clone` con el movimiento y `Copy`. Los resultados actualizados están en `QA_REPORT.md`.

### Accesibilidad corregida

La línea base detectó cuatro problemas del tema y del preprocesador de notas. Se corrigieron:

- `aria-role` sustituido por `role="note"` en las notas semánticas;
- control de la barra lateral con rol de botón y activación por teclado;
- bloques de código desplazables con foco y etiqueta accesible;
- tamaño táctil mínimo del enlace activo de la barra lateral.

Las seis páginas con capa pasan axe-core con el modo activo. No se declara conformidad
WCAG completa: faltan pruebas con lectores de pantalla reales y revisión manual.

## 4. Evaluación heurística

### Estudiante principiante

- **Fortalezas:** las visualizaciones separan estructura y datos; el feedback explica el
  error, no solo la respuesta; se puede leer el capítulo sin actividades.
- **Riesgos:** la colocación intercalada permite practicar antes de avanzar; queda por
  observar con lectores reales si la cantidad de bloques resulta adecuada.
- **Riesgo de respuestas:** al fallar se revela la opción correcta. Es deliberado para
  favorecer la explicación, pero puede facilitar el ensayo-error. La prueba con estudiantes
  debe decidir si conviene ocultarla en el primer intento.

### Desarrollador de Rust

- **Fortalezas:** se distingue movimiento de copia, `String` de `&str`, pila de montículo,
  préstamo de propiedad y bytes de caracteres; los diagramas son coherentes con los
  ejemplos.
- **Precisión:** el modelo de permisos se presenta como abstracción pedagógica, no como
  implementación literal del compilador.
- **Riesgo:** las visualizaciones estáticas no reproducen todos los casos de *non-lexical
  lifetimes*; se explican con texto y un cuarto paso, pero no sustituyen a Aquascope.

### Mantenedor

- **Fortalezas:** una sola fuente; capa aislada; manifiesto explícito; validaciones
  automáticas; pruebas de navegador; dependencias mínimas.
- **Riesgos:** el manifiesto debe actualizarse si upstream renombra un capítulo; los quizzes
  deben revisarse si cambia el comportamiento del compilador; el HTML adicional se inyecta
  en cada construcción.
- **Coste:** aceptable para cuatro capítulos; debe medirse antes de extenderlo a todo el
  libro.

## 5. Limitaciones

- **No se realizó un estudio con estudiantes.** No hay evidencia empírica propia de mejora
  de aprendizaje.
- No se probó con lectores de pantalla reales; solo con axe-core y revisión estructural.
- No se probó en dispositivos móviles físicos; solo con emulación de viewport.
- No se midió el rendimiento en hardware modesto; solo tamaño y comportamiento local.
- La edición de Brown no se construyó localmente por sus requisitos de toolchain nightly.
- El feedback y los textos interactivos no han pasado una revisión editorial independiente
  completa en esta fase.

## 6. Decisión

La candidata 1.0 consolida el patrón en los capítulos 3, 4 y 10. La revisión heurística no
permite afirmar que se haya validado con estudiantes. Antes de extenderlo de forma
general siguen pendientes:

1. revisión editorial independiente;
2. pruebas con estudiantes principiantes;
3. pruebas con lector de pantalla;
4. revisión de los resultados y ajuste de feedback.
