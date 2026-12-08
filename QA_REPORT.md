# Informe de calidad

## 1. Línea base clásica

Fecha: 2026-12-08. Referencia local: etiqueta `baseline-edicion-clasica-2026-12-08`,
commit `d168a70`.

| Métrica | Valor |
|---|---|
| Tamaño del sitio | 16 MB |
| Archivos generados | 205 |
| Páginas HTML | 139 |
| `index.html` | 22 946 bytes |
| `ch04-01-what-is-ownership.html` | 58 655 bytes |
| `print.html` | 2 068 499 bytes |
| Índice de búsqueda | ~6,3 MB |
| `book.js` | 32 KB |
| `searcher.js` | 20 KB |
| `highlight.js` | 136 KB |

Comprobaciones iniciales:

- `./scripts/build.sh`: correcto.
- `./scripts/verify.sh`: correcto.
- 345 enlaces internos, 0 anclas rotas.
- 111 páginas con anclas originales.
- 114 unidades estructuralmente conformes.
- `mdbook test`: correcto.

Accesibilidad inicial de la página clásica `ch04-01` con axe-core:

- `aria-allowed-attr` en `#mdbook-sidebar-toggle`.
- `aria-valid-attr` por `aria-role` en las notas semánticas (corregido después en el
  preprocesador local).
- `scrollable-region-focusable` en `.language-console`.
- `target-size` en un enlace activo de la barra lateral.

La línea base no incluía pruebas de navegador ni auditoría axe automatizada; se
incorporaron durante esta evolución para poder comparar.

## 2. Resultado tras el piloto

| Métrica | Antes | Después |
|---|---:|---:|
| `index.html` | 22 946 B | 23 078 B |
| `ch04-01` | 58 655 B | 72 765 B |
| `print.html` | 2 068 499 B | 2 109 385 B |
| CSS interactivo | — | 8 408 B |
| JS interactivo | — | 15 264 B |
| Cuestionarios | — | 7 |
| Visualizaciones | — | 3 |

El incremento del capítulo principal del piloto es de **14 110 bytes** sin comprimir. El CSS
y el JavaScript adicionales se cargan en todas las páginas, pero el JS termina de inmediato
si no existe capa interactiva; el HTML adicional solo se inyecta en cuatro capítulos.

## 3. Pruebas ejecutadas

### Construcción y contenido

```text
./scripts/build.sh                         OK
./scripts/build-classic.sh                 OK
./scripts/verify.sh                        OK
./scripts/test_examples.sh                 OK
python3 scripts/check_interactive.py book  OK: 7 quizzes, 3 visualizaciones
```

- Enlaces internos: **346**, 0 rotos.
- Anclas: **111 páginas**.
- Unidades clásicas: **114**.
- La variante clásica no contiene `.trpl-layer`.

### Navegador

```text
npm run test:interactive
17 passed
```

Cubre:

- capa oculta por defecto;
- activación, persistencia y desactivación;
- teclado;
- respuesta correcta e incorrecta;
- reintento;
- progreso persistente;
- visualizaciones por pasos;
- marcado de sección;
- enlace de continuación;
- móvil sin desbordamiento horizontal;
- ausencia de peticiones externas atribuibles a la capa;
- funcionamiento sin JavaScript;
- estructura accesible.

### Accesibilidad

- axe-core sobre la capa interactiva: **0 violaciones** con etiquetas WCAG 2.0/2.1/2.2 A y AA.
- axe-core sobre las cuatro páginas del piloto con el modo activo: **0 violaciones**.
- Se corrigieron los problemas heredados detectados en la línea base:
  - las notas usan `role="note"` en lugar de `aria-role`;
  - el control de la barra lateral tiene rol de botón y navegación por teclado;
  - los bloques de código desplazables reciben foco y una etiqueta;
  - el enlace activo de la barra lateral alcanza el tamaño táctil mínimo.

No se declara conformidad WCAG completa: la auditoría automatizada no sustituye la revisión
manual con lectores de pantalla ni las pruebas con personas.

## 4. Rendimiento y privacidad

- Sin frameworks, fuentes adicionales ni servicios de terceros para la capa.
- Sin peticiones de red iniciadas por `interactive.js`.
- Sin telemetría, cuentas ni cookies.
- Progreso en `localStorage`, con exportación y restablecimiento.
- `prefers-reduced-motion` respetado; no hay animaciones decorativas.
- El sitio sigue siendo estático y compatible con GitHub Pages.

Las peticiones a `play.rust-lang.org` que aparecen al cargar algunas páginas provienen del
playground clásico de mdBook y existían antes de esta evolución. No forman parte de la capa
interactiva.

## 5. Limitaciones

- No hay estudio con estudiantes reales.
- No hay prueba con lector de pantalla real.
- No hay medición en hardware modesto ni perfil de red lento.
- El análisis de Brown es una inspección del repositorio, no una reproducción completa de su
  sitio.
- La revisión editorial independiente de los textos interactivos está pendiente.

## 6. Conclusión

El piloto es estable, reproducible y no degrada la edición clásica. Supera las pruebas
técnicas y de accesibilidad de la capa. No se declara validado pedagógicamente con
estudiantes; esa validación es el siguiente paso antes de expandir la interactividad.
