# Acerca de esta edición en español {#acerca-de-esta-edicion-espanola}

Esta es una edición comunitaria en español de *The Rust Programming Language*, el libro
introductorio oficial de Rust. No es una publicación oficial del proyecto Rust ni de sus
autores; es una adaptación independiente que aspira a conservar con rigor el contenido,
la intención pedagógica y la estructura de la obra original.

## Fuente y revisión

La traducción se basa en el repositorio oficial
[`rust-lang/book`](https://github.com/rust-lang/book), en la revisión
`c976903459e37407cfa6964530ea3469957b3549` (25 de noviembre de 2026), que corresponde a
la edición publicada con Rust 1.99.1 y a los modismos de la edición 2024 del lenguaje.

El sitio se genera con [mdBook](https://rust-lang.github.io/mdBook/) 0.5.1, la misma
herramienta que utiliza el libro original. Se conservan los nombres de archivo, las rutas,
la jerarquía de capítulos, los listados de código y las anclas de los encabezados para
facilitar la comparación con el original y la sincronización de futuras actualizaciones.

## Criterios de traducción

- Se usa español internacional, con tratamiento de «tú» y sin regionalismos innecesarios.
- Los términos propios de Rust que no deben traducirse —palabras clave, tipos, funciones,
  comandos, atributos, macros y nombres de herramientas— se conservan exactamente.
- Los términos técnicos que se mantienen en inglés, como *trait*, *crate*, *borrow
  checker*, *slice*, *mutex* o *runtime*, se explican en español la primera vez que
  resultan relevantes.
- Los conceptos traducibles, como *ownership* («propiedad»), *borrowing* («préstamo») o
  *lifetime* («tiempo de vida»), usan una traducción estable y documentada.
- Los ejemplos de código, los comentarios de los listados, los mensajes del compilador y
  las salidas de terminal se conservan en su forma original. Así se garantiza que los
  ejemplos sigan siendo válidos y que el lector reconozca los mensajes que verá en su
  entorno real.
- Las notas y advertencias del original se conservan y se traducen; las aclaraciones
  añadidas por la edición española se identifican de forma explícita como «Nota de la
  edición en español».

Las decisiones terminológicas se centralizan en el
[glosario de la edición](appendix-08-glosario.html#glosario-edicion-espanola). Ese
glosario es un recurso adicional y no forma parte del libro original.

## Conservación de enlaces y anclas

Traducir un encabezado cambia el identificador que mdBook genera automáticamente. Para
evitar enlaces rotos, esta edición conserva los identificadores originales en inglés
mediante atributos explícitos de encabezado (`{#...}`). El texto visible está en español;
las anclas siguen siendo las del libro original. De este modo, los enlaces internos,
las referencias cruzadas y los enlaces profundos externos siguen funcionando.

## Licencia y atribución

El libro original se distribuye bajo una licencia dual MIT/Apache-2.0. Esta adaptación se
ofrece bajo los mismos términos. Los nombres de los autores originales, el repositorio de
origen y la licencia se conservan en los archivos `LICENSE-MIT`, `LICENSE-APACHE` y
`COPYRIGHT` del proyecto.

Si encuentras un error de traducción, una inconsistencia terminológica o un enlace roto,
consulta primero la revisión original citada y, después, el historial de esta edición.
Las correcciones deben mantener la fidelidad técnica y la naturalidad del texto, y han de
registrarse en el glosario cuando afecten a una decisión terminológica.

## Edición interactiva

Una parte de esta edición incorpora una capa educativa opcional con cuestionarios, visualizaciones y seguimiento local del progreso. La capa se activa desde el botón **Interactivo** y no modifica el texto clásico ni las URLs existentes. Los datos de progreso se guardan únicamente en el navegador; no hay cuentas, telemetría ni servicios externos.

El piloto se centra en propiedad, préstamos y slices. Su diseño se inspira en ideas pedagógicas de la edición experimental de Rust de la Universidad de Brown, pero la implementación, los textos y las visualizaciones son propios de esta edición. No existe afiliación con Brown University.

## Créditos y atribuciones

- Autores originales: Steve Klabnik, Carol Nichols y Chris Krycho, con contribuciones de la comunidad de Rust.
- Edición experimental de Brown University: Cognitive Engineering Lab.
- Herramientas evaluadas: `mdbook-quiz` y Aquascope.
- Traducción, adaptación y capa interactiva: comunidad de esta edición española.

Las licencias y atribuciones completas están en los archivos `LICENSE-MIT`, `LICENSE-APACHE`, `COPYRIGHT` y `CREDITS.md` del repositorio.
