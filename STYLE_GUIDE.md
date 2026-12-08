# Guía de estilo de la edición en español

Esta guía complementa a `GLOSSARY.md`. Si una regla de estilo entra en conflicto con el
glosario, prevalece el glosario para la terminología y esta guía para la redacción.

## 1. Voz y registro

- **Segunda persona singular: «tú».** Nunca «usted», «vosotros» ni formas impersonales
  que suenen distantes.
  - Bien: «Puedes crear una variable con `let`».
  - Mal: «Usted puede crear una variable con `let`».
  - Mal: «Se puede crear una variable con `let`» cuando el original se dirige al lector.
- **Primera persona del plural para el recorrido del libro.** «Veamos», «analicemos»,
  «volvamos a», «construiremos». Es el tono del original.
- **Imperativo para instrucciones.** «Ejecuta `cargo build`», «abre el archivo».
- **Registro profesional y cercano.** Ni académico ni coloquial. Evita muletillas,
  diminutivos y humor añadido.
- **Español internacional.** Evita regionalismos marcados. Prefiere «computadora»,
  «archivo», «directorio», «aplicación», «en línea». No uses «ordenador», «fichero»,
  «vosotros», «che» ni «vale» como muletilla.
- **Consistencia de tratamiento.** No alternes «tú» y «nosotros» en la misma explicación
  sin motivo retórico.
- **«Persona usuaria» con moderación.** Es una opción válida, pero repetirla en cada
  párrafo resulta artificial. Alterna con «usuario», «quien usa el programa» o
  reformula la frase. No cambies el sujeto del original.
- **Rustaceans.** Se conserva como nombre de la comunidad, en cursiva la primera vez
  si el contexto lo justifica. No se traduce por «Rustáceos».

## 2. Naturalidad

- Reordena la oración cuando sea necesario para que suene española, sin alterar el
  contenido. El inglés técnico abusa de la voz pasiva, los gerundios y las oraciones
  encadenadas; en español suelen funcionar mejor la voz activa y las oraciones breves.
- No traduzcas palabra por palabra expresiones como *under the hood* («internamente»),
  *out of the box* («de forma predeterminada») o *trade-off* («compromiso»).
- Evita los calcos:
  - *make sure* → «asegúrate de» (no «haz seguro»).
  - *a number of* → «varios» (no «un número de»).
  - *the fact that* → «que» o «el hecho de que», solo si es necesario.
  - *in order to* → «para».
  - *as well as* → «además de» o «y».
  - *is able to* → «puede».
  - *allows you to* → «te permite».
  - *this is because* → «esto se debe a que».
- No introduzcas conectores que el original no tiene. El texto debe conservar su
  progresión pedagógica, no convertirse en una sucesión de «además», «por otro lado» y
  «en conclusión».
- Conserva las analogías. Si una imagen inglesa no funciona en español, reformúlala sin
  cambiar el concepto técnico. Documenta el cambio en la revisión si es significativo.

## 3. Puntuación y tipografía

- **Comillas:** usa «» para citar términos y comillas inglesas solo dentro de código o
  de citas que ya las contengan. No uses comillas rectas en prosa.
- **Rayas:** usa la raya (—) para incisos, sin espacios exteriores: «el compilador —que
  verifica todo— se detiene».
- **Guiones:** usa el guion (-) para palabras compuestas y rangos.
- **Puntos suspensivos:** tres puntos (…), sin espacio antes.
- **Signos de apertura:** usa ¿ y ¡ al inicio de preguntas y exclamaciones.
- **Dos puntos:** minúscula inicial después de dos puntos, salvo cita o nombre propio.
- **Punto y coma:** para separar elementos de una enumeración compleja.
- **Números:** coma decimal en prosa (3,14), punto en código (`3.14`). Separa los miles
  con espacio fino o sin separador, nunca con coma. Porcentajes con espacio: «10 %».
- **Fechas:** «8 de diciembre de 2026», no «12/08/2026».
- **Siglas:** en mayúsculas y sin puntos: API, FFI, ABI, AST, TCP, HTTP, UTF-8. En la
  primera aparición, desarrolla el significado si aporta claridad.
- **Código en línea:** siempre entre comillas invertidas, incluidas las palabras clave,
  los nombres de archivo, los comandos y las rutas.
- **Cursivas:** para énfasis y para términos extranjeros que no sean código. No abuses.
- **Negritas:** solo para énfasis fuerte, como en el original.

## 4. Títulos y encabezados

- **Mayúscula solo en la primera palabra y en nombres propios.** No uses Title Case
  inglés.
  - Bien: «Variables y mutabilidad»
  - Mal: «Variables Y Mutabilidad»
- **No añadas, elimines ni cambies de nivel encabezados.** El script `scripts/heading_ids.py`
  conserva los identificadores originales por posición. Si un encabezado no tiene
  correspondencia, el script fallará y habrá que corregir la estructura.
