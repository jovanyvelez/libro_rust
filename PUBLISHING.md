# Publicación del sitio

El sitio es completamente estático y se genera con `./scripts/build.sh` en el directorio
`book/`. No necesita servidor de aplicaciones ni frameworks adicionales.

## Construcción reproducible

```bash
./scripts/build.sh
```

El flujo:

1. Genera `src/appendix-08-glosario.md` desde `GLOSSARY.md`.
2. Inyecta las anclas originales en los encabezados.
3. Ejecuta `mdbook build` con mdBook 0.5.1 y Rust 1.99.
4. Finaliza el HTML: retira suplementos de impresión y recursos interactivos fuera del piloto.
5. Copia la variante clásica a `book/clasico/` con `scripts/stage_classic.py`.
6. Comprueba enlaces internos y anclas en la raíz y en `/clasico/`.

`mdbook build` solo produce una salida intermedia; no la publiques sin ejecutar
`python3 scripts/finalize_interactive.py book`.

La integración continua de `.github/workflows/es.yml` reproduce este proceso y valida la capa
interactiva y la variante clásica antes de empaquetar el artefacto de Pages.

La edición publicada en `book/` incluye la capa interactiva **oculta por defecto**. La
variante estrictamente clásica se genera en `book-classic/` y se copia a `book/clasico/`,
que se publica en `/clasico/`. Ambas variantes se generan desde la misma fuente.

```text
https://jovanyvelez.github.io/libro_rust/          # libro con capa opcional
https://jovanyvelez.github.io/libro_rust/clasico/  # edición estrictamente clásica
```

## GitHub Pages

1. Ejecuta la compilación con la URL definitiva. Si el sitio se publica en
   `https://<usuario>.github.io/<repositorio>/`, añade en `book.toml`:

   ```toml
   [output.html]
   site-url = "/<repositorio>/"
   ```

   Si se publica en la raíz de un dominio propio, usa `site-url = "/"`.

2. Sube el contenido de `book/` a la rama de publicación (por ejemplo,
   `gh-pages`) o configura GitHub Pages para que use el artefacto generado por
   la acción correspondiente.

3. No publiques sin autorización explícita y sin revisar antes la licencia, la atribución
   y la revisión de origen. Los pushes y pull requests solo construyen y verifican.
   Para desplegar, una persona autorizada debe ejecutar manualmente el workflow
   **Edición en español** y marcar la entrada `publish`. Se permite `main` y la rama de
   vista previa `interactive`; una ejecución manual sin esa opción tampoco despliega.
   La vista previa desde `interactive` publica el libro con la capa opcional en la raíz y
   la edición clásica en `/clasico/`. Esto documenta el mecanismo, no autoriza a usarlo.

### Vista previa antes de integrar en main

Con el workflow actual se puede probar la rama `interactive` sin modificar `main`:

1. Ejecuta manualmente **Edición en español** sobre `interactive`.
2. Marca `publish`.
3. Comprueba la raíz y, especialmente, `/clasico/`.
4. Cuando la vista previa esté validada, integra `interactive` en `main` y vuelve a
   desplegar desde `main`.

La vista previa sustituye temporalmente el sitio publicado: la raíz pasa a ser la
compilación de `interactive`, aunque la edición clásica queda disponible en `/clasico/`.
No uses esta opción para una prueba que deba dejar intacto el sitio público.

## Servidor web convencional

Copia `book/` al directorio servido por Nginx, Apache o cualquier servidor
estático. Mantén la estructura de archivos y las rutas relativas.

## Comprobaciones antes de publicar

```bash
./scripts/verify.sh
./scripts/test_examples.sh
```

- [ ] Todas las unidades están en estado «Verificado» en `PROGRESS.md`.
- [ ] `python3 scripts/check_anchors.py book` no reporta diferencias.
- [ ] `python3 scripts/check_links.py book` no reporta enlaces rotos.
- [ ] `python3 scripts/audit_book.py` no reporta errores.
- [ ] `python3 scripts/audit_terminology.py` no reporta incidencias.
- [ ] La búsqueda funciona con términos acentuados, `ñ`, términos en inglés y
      equivalentes en español.
- [ ] Se revisaron las notas de la edición en español.
- [ ] La licencia y la atribución están presentes en el sitio.
- [ ] `npm run test:interactive` pasa.
- [ ] `python3 scripts/check_interactive.py book` pasa.
- [ ] La variante clásica compila sin la capa interactiva.
- [ ] `/clasico/` carga y conserva enlaces y anclas.
- [ ] La capa no introduce peticiones externas ni telemetría.

## Limitaciones conocidas de mdBook

- La interfaz se localiza mediante `theme/index.hbs`, `theme/book.js` y
  `theme/i18n.js`. Al actualizar mdBook, compara estas plantillas con las de la
  nueva versión y vuelve a aplicar las traducciones.
- El índice de búsqueda de mdBook usa la pipeline de elasticlunr en inglés. Las
  palabras acentuadas se indexan y se encuentran correctamente, pero una
  búsqueda sin acentos puede no coincidir con una palabra acentuada. Es una
  limitación del motor, no del contenido; se documenta para evitar falsos
  diagnósticos.
- El preprocesador `mdbook-trpl-note` acepta `Note:` y `Nota:`; el preprocesador
  `mdbook-trpl-listing` muestra «Archivo:» y «Listado N.º:». Ambos son locales al
  proyecto y deben revisarse al sincronizar con el repositorio original.
