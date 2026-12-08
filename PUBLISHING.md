# Publicación del sitio

El sitio es completamente estático y se genera con `mdbook build` en el directorio
`book/`. No necesita servidor de aplicaciones ni frameworks adicionales.

## Construcción reproducible

```bash
./scripts/build.sh
```

El flujo:

1. Genera `src/appendix-08-glosario.md` desde `GLOSSARY.md`.
2. Inyecta las anclas originales en los encabezados.
3. Ejecuta `mdbook build` con mdBook 0.5.1 y Rust 1.99.
4. Comprueba enlaces internos y anclas.

La integración continua de `.github/workflows/es.yml` reproduce este proceso y
publica el resultado como artefacto `libro-es`.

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

3. No publiques desde este repositorio de trabajo a un servicio externo sin
   revisar antes la licencia, la atribución y la revisión de origen. El flujo de
   CI incluido solo genera el artefacto; no despliega.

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
