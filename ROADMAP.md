# Roadmap de evolución

## Estado actual

- [x] Traducción clásica completa.
- [x] Auditoría estructural y publicación.
- [x] Línea base técnica y etiqueta de referencia.
- [x] Análisis de la edición de Brown University.
- [x] Arquitectura de una sola fuente con capa interactiva opcional.
- [x] Capa del capítulo 3 completo, propiedad, préstamos y slices, con extensión a
  tiempos de vida y un recurso de compilación:
  - [x] 47 cuestionarios, con los tres tipos del banco de Brown y el capítulo 3 completo
    (20/20).
  - [x] 5 visualizaciones estáticas.
  - [x] Introducción a la compilación y anatomía de diagnósticos, con avisos en el
    capítulo 1.
  - [x] Panel de progreso local.
  - [x] Modo interactivo persistente y desactivable.
  - [x] Portada con las dos ediciones y selector permanente con conservación de capítulo
    y ancla.
  - [x] Metadatos por página, canónico, Open Graph, sitemap y robots.
  - [x] Pruebas de navegador, teclado, móvil y accesibilidad de la capa.
- [ ] Validación con estudiantes reales.
- [ ] Revisión editorial independiente de los textos interactivos.
- [x] Primera extensión: tiempos de vida en el capítulo 10.
- [ ] Resto del banco de Brown: 142 preguntas pendientes y 49 exclusiones documentadas.

## Fases siguientes

### Fase A — Consolidar la capa interactiva

- Revisión editorial independiente de los textos interactivos.
- Revisión técnica de las respuestas contra Rust 1.99.
- Pruebas con lectores reales, idealmente principiantes y personas con lector de pantalla.
- Ajustar feedback según los errores observados.
- Corregir los problemas de accesibilidad heredados del tema de mdBook que sean viables.

### Fase B — Expansión priorizada

1. Tiempos de vida (capítulo 10): primer caso aplicado; ampliación adicional opcional.
2. Estructuras y enumeraciones (capítulos 5 y 6).
3. Coincidencia de patrones (capítulo 19).
4. Traits y genéricos (capítulo 10).
5. Manejo de errores (capítulo 9).
6. Clausuras e iteradores (capítulo 13).
7. Punteros inteligentes (capítulo 15).
8. Concurrencia (capítulo 16).
9. Programación asíncrona (capítulo 17).
10. `unsafe` (capítulo 20).

Cada nueva unidad debe pasar el mismo contrato de contenido y las mismas pruebas.

### Fase C — Visualizaciones avanzadas

- Evaluar un conjunto pequeño de visualizaciones precalculadas para préstamos y tiempos de
  vida.
- No integrar Aquascope en producción hasta disponer de una cadena reproducible que no
  dependa de una toolchain nightly sin fijación estricta.
- Mantener siempre una descripción textual equivalente.

### Fase D — Seguimiento personal

- Evaluar notas por sección con almacenamiento local y borrado claro.
- Evaluar importación de progreso con validación de esquema.
- No introducir cuentas ni sincronización remota.

### Fase E — Mantenimiento

- Detectar cambios upstream y capítulos renombrados.
- Revisar quizzes afectados por cambios de código o de comportamiento del compilador.
- Revisar dependencias de pruebas (Playwright, axe-core).
- Publicar solo después de la validación completa.

## Criterios de no expansión

No se ampliará una funcionalidad si:

- la capa muestra problemas de estabilidad o accesibilidad;
- el mantenimiento supera el beneficio pedagógico;
- requiere telemetría, cuentas o un servidor;
- duplica contenido oficial sin una ventaja clara;
- no se puede probar de forma reproducible.
