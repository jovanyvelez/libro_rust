# Estrategia de sincronización con upstream

## Fuente de verdad

- Libro oficial: `rust-lang/book`
- Revisión fijada: `c976903459e37407cfa6964530ea3469957b3549`
- Copia de comparación: `reference/src/`
- Mapa de anclas: `data/heading-ids.json`
- Manifiesto interactivo: `interactive/manifest.json`

## Capas del proyecto

| Capa | Ubicación | Se sincroniza con upstream |
|---|---|---|
| Texto clásico | `src/*.md` | Sí, conservando la traducción |
| Ejemplos | `listings/`, `packages/trpl/` | Sí |
| Preprocesadores base | `packages/mdbook-trpl/` | Sí, con adaptaciones locales documentadas |
| Tema e interfaz | `theme/` | Revisar en cada actualización de mdBook |
| Capa interactiva | `interactive/` | No; es contenido propio |
| Pruebas interactivas | `tests/`, `scripts/check_interactive.py` | No |
| Glosario y guía | `GLOSSARY.md`, `STYLE_GUIDE.md` | Propios |

## Procedimiento

1. Configura el remoto oficial si aún no existe y obtén la revisión nueva:

   ```bash
   git remote add upstream https://github.com/rust-lang/book.git  # solo la primera vez
   git fetch upstream
   git switch -c sync/upstream-$(date +%Y-%m-%d)
   git merge upstream/main
   ```

   Resuelve los conflictos conservando la traducción y la estructura de anclas. No
   sobrescribas `interactive/` con contenido upstream.

2. Copia la nueva fuente inglesa a `reference/src/` y regenera el HTML inglés si es
   necesario. Actualiza `data/heading-ids.json` con `scripts/extract_heading_ids.py` usando
   ese HTML.
3. Fusiona los cambios en la rama de traducción.
4. Ejecuta `python3 scripts/verify_unit.py` para cada unidad modificada.
5. Regenera anclas y glosario:

   ```bash
   python3 scripts/heading_ids.py
   python3 scripts/build_glossary.py
   ```

6. Comprueba los capítulos del piloto:

   ```bash
   ./scripts/build.sh
   python3 scripts/check_interactive.py book
   npm run test:interactive
   ```

7. Revisa los quizzes afectados por cambios de comportamiento del lenguaje o de los
   ejemplos.
8. Actualiza `COMPATIBILITY.md`, `INTERACTIVE_STATUS.md`, `PROGRESS.md` y `QA_REPORT.md`.

## Detección de drift

- Si upstream renombra un capítulo, `interactive/manifest.json` deja de encontrar el
  destino y el preprocesador falla con un mensaje explícito.
- `check_interactive.py` compara IDs de quizzes, capítulos y JS; si se añade o elimina una
  actividad sin actualizar el manifiesto, falla.
- `verify_unit.py` detecta cambios de estructura, código, enlaces y notas en la traducción.
- `check_anchors.py` detecta encabezados nuevos o eliminados en el HTML construido.
- Los tests de navegador detectan roturas de interacción, persistencia y accesibilidad.

## Reglas de convivencia

- No modificar `interactive/` para “arreglar” un cambio upstream: primero se actualiza la
  traducción clásica y luego se revisa la capa.
- Las adaptaciones al preprocesador base deben quedar documentadas en `DECISIONS.md`.
- Las notas de la edición interactiva se marcan como material adicional; no se presentan
  como texto oficial.