- **No escribas identificadores `{#...}` a mano.** Los inyecta el script de publicación.
- **Conserva el texto de los encabezados que son términos de código** (`match`, `if let`,
  `Box<T>`, etc.) y traduce solo las palabras que los rodean.
- **Títulos de capítulo:** traducción natural, no literal. «Fearless Concurrency» →
  «Concurrencia sin miedo». «The Slice Type» → «El tipo slice».

## 5. Enlaces y referencias

- **Conserva el destino de todos los enlaces.** Traduce solo el texto visible.
  - `[“References and Borrowing”](ch04-02-references-and-borrowing.html#references-and-borrowing)`
    → `[«Referencias y préstamos»](ch04-02-references-and-borrowing.html#references-and-borrowing)`
- **No cambies las rutas de archivo ni las anclas.** Los identificadores de encabezado se
  conservan en inglés mediante el script, de modo que las anclas originales siguen
  funcionando.
- **Enlaces externos:** conserva la URL original. Si el recurso solo existe en inglés, no
  inventes una alternativa en español.
- **Enlaces a listados:** usa «listado 4-1» en el texto y conserva el número.
- **Referencias a figuras:** «figura 4-1».
- **No añadas enlaces nuevos** salvo que sean imprescindibles para una nota de la edición
  en español; en ese caso, usa una URL estable y verifica que funcione.

## 6. Código, listados y salidas

### Regla de oro

**El código no se toca.** Se conserva exactamente el contenido de los bloques cercados,
las directivas de inclusión y los archivos de `listings/`.

- No traduzcas identificadores, variables, funciones, estructuras, enumeraciones, traits,
  crates, archivos, dependencias, literales, comandos ni mensajes del compilador.
- No cambies la indentación, los atributos de los bloques (`rust,ignore`, `rust,no_run`,
  `rust,panic`, `text`, etc.), las líneas ocultas (`# `), las regiones `// ANCHOR` ni las
  directivas `{{#include}}` y `{{#rustdoc_include}}`.
- No corrijas ejemplos deliberadamente incorrectos. Si el original no compila, la
  traducción tampoco debe compilar.
- No modernices código de la edición de Rust 2024.
- **Comentarios de código:** se conservan en inglés. Es una decisión deliberada para
  preservar la literalidad de los listados, las pruebas y las inclusiones. La prosa
  explica lo necesario.
- **Mensajes de error, salidas de terminal y backtraces:** se conservan exactamente en
  inglés. Traduce solo las explicaciones que los rodean.
- **Bloques de salida esperada:** no los regeneres ni los traduzcas.

### `<Listing>`

El preprocesador propio del libro transforma etiquetas como:

```html
<Listing number="4-1" caption="A string literal is stored in the binary" file-name="src/main.rs">
```

Se traduce **solo el valor de `caption`**, manteniendo:

- `number` sin cambios.
- `file-name` sin cambios.
- El tipo de comillas del atributo (simples o dobles).
- Las comillas invertidas dentro de la leyenda.
- El resto de la etiqueta, exactamente igual.

```html
<Listing number="4-1" caption="Un literal de cadena se almacena en el binario" file-name="src/main.rs">
```

No traduzcas `file-name`. El preprocesador mostrará «Archivo: …» y «Listado 4-1: …»
gracias a la localización de `packages/mdbook-trpl`.

### Notas

Las notas del original usan `> Note:`. En español se traducen como `> Nota:`. El
preprocesador `mdbook-trpl-note` reconoce ambos prefijos. No cambies el formato de cita
(`>`) ni añadas HTML.

```markdown
> Nota: Si prefieres no usar `rustup`, consulta la sección de instalación.
```

## 7. Términos técnicos

- **Primera aparición:** usa la forma indicada en el glosario.
  - Categoría B: «El *borrow checker* (verificador de préstamos)…».
  - Categoría C: «La propiedad (*ownership*)…».
- **Apariciones posteriores:** solo el término español (categoría C) o solo el inglés
  (categoría B). No repitas la aclaración en cada sección.
- **No traduzcas nombres de tipos, traits, métodos ni macros.** `String`, `str`, `Vec<T>`,
  `Option<T>`, `Result<T, E>`, `Box<T>`, `Rc<T>`, `RefCell<T>`, `Future`, `Stream`,
  `Pin`, `Send`, `Sync`, `Sized`, `Copy`, `Clone`, `Drop`, `Deref`, `Fn`, `FnMut`,
  `FnOnce`, `Iterator`, `IntoIterator`, `From`, `Into`, `Display`, `Debug`, etc.
- **Cuando un término tenga varios significados**, usa la acepción técnica correcta:
  - *reference* → referencia; *pointer* → puntero.
  - *scope* → ámbito; *lifetime* → tiempo de vida.
  - *statement* → sentencia; *expression* → expresión.
  - *declaration* → declaración; *definition* → definición.
  - *parameter* → parámetro; *argument* → argumento.
- **No inventes traducciones para términos de la categoría B.** Si dudas, consulta el
  glosario o propone una entrada nueva antes de continuar.

