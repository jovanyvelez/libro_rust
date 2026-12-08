# Capa interactiva

Esta carpeta contiene los suplementos de los capítulos 4 y 10 y el aviso de la portada,
que añade `scripts/mdbook_interactive.py`.

- `manifest.json`: capítulos y actividades del piloto.
- `ch04-*.html`: secciones adicionales, cuestionarios y visualizaciones.
- `ch10-03.html`: actividad sobre tiempos de vida en el retorno.
- `portada.html`: acceso público a los recursos, sin cargar la capa interactiva.
- El contenido está oculto por defecto y se muestra con el botón **Interactivo**.
- No se editan los archivos de `src/` para añadir actividades.
- Un bloque delimitado por `<!-- trpl-before: ID -->` y `<!-- /trpl-before -->`
  se sitúa antes del encabezado clásico con ese ID. Los bloques delimitados deben
  contener HTML completo. Los ejemplos Rust usan `noplayground`.
- Cada cambio debe validarse con `python3 scripts/check_interactive.py book`,
  `python3 scripts/check_interactive.py --classic book-classic` y
  `npm run test:interactive`.
- Los fragmentos de los cuestionarios se contrastan con `rustc` mediante
  `python3 -m unittest discover -s tests -p 'test_*.py'`.

Las visualizaciones son una **abstracción pedagógica**, no una representación literal de la
memoria del compilador. Se inspiran en las ideas de la edición experimental de Brown
University; los textos, el código y las visualizaciones de esta carpeta son propios y no
están afiliados a Brown University.
