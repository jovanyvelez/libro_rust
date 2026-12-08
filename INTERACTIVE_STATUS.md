# Estado de la edición interactiva

**Actualizado:** 2026-12-08

## Cobertura de la candidata 1.0

| Unidad | Capa | Cuestionarios | Visualizaciones | Estado |
|---|---|---:|---:|---|
| `ch03-01-variables-and-mutability.md` | Prueba breve de mutabilidad | 1 | 0 | Implementado |
| `ch04-00-understanding-ownership.md` | Introducción al modo y al recorrido | 0 | 0 | Implementado |
| `ch04-01-what-is-ownership.md` | Pila/montículo, movimiento y copia | 3 | 1 | Implementado |
| `ch04-02-references-and-borrowing.md` | Permisos, conflictos y referencias colgantes | 2 | 1 | Implementado |
| `ch04-03-slices.md` | Vistas, préstamos y límites UTF-8 | 2 | 1 | Implementado |
| `ch10-03-lifetime-syntax.md` | Tiempos de vida en el retorno | 1 | 0 | Implementado |

## Funcionalidades implementadas

- [x] Modo interactivo opcional, persistente y desactivable.
- [x] Capa intercalada en los capítulos 3, 4 y 10; acceso directo desde la portada.
- [x] Edición clásica intacta y funcional sin JavaScript.
- [x] 11 cuestionarios (8 propios y 3 adaptados de Brown) y dos ejercicios con pistas.
- [x] 3 visualizaciones estáticas con pasos y descripción textual.
- [x] Progreso local de capítulos y actividades.
- [x] Exportación y restablecimiento del progreso.
- [x] Enlace para continuar en la última sección visitada.
- [x] Pruebas Playwright de interacción, persistencia, teclado, móvil, modo clásico y
      ausencia de peticiones externas de la capa.
- [x] Validación automatizada de preguntas, respuestas, retroalimentación y enlaces.
- [x] Recursos interactivos limitados a las seis páginas con capa; variante estrictamente
      clásica e impresión sin suplementos ni referencias a esos recursos.
- [x] Validación del HTML generado y de fragmentos de cuestionarios, ejercicios y
      diagnósticos con rustc.
- [x] Bloques Rust sin playground ni ejecución externa; las respuestas se comprueban
      después de responder y los radios se bloquean hasta reintentar.
- [x] Visitas clásicas sin modificación del progreso; anclas recordadas en modo activo.
- [x] Modelo de memoria presentado como abstracción, y respuestas distribuidas entre las
      cuatro posiciones.

## Pendiente

- [ ] Revisión editorial independiente de los textos interactivos por una persona distinta
      de quien los redactó.
- [ ] Validación con estudiantes reales.
- [ ] Pruebas con lector de pantalla real (NVDA, JAWS o VoiceOver).
- [ ] Resto del banco de cuestionarios de Brown: 219 preguntas pendientes de
      traducción, adaptación contextual y validación.
- [ ] Ampliaciones opcionales según la cobertura de `PEDAGOGY.md`; no se añaden sin
      evidencia de uso real.
- [ ] Integración o descarte definitivo de Aquascope.
- [ ] Evaluación de notas personales.

## Decisiones vigentes

- No se usa `mdbook-quiz`; ver `BROWN_ANALYSIS.md`.
- No se usa Aquascope; las visualizaciones son estáticas y propias.
- No hay telemetría, cuentas ni servicios externos. Los bloques de la capa llevan
  `noplayground` y no se ejecutan desde el navegador.
- El modo clásico es el estado predeterminado.
- Las URLs existentes no cambian.
- Los bloques se intercalan con anclas clásicas. Las preguntas son de comprobación o de
  anticipación ante un caso nuevo.

## Métricas

- Cuestionarios: **11**.
- Visualizaciones: **3**.
- Capítulos con capa: **3** (seis páginas).
- Fichas de diagnóstico: **8**, en el artículo «Acerca de esta edición».
- Pruebas Playwright: **31**; pruebas Python: **8**; casos Rust: **18**.
- La portada no carga los recursos interactivos; solo enlaza al modo activo.
- Primer lote de Brown: 3 preguntas con los tres tipos, trazabilidad en `BROWN_QUIZ_INVENTORY.md`.
- Resultados de pruebas y mediciones: `QA_REPORT.md`.
- Peticiones externas atribuibles a la capa: **0**.
- Peticiones externas de la edición base que se conservan: el playground de Rust de los
  ejemplos clásicos, ya existente antes de esta evolución.
