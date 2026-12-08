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
| `index.html` | 22 946 B | 23 091 B |
| `ch04-01` | 58 655 B | 73 735 B |
| `print.html` | 2 068 499 B | 2 072 626 B |
| CSS interactivo | — | 8 408 B |
| JS interactivo | — | 15 592 B |
| Cuestionarios | — | 7 |
| Visualizaciones | — | 3 |

Medición local del 2026-12-08 tras corregir la revisión. El incremento de `ch04-01`
frente a la variante clásica actual (58 790 B) es de **14 945 bytes** sin comprimir.
Frente a la línea base histórica también hay diferencias del tema y accesibilidad.
El CSS y JS interactivos solo se referencian en las cuatro páginas del piloto.
`print.html` no contiene los suplementos ni carga sus recursos. La variante clásica
elimina también los archivos generados de esos recursos; conserva `a11y.css` y `a11y.js`.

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
- `python3 scripts/check_interactive.py --classic book-classic`: correcto.
- `python3 scripts/stage_classic.py`: publica la copia clásica en `book/clasico/`; enlaces y
  anclas se comprueban también en esa ruta.
- 8 pruebas Python: siete regresiones del HTML generado y una con cinco casos contrastados
  contra rustc (E0382, E0502, E0106, copia de enteros y pánico por límite UTF-8).

### Navegador

```text
npm run test:interactive
23 passed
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
- estructura accesible;
- recursos ausentes fuera del piloto y en la variante estrictamente clásica;
- edición clásica servida en `/clasico/` sin la capa interactiva;
- impresión sin suplementos;
- conservación de la reanudación durante la lectura clásica y seguimiento de anclas activo;
- bloques Rust sin playground ni ejecución externa;
- radios bloqueados después de comprobar y reactivados al reintentar.

Playwright reconstruye ambas variantes y arranca servidores propios en 18766 y 18767.
No reutiliza servidores existentes; un puerto ocupado hace fallar la ejecución.

### Accesibilidad

- axe-core sobre la capa interactiva: **0 violaciones** con etiquetas WCAG 2.0/2.1/2.2 A y AA.
- axe-core sobre las cuatro páginas del piloto con el modo activo: **0 violaciones**.
- Los diagramas de memoria tienen grupos nombrados y cabeceras con rol; la tabla de permisos
  incluye `caption` y `scope`.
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

El piloto supera las comprobaciones técnicas ejecutadas, incluidas las regresiones de
aislamiento de recursos y salida clásica. Estas pruebas no demuestran ausencia de toda
regresión ni validación pedagógica. La revisión editorial y las pruebas con personas
siguen pendientes antes de expandir la interactividad.
