# Estado de la edición interactiva

**Actualizado:** 2026-12-08

## Piloto

| Unidad | Capa | Cuestionarios | Visualizaciones | Estado |
|---|---|---:|---:|---|
| `ch04-00-understanding-ownership.md` | Introducción al modo y al piloto | 0 | 0 | Implementado |
| `ch04-01-what-is-ownership.md` | Pila/montículo, movimiento y copia | 3 | 1 | Implementado |
| `ch04-02-references-and-borrowing.md` | Permisos, conflictos y referencias colgantes | 2 | 1 | Implementado |
| `ch04-03-slices.md` | Vistas, préstamos y límites UTF-8 | 2 | 1 | Implementado |

## Funcionalidades implementadas

- [x] Modo interactivo opcional, persistente y desactivable.
- [x] Capa adicional inyectada solo en los cuatro capítulos del piloto.
- [x] Edición clásica intacta y funcional sin JavaScript.
- [x] 7 cuestionarios con feedback específico por opción.
- [x] 3 visualizaciones estáticas con pasos y descripción textual.
- [x] Progreso local de capítulos y actividades.
- [x] Exportación y restablecimiento del progreso.
- [x] Enlace para continuar en la última sección visitada.
- [x] Pruebas Playwright de interacción, persistencia, teclado, móvil, modo clásico y
      ausencia de peticiones externas de la capa.
- [x] Auditoría axe de las cuatro páginas del piloto sin violaciones detectables.
- [x] Validación automatizada de preguntas, respuestas correctas, feedback y enlaces.
- [x] Recursos interactivos limitados a las páginas del piloto; variante estrictamente
      clásica e impresión sin suplementos ni referencias a esos recursos.
- [x] Validación del HTML generado y 8 pruebas Python, incluidos cinco fragmentos de
      cuestionarios contrastados con rustc.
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
- [ ] Traducción de nuevas preguntas si se incorporan desde Brown.
- [ ] Evaluación de notas personales.
- [ ] Expansión a otros capítulos.
- [ ] Integración o descarte definitivo de Aquascope.
- [ ] Revisión del impacto en el tamaño del sitio tras la expansión.

## Decisiones vigentes

- No se usa `mdbook-quiz` en el piloto; ver `BROWN_ANALYSIS.md`.
- No se usa Aquascope en el piloto; las visualizaciones son estáticas y propias.
- No hay telemetría, cuentas ni servicios externos. Los bloques de la capa llevan
  `noplayground` y no se ejecutan desde el navegador.
- El modo clásico es el estado predeterminado.
- Las URLs existentes no cambian.
- La capa se inserta después del texto clásico; por eso los cuestionarios se presentan como
  comprobación, no como predicción previa a la explicación.

## Métricas

- Cuestionarios: **7**.
- Visualizaciones: **3**.
- Capítulos con capa: **4**.
- Pruebas Playwright: **23** (incluyen accesibilidad y `/clasico/`).
- Pruebas Python: **8**, con cinco casos Rust dentro de una prueba.
- Incremento de HTML de `ch04-01` frente a la variante clásica actual: **14 945 B**.
- Peticiones externas atribuibles a la capa: **0**.
- Peticiones externas de la edición base que se conservan: el playground de Rust de los
  ejemplos clásicos, ya existente antes de esta evolución.
