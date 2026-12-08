# Capa interactiva

Esta carpeta contiene el material educativo adicional que se inyecta en el capítulo 4
mediante `scripts/mdbook_interactive.py`.

- `manifest.json`: capítulos y actividades del piloto.
- `ch04-*.html`: secciones adicionales, cuestionarios y visualizaciones.
- El contenido está oculto por defecto y se muestra con el botón **Interactivo**.
- No se editan los archivos de `src/` para añadir actividades.
- Cada cambio debe validarse con `python3 scripts/check_interactive.py book`,
  `python3 scripts/check_interactive.py --classic book-classic` y
  `npm run test:interactive`.
- Los fragmentos de los cuestionarios se contrastan con `rustc` mediante
  `python3 -m unittest discover -s tests -p 'test_*.py'`.

Las visualizaciones son una **abstracción pedagógica**, no una representación literal de la
memoria del compilador. Se inspiran en las ideas de la edición experimental de Brown
University; los textos, el código y las visualizaciones de esta carpeta son propios y no
están afiliados a Brown University.