## 8. Notas de la edición en español

- Solo se permiten cuando sean excepcionales, técnicamente verificables y no alteren la
  secuencia pedagógica.
- Deben ir marcadas exactamente así:

```markdown
> **Nota de la edición en español:** …
```

- No añadas opiniones, comparaciones con otros lenguajes ni contenido docente nuevo.
- Si la nota corrige una errata del original, indica la errata y la fuente.
- Registra cada nota en `PROGRESS.md`.

## 9. Recursos adicionales de la edición

- `src/acerca-de-esta-edicion.md`: presentación de la edición, revisión fijada, versiones,
  licencia y política de traducción.
- `src/appendix-08-glosario.md`: glosario navegable para lectores, generado a partir de
  `GLOSSARY.md`. No editar a mano.
- `GLOSSARY.md`: fuente de verdad terminológica.
- `PROGRESS.md`: estado por capítulo, notas añadidas y resultados de verificación.

## 10. Lista de verificación por unidad

Antes de dar una unidad por terminada:

- [ ] Se tradujo todo el texto visible, incluidas leyendas de listados y texto alternativo.
- [ ] No se modificó ningún bloque de código, directiva de inclusión ni archivo de
      `listings/`.
- [ ] No se añadieron ni eliminaron encabezados; se conservó su nivel y orden.
- [ ] Los destinos de los enlaces no cambiaron.
- [ ] Los términos siguen `GLOSSARY.md`.
- [ ] Se usa «tú» y español internacional.
- [ ] Se conservaron las notas como `> Nota:`.
- [ ] Se conservaron las etiquetas `<Listing>` y sus atributos `number` y `file-name`.
- [ ] `scripts/verify_unit.py <archivo>` no reporta diferencias estructurales.
- [ ] `mdbook build` termina sin errores.
- [ ] Se actualizó `PROGRESS.md`.

## 11. Frases de referencia

| Inglés | Español preferido |
|---|---|
| Let's take a look at… | Veamos… |
| Let's say… | Supongamos que… |
| In this chapter, we'll… | En este capítulo, vamos a… |
| As you can see… | Como puedes ver… |
| This is important because… | Esto es importante porque… |
| For now… | Por ahora… |
| At this point… | En este punto… |
| In the next section… | En la siguiente sección… |
| Recall that… | Recuerda que… |
| Note that… | Ten en cuenta que… |
| This means that… | Esto significa que… |
| For example… | Por ejemplo… |
| However… | Sin embargo… |
| Therefore… | Por lo tanto… |
| Instead… | En su lugar… / En cambio… |
| Keep in mind… | Ten en cuenta… |
| Let's try it! | ¡Probémoslo! |
| It works! | ¡Funciona! |
| This won't work. | Esto no funcionará. |
| The compiler will tell us… | El compilador nos dirá… |
| We can fix this by… | Podemos solucionarlo… |
| This is a common pattern. | Este es un patrón común. |
| Under the hood… | Internamente… |
| Out of the box… | De forma predeterminada… |
| From scratch… | Desde cero… |
| Trade-off… | Compromiso… |
| Edge case… | Caso límite… |
| Boilerplate… | Código repetitivo… |

## 12. Capa educativa interactiva

La capa interactiva es material adicional, no texto oficial. Debe identificarse como
«Edición interactiva · material adicional» y no alterar la secuencia del capítulo clásico.

- **Sin encabezados HTML `<h1>`…`<h6>`.** Usa elementos con `role="heading"` y
  `aria-level`; los IDs de ancla del libro clásico no deben cambiar.
- **Idioma:** todo el texto visible en español internacional, con «tú».
- **Cuestionarios:**
  - cada pregunta debe tener un propósito formativo y un contexto verificable;
  - exactamente una opción correcta;
  - feedback específico para cada opción, explicando el error conceptual;
  - explicación general que conecte con la regla de Rust;
  - enlace al apartado del libro que permite repasar;
  - nunca limitarse a «Correcto»/«Incorrecto».
- **Visualizaciones:** deben distinguir el modelo pedagógico de la implementación real del
  compilador, tener al menos dos pasos y una descripción textual equivalente.
- **Código:** se conserva en inglés y se escapa correctamente en HTML (`&`, `<`, `>`).
- **Progreso:** solo `localStorage`; sin cuentas, telemetría ni servicios externos. Debe
  existir una acción de restablecimiento y un aviso de que completar no equivale a dominar.
- **Accesibilidad:** controles nativos, `<fieldset>`/`<legend>`, `aria-live` para el
  feedback, foco visible, teclado, contraste y `prefers-reduced-motion`.
- **Modo clásico:** oculto por defecto; el lector decide activarlo. La lectura clásica debe
  funcionar sin JavaScript.
- **Nuevas actividades:** añadirlas a `interactive/` y al manifiesto, y ejecutar
  `python3 scripts/check_interactive.py` y `npm run test:interactive`.
