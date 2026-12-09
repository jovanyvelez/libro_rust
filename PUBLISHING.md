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
4. Finaliza el HTML: retira suplementos de impresión y recursos interactivos fuera de las
   páginas con actividades.
5. Copia la variante clásica a `book/clasico/` con `scripts/stage_classic.py`.
6. Comprueba enlaces internos y anclas en la raíz y en `/clasico/`.
7. Ejecuta `scripts/finalize_site.py`: añade metadatos por página, canónico, Open Graph,
   el selector de edición, `sitemap.xml`, `robots.txt` y la imagen social.

`mdbook build` solo produce una salida intermedia; no la publiques sin ejecutar
`python3 scripts/finalize_interactive.py book` y
`python3 scripts/finalize_site.py book`.

La integración continua de `.github/workflows/es.yml` reproduce este proceso y valida la capa
interactiva y la variante clásica antes de empaquetar el artefacto de Pages.

La edición publicada en `book/` incluye la capa interactiva **oculta por defecto** y una
portada propia con las dos ediciones. La variante estrictamente clásica se genera en
`book-classic/` y se copia a `book/clasico/`, que se publica en `/clasico/`. La portada
interactiva no se incluye en la variante clásica: `/clasico/` conserva la página de título
del libro. Ambas variantes se generan desde la misma fuente.

```text
https://jovanyvelez.github.io/libro_rust/          # portada + libro con capa opcional
https://jovanyvelez.github.io/libro_rust/clasico/  # edición estrictamente clásica
```

## Metadatos y duplicación entre ediciones

`scripts/finalize_site.py` genera los metadatos de las dos ediciones. La estrategia es
deliberadamente conservadora:

- cada edición es indexable y declara un canónico autorreferente; la página de título
  clásica canonicaliza a `/clasico/`, que contiene la misma portada;
- el título y la descripción distinguen «Edición clásica» de «Edición interactiva»;
- cada página enlaza a su equivalente con `rel="alternate"`;
- Open Graph usa `og-cover.png`, generado desde `theme/og-cover.svg`;
- `sitemap.xml` incluye las dos ediciones y `robots.txt` lo declara;
- `print.html`, `404.html` y las páginas de navegación no se indexan;
- no se añaden servicios de analítica, píxeles ni herramientas comerciales de SEO.

No se excluye una edición completa de los buscadores. Si en el futuro se decide
canonicalizar una hacia la otra, debe registrarse en `DECISIONS.md` y comprobarse que las
URLs clásicas siguen siendo accesibles.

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
   y la revisión de origen. El workflow **Edición en español** publica automáticamente
   cada push a `interactive`; `main` se conserva como línea histórica y no se despliega
   desde este flujo. La edición clásica queda disponible en `/clasico/`.

La compilación, la estructura, los ejemplos y la capa interactiva son pasos bloqueantes.
Las pruebas de navegador se ejecutan en CI como diagnóstico: si el runner falla, se
conserva el artefacto `playwright-failure` y se revisa antes de ampliar el contenido.
Esto no sustituye la validación local ni las pruebas con personas.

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
- [ ] La portada no apunta a sí misma desde «Comenzar a aprender».
- [ ] El selector de edición conserva capítulo y ancla y no borra el progreso.
- [ ] El recurso de compilación y los avisos del capítulo 1 se ven en ambas ediciones,
      pero no en `print.html`.
- [ ] La guía de errores conserva `diagnosticos-rust` y las anclas `diagnostico-e####`.
- [ ] No quedan enlaces `../reference`, `../std`, `../nomicon` ni `../unstable-book`
      en el HTML publicado; los destinos de `doc.rust-lang.org` responden.
- [ ] `book/sitemap.xml`, `book/robots.txt` y `book/og-cover.png` existen.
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
