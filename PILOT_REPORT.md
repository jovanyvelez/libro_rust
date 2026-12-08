# Informe del piloto interactivo

## 1. Alcance

Piloto sobre el capítulo 4 del libro:

- `ch04-00-understanding-ownership.md`: presentación del modo y del piloto.
- `ch04-01-what-is-ownership.md`: pila/montículo, movimiento y copia.
- `ch04-02-references-and-borrowing.md`: permisos, conflictos y referencias colgantes.
- `ch04-03-slices.md`: vistas, préstamos y límites UTF-8.

La edición clásica no se modificó. La capa se inyecta con el preprocesador local y queda
oculta hasta que el lector la activa.

## 2. Contenido implementado

- 7 cuestionarios de elección múltiple con feedback específico por opción.
- 3 visualizaciones por pasos:
  - movimiento de un `String` y sus tres palabras en la pila;
  - lecturas compartidas frente a escritura exclusiva;
  - dos slices sobre el mismo `String`.
- Profundizaciones breves: pila/montículo, permisos y slices.
- Avisos de errores conceptuales frecuentes.
- Panel de progreso local con exportación y restablecimiento.
- Enlace para continuar en la última sección visitada.

## 3. Validación técnica

La validación se ejecutó en el entorno de desarrollo con Rust 1.99.1, mdBook 0.5.1, Node
24, Playwright 1.65.2 y axe-core 4.10.2.

| Comprobación | Resultado |
|---|---|
| `./scripts/build.sh` con capa interactiva y finalización | Correcto, sin advertencias de HTML |
| `./scripts/build-classic.sh` | Correcto; variante sin capa |
| Enlaces internos | 346 comprobados, 0 rotos |
| Anclas originales | 111 páginas correctas |
| Estructura clásica | 114 unidades correctas |
| `mdbook test` | Todos los ejemplos pasan |
| `check_interactive.py` | 7 quizzes y 3 visualizaciones válidos |
| Playwright: interacción y reanudación | 11 pruebas correctas |
| Playwright: accesibilidad y estructura | 3 pruebas correctas |
| Playwright: capítulos del piloto | 4 pruebas correctas |
| Playwright: sin JavaScript | 1 prueba correcta |
| Playwright: aislamiento, /clasico/ e impresión | 4 pruebas correctas |
| Python: salida generada y fragmentos Rust | 8 pruebas correctas (5 casos Rust) |
| axe-core sobre las cuatro páginas del piloto | 0 violaciones detectadas |

Total: **23 pruebas de navegador** correctas, más **8 pruebas Python**.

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

Las cuatro páginas del piloto pasan axe-core con el modo activo. No se declara conformidad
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

El piloto sirve de patrón para una primera extensión técnica acotada sobre tiempos de
vida (capítulo 10). La revisión heurística no permite afirmar que se haya validado con
estudiantes. Antes de extender el patrón de forma general siguen pendientes:

1. revisión editorial independiente;
2. pruebas con estudiantes principiantes;
3. pruebas con lector de pantalla;
4. revisión de los resultados y ajuste de feedback.
