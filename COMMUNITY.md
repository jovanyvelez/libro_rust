# Preparación para reconocimiento comunitario

Este documento prepara una posible solicitud de inclusión en el apéndice de traducciones del
libro oficial. **No se ha enviado ninguna solicitud ni se ha modificado un repositorio
externo.** Cualquier publicación requiere autorización explícita del responsable del
proyecto.

## Descripción breve

Edición comunitaria en español de *The Rust Programming Language*, basada en la revisión
oficial `c976903459e37407cfa6964530ea3469957b3549`, con traducción completa, glosario
terminológico, controles de calidad, publicación estática y un piloto interactivo opcional
para propiedad, préstamos y slices.

## Enlaces

- Sitio: <https://jovanyvelez.github.io/libro_rust/>
- Repositorio: <https://github.com/jovanyvelez/libro_rust>
- Libro original: <https://doc.rust-lang.org/book/>

## Evidencias de mantenimiento

- Traducción de 114 unidades y 188 615 palabras.
- 33 unidades con revisión independiente; el resto con verificación estructural y
  muestreo.
- 346 enlaces internos y 111 páginas con anclas originales.
- `mdbook test` correcto.
- 23 pruebas de navegador para el piloto interactivo.
- axe-core sin violaciones en las cuatro páginas del piloto con el modo activo.
- CI reproducible en GitHub Actions.
- Glosario, guía de estilo, estrategia de sincronización y registro de decisiones.
- Licencia dual MIT/Apache-2.0 y atribuciones en `CREDITS.md`.

## Limitaciones que deben declararse

- No hay estudio con estudiantes reales.
- No hay pruebas con lectores de pantalla reales.
- Solo el capítulo 4 tiene capa interactiva.
- Aquascope y `mdbook-quiz` fueron evaluados, pero no integrados.
- La revisión editorial independiente de los textos interactivos está pendiente.

## Borrador de entrada para el apéndice de traducciones

> **Spanish** — [El lenguaje de programación Rust](https://jovanyvelez.github.io/libro_rust/)
> — traducción comunitaria completa, con glosario terminológico, edición clásica y un
> piloto interactivo opcional.

No se debe presentar como traducción oficial ni afirmar que el proyecto Rust o Brown
University la respaldan.

## Borrador de descripción para un pull request

> Añade una edición comunitaria en español de *The Rust Programming Language*, basada en la
> revisión `c976903...`. Incluye traducción completa, glosario, validaciones automatizadas y
> un piloto interactivo opcional para el capítulo de propiedad. La edición clásica conserva
> el texto, los ejemplos, las URLs y las anclas originales.

## Requisitos antes de enviar

- [ ] Revisión editorial independiente del piloto.
- [ ] Validación con estudiantes.
- [ ] Revisión de licencias y atribuciones por una persona responsable.
- [ ] Confirmación de que el repositorio y el sitio son estables.
- [ ] Autorización explícita para abrir el pull request.
