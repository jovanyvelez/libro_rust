# Instrucciones para agentes de traducción

Lee este documento completo antes de empezar. Después consulta `GLOSSARY.md` y
`STYLE_GUIDE.md`. Si algo entra en conflicto, prevalece `GLOSSARY.md` para la
terminología y `STYLE_GUIDE.md` para la redacción.

## Objetivo

Traducir al español, de forma completa y natural, las unidades que se te asignen,
conservando exactamente la estructura, el código y la intención pedagógica del
original inglés.

## Fuentes

- Original inglés: `reference/src/<archivo>.md`
- Traducción: `src/<archivo>.md` (sobrescríbelo por completo)
- Ejemplos ya traducidos que sirven de referencia de estilo:
  `src/ch01-02-hello-world.md`, `src/ch04-01-what-is-ownership.md`,
  `src/title-page.md`. No los copies; úsalos para calibrar el tono.

## Procedimiento

1. Lee el original completo y localiza los términos nuevos en `GLOSSARY.md`.
2. Traduce el archivo entero. No resumas, no omitas párrafos, notas, enlaces ni
   ejemplos. No añadas contenido nuevo.
3. Escribe la traducción en `src/<archivo>.md` con UTF-8 y salto de línea final.
4. Ejecuta `python3 scripts/verify_unit.py <archivo>.md`.
5. Corrige todos los `ERROR`. Los `AVISO` pueden ser falsos positivos, pero
   revísalos: si el aviso señala una leyenda o un párrafo sin traducir, corrígelo.
6. Repite hasta que no haya errores. No ejecutes `heading_ids.py` ni el resto de
   scripts globales.

## Reglas estructurales obligatorias

- **No modifiques ningún bloque de código.** Se conservan exactamente las cercas,
  los atributos (`rust,ignore`, `rust,no_run`, `text`, `console`, etc.), las
  líneas ocultas (`# `), la indentación y el contenido.
- **No modifiques las directivas** `{{#include ...}}` ni
  `{{#rustdoc_include ...}}`.
- **No modifiques las etiquetas `<Listing>`** salvo el valor de `caption`.
  `number` y `file-name` se conservan literalmente.
- **No añadas ni elimines encabezados.** Conserva su número, nivel y orden. No
  escribas identificadores `{#...}`; se añaden después automáticamente.
- **No cambies los destinos de los enlaces ni de las imágenes.** Traduce solo el
  texto visible y el texto alternativo (`alt`). Conserva las URL y las anclas.
- **Conserva los comentarios HTML** (`<!-- ignore -->`, `<!-- Old headings... -->`,
  etc.) exactamente como están, incluidos los comentarios que indican que no se
  eliminen encabezados.
- **Conserva las etiquetas HTML** (`<span>`, `<img>`, `<a id=...>`) y sus
  atributos estructurales. Traduce los textos visibles y los `alt`, pero no los
  `src`, `id`, `class` ni `style`.
- **Notas:** convierte `> Note:` en `> Nota:`. Conserva el resto de la cita y sus
  encabezados. No cambies `> ### ...` por otra cosa.
- **Listados:** traduce solo la leyenda de `<Listing caption="...">`. El
  preprocesador mostrará «Archivo:» y «Listado N.º:» automáticamente.
- **Figuras:** traduce `<span class="caption">Figure 4-1: ...</span>` como
  `<span class="caption">Figura 4-1: ...</span>`.
- **Nombre de archivo en HTML:** `<span class="filename">Filename: ...</span>` →
  `<span class="filename">Archivo: ...</span>`.
- **Código, mensajes del compilador, salidas de terminal y backtraces:** se
  conservan en inglés. Traduce solo la prosa que los rodea.
- **Comentarios dentro del código:** se conservan en inglés.

## Reglas de redacción

- Segunda persona singular «tú», español internacional, tono cercano y
  profesional.
- No traduzcas literalmente expresiones inglesas; adapta la sintaxis sin cambiar
  el significado.
- No introduzcas regionalismos, anglicismos innecesarios ni lenguaje académico.
- Mantén la terminología del glosario en todo el archivo y entre archivos.
- Primera aparición de un término de categoría B: explica brevemente en español.
  Después usa solo el término inglés.
- Primera aparición de un término de categoría C: usa la traducción y, si aporta
  claridad, el inglés entre paréntesis. No repitas la aclaración.
- No confundas los pares del glosario (ownership/borrowing, move/copy,
  concurrency/parallelism, data race/race condition, `String`/`str`, trait/type,
  lifetime/scope, reference/pointer, memory safety/thread safety, async/threads).
- Conserva el tono pedagógico: transiciones, preguntas retóricas, analogías y
  llamadas de atención. Si una analogía no funciona en español, reformúlala sin
  cambiar el concepto.
- No conviertas el texto en listas ni resúmenes.

## Términos nuevos

No edites `GLOSSARY.md` ni `data/status.json`; otros agentes trabajan en paralelo.
Si aparece un término que no está en el glosario:

- Si es de categoría A (código, tipo, comando, API), consérvalo y no lo añadas.
- Si es de categoría B o C y no ofrece dudas, usa una traducción coherente con el
  glosario y anótala en el informe final.
- Si hay ambigüedad o riesgo técnico, detente y explica el caso en el informe en
  lugar de inventar una decisión contradictoria.

## Informe final

Al terminar, responde con:

1. Archivos completados y número aproximado de palabras.
2. Resultado de `verify_unit.py` para cada archivo (OK o avisos).
3. Términos nuevos o decisiones que deban incorporarse a `GLOSSARY.md`.
4. Cualquier párrafo que haya requerido una adaptación de la analogía o de la
   sintaxis y por qué.
5. Enlaces, notas o listados que hayan presentado problemas.

No actualices `PROGRESS.md`; el coordinador lo hará al revisar el lote.
