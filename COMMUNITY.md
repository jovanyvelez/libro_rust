# Preparación para reconocimiento comunitario

Este documento prepara una posible solicitud de inclusión en el apéndice de traducciones del
libro oficial. **No se ha enviado ninguna solicitud ni se ha modificado un repositorio
externo.** Cualquier publicación requiere autorización explícita del responsable del
proyecto.

## Descripción breve

Edición comunitaria en español de *The Rust Programming Language*, basada en la revisión
oficial `c976903459e37407cfa6964530ea3469957b3549`, con traducción completa, glosario
terminológico, controles de calidad, publicación estática y una capa interactiva opcional
para propiedad, préstamos, slices y tiempos de vida.

## Enlaces

- Sitio: <https://jovanyvelez.github.io/libro_rust/>
- Repositorio: <https://github.com/jovanyvelez/libro_rust>
- Libro original: <https://doc.rust-lang.org/book/>

## Evidencias de mantenimiento

- Traducción de 114 unidades y 188 615 palabras.
- 33 unidades con revisión independiente; el resto con verificación estructural y
  muestreo.
- 372 enlaces internos y 111 páginas con anclas originales.
- `mdbook test` correcto.
- 47 cuestionarios, 5 visualizaciones y cobertura completa del capítulo 3 de Brown.
- 52 pruebas de navegador para la capa interactiva, la portada y el selector de edición.
- axe-core sin violaciones en las diez páginas con actividades y en la portada.
- Introducción complementaria a la compilación y guía de diagnóstico por prerrequisitos.
- CI reproducible en GitHub Actions.
- Glosario, guía de estilo, estrategia de sincronización y registro de decisiones.
- Licencia dual MIT/Apache-2.0 y atribuciones en `CREDITS.md`.

## Limitaciones que deben declararse

- No hay estudio con estudiantes reales.
- No hay pruebas con lectores de pantalla reales.
- La capa interactiva cubre los capítulos 4 y 10; el resto se mantiene clásico.
- Aquascope y `mdbook-quiz` fueron evaluados, pero no integrados.
- La revisión editorial independiente de los textos interactivos está pendiente.
- La capa interactiva cubre los capítulos 3, 4 y 10; no se ha extendido al resto del libro.

## Borrador de entrada para el apéndice de traducciones

> **Spanish** — [El lenguaje de programación Rust](https://jovanyvelez.github.io/libro_rust/)
> — traducción comunitaria completa, con glosario terminológico, edición clásica y
> actividades interactivas opcionales de propiedad y tiempos de vida.

No se debe presentar como traducción oficial ni afirmar que el proyecto Rust o Brown
University la respaldan.

## Borrador de descripción para un pull request

> Añade una edición comunitaria en español de *The Rust Programming Language*, basada en la
> revisión `c976903...`. Incluye traducción completa, glosario, validaciones automatizadas y
> actividades interactivas opcionales para propiedad y tiempos de vida. La edición clásica
> conserva el texto, los ejemplos, las URLs y las anclas originales.

## Requisitos antes de enviar

- [ ] Revisión editorial independiente de la capa interactiva.
- [ ] Validación con estudiantes.
- [ ] Revisión de licencias y atribuciones por una persona responsable.
- [ ] Confirmación de que el repositorio y el sitio son estables.
- [ ] Autorización explícita para abrir el pull request.
