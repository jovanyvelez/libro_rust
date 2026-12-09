# Acerca de esta edición en español {#acerca-de-esta-edicion-espanola}

Esta es una edición comunitaria en español de *The Rust Programming Language*, el libro
introductorio oficial de Rust. No es una publicación oficial del proyecto Rust ni de sus
autores; es una adaptación independiente que aspira a conservar con rigor el contenido,
la intención pedagógica y la estructura de la obra original.

## Fuente y revisión

La traducción se basa en el repositorio oficial
[`rust-lang/book`](https://github.com/rust-lang/book), en la revisión
`c976903459e37407cfa6964530ea3469957b3549` (25 de noviembre de 2026), que corresponde a
la edición publicada con Rust 1.99.1 y a los modismos de la edición 2024 del lenguaje.

El sitio se genera con [mdBook](https://rust-lang.github.io/mdBook/) 0.5.1, la misma
herramienta que utiliza el libro original. Se conservan los nombres de archivo, las rutas,
la jerarquía de capítulos, los listados de código y las anclas de los encabezados para
facilitar la comparación con el original y la sincronización de futuras actualizaciones.

## Criterios de traducción

- Se usa español internacional, con tratamiento de «tú» y sin regionalismos innecesarios.
- Los términos propios de Rust que no deben traducirse —palabras clave, tipos, funciones,
  comandos, atributos, macros y nombres de herramientas— se conservan exactamente.
- Los términos técnicos que se mantienen en inglés, como *trait*, *crate*, *borrow
  checker*, *slice*, *mutex* o *runtime*, se explican en español la primera vez que
  resultan relevantes.
- Los conceptos traducibles, como *ownership* («propiedad»), *borrowing* («préstamo») o
  *lifetime* («tiempo de vida»), usan una traducción estable y documentada.
- Los ejemplos de código, los comentarios de los listados, los mensajes del compilador y
  las salidas de terminal se conservan en su forma original. Así se garantiza que los
  ejemplos sigan siendo válidos y que el lector reconozca los mensajes que verá en su
  entorno real.
- Las notas y advertencias del original se conservan y se traducen; las aclaraciones
  añadidas por la edición española se identifican de forma explícita como «Nota de la
  edición en español».

Las decisiones terminológicas se centralizan en el
[glosario de la edición](appendix-08-glosario.html#glosario-edicion-espanola). Ese
glosario es un recurso adicional y no forma parte del libro original.

## Conservación de enlaces y anclas

Traducir un encabezado cambia el identificador que mdBook genera automáticamente. Para
evitar enlaces rotos, esta edición conserva los identificadores originales en inglés
mediante atributos explícitos de encabezado (`{#...}`). El texto visible está en español;
las anclas siguen siendo las del libro original. De este modo, los enlaces internos,
las referencias cruzadas y los enlaces profundos externos siguen funcionando.

## Licencia y atribución {#licencia-y-atribucion}

El libro original se distribuye bajo una licencia dual MIT/Apache-2.0. Esta adaptación se
ofrece bajo los mismos términos. Los nombres de los autores originales, el repositorio de
origen y la licencia se conservan en los archivos `LICENSE-MIT`, `LICENSE-APACHE` y
`COPYRIGHT` del proyecto.

Si encuentras un error de traducción, una inconsistencia terminológica o un enlace roto,
consulta primero la revisión original citada y, después, el historial de esta edición.
Las correcciones deben mantener la fidelidad técnica y la naturalidad del texto, y han de
registrarse en el glosario cuando afecten a una decisión terminológica.

## Edición interactiva

Una parte de esta edición incorpora una capa educativa opcional con cuestionarios, visualizaciones y seguimiento local del progreso. La capa se activa desde el botón **Interactivo** y no modifica el texto clásico ni las URLs existentes. Los datos de progreso se guardan únicamente en el navegador; no hay cuentas, telemetría ni servicios externos.

La capa interactiva incluye una introducción complementaria a la compilación, el capítulo 3 completo (variables, tipos, funciones y flujo de control), la propiedad, los préstamos, los slices y los tiempos de vida. Incluye 47 cuestionarios: 30 adaptados del banco de Brown y 17 propios. El capítulo 3 tiene cobertura completa (20 de 20 preguntas); los capítulos 4 y 10 tienen una selección editorial. El banco completo contiene 222 preguntas y la cobertura restante está documentada, pregunta a pregunta, en `BROWN_QUIZ_INVENTORY.md` y `data/brown-quiz-inventory.json`. Su diseño se inspira en ideas pedagógicas de la edición experimental de Rust de la Universidad de Brown, pero la implementación, los textos y las visualizaciones son propios de esta edición; no existe afiliación con Brown University.

## Créditos y atribuciones {#creditos-y-atribuciones}

- Autores originales: Steve Klabnik, Carol Nichols y Chris Krycho, con contribuciones de la comunidad de Rust.
- Edición experimental de Brown University: Cognitive Engineering Lab, autor del banco de cuestionarios del que se adaptaron 30 preguntas, con atribución y trazabilidad por archivo e identificador.
- Herramientas evaluadas: `mdbook-quiz` y Aquascope.
- Traducción, adaptación y capa interactiva: comunidad de esta edición española.

Las licencias y atribuciones completas están en los archivos `LICENSE-MIT`, `LICENSE-APACHE`, `COPYRIGHT` y `CREDITS.md` del repositorio.

## Cómo leer los errores del compilador {#diagnosticos-rust}

Un diagnóstico de Rust combina varias piezas: la severidad, un identificador, la
ubicación, fragmentos de código subrayados, etiquetas y notas. Esta guía conserva los
mensajes originales en inglés y los explica en español. Si todavía no conoces el recorrido
desde el código fuente hasta la ejecución, consulta primero
[De los lenguajes interpretados a Rust](como-funciona-la-compilacion.html).

### Anatomía de un diagnóstico {#anatomia-diagnostico}

No hace falta memorizar todos los elementos de un mensaje. La estructura suele ser la
misma y se puede leer de arriba abajo.

#### Un error real, línea a línea {#anatomia-ejemplo-error}

Este programa pasa un `i32` a una función que espera `u8`:

```console
error[E0308]: mismatched types
 --> src/main.rs:3:13
  |
3 |     saludar(edad);
  |     ------- ^^^^ expected `u8`, found `i32`
  |     |
  |     arguments to this function are incorrect
  |
note: function defined here
 --> src/main.rs:6:4
  |
6 | fn saludar(veces: u8) {
  |    ^^^^^^^ ---------
help: you can convert an `i32` to a `u8` and panic if the converted value doesn't fit
  |
3 |     saludar(edad.try_into().unwrap());
  |                 ++++++++++++++++++++

error: aborting due to 1 previous error

For more information about this error, try `rustc --explain E0308`.
```

| Componente | Significado |
|---|---|
| `error` | Severidad. Impide generar el ejecutable. `warning` solo avisa. |
| `[E0308]` | Identificador estable del error. Se consulta con `rustc --explain E0308`. |
| `mismatched types` | Resumen del problema: los tipos no coinciden. |
| `--> src/main.rs:3:13` | Archivo, línea y columna donde se manifiesta. |
| Fragmento de código | Contexto con el número de línea. |
| `^^^^` y `-------` | Subrayados que indican las expresiones señaladas. `^^^^` suele ser el fragmento principal; `-------` señala uno secundario relacionado. |
| `expected ... found ...` | El tipo que el contexto exige y el que se encontró (`u8` e `i32` son tipos de entero; no necesitas sus detalles para leer el mensaje). |
| `arguments to this function are incorrect` | Etiqueta que explica el subrayado secundario. |
| `note: function defined here` | Información adicional con otra ubicación: la firma que impone el tipo esperado. |
| `For more information ...` | Enlace indirecto a la explicación oficial del identificador. |

#### Una advertencia no es un error {#anatomia-ejemplo-warning}

```console
warning: unused variable: `total`
 --> src/main.rs:2:9
  |
2 |     let total = 1;
  |         ^^^^^ help: if this is intentional, prefix it with an underscore: `_total`
  |
  = note: `#[warn(unused_variables)]` (part of `#[warn(unused)]`) on by default

warning: 1 warning emitted
```

El programa puede compilar y ejecutarse: la advertencia no lo impide. La nota indica qué
ajuste del compilador activó el aviso y el `help` propone una convención: `_total` expresa
que no piensas usar el valor. No es obligatorio renombrar la variable; primero decide si la
advertencia señala un descuido real.

#### Una sugerencia no es una orden {#anatomia-ejemplo-help}

```console
error[E0384]: cannot assign twice to immutable variable `x`
 --> src/main.rs:3:5
  |
2 |     let x = 1;
  |         - first assignment to `x`
3 |     x = 2;
  |     ^^^^^ cannot assign twice to immutable variable
  |
help: consider making this binding mutable
  |
2 |     let mut x = 1;
  |         +++

warning: value assigned to `x` is never read
 --> src/main.rs:2:13
  |
2 |     let x = 1;
  |             ^ this value is reassigned later and never used
3 |     x = 2;
  |     ----- `x` is overwritten here before the previous value is read
  |
  = note: `#[warn(unused_assignments)]` (part of `#[warn(unused)]`) on by default

error: aborting due to 1 previous error; 1 warning emitted

For more information about this error, try `rustc --explain E0384`.
```

El bloque `help` propone un cambio concreto y muestra un diff: las líneas con `+++` se
añadirían. Antes de aceptarlo, pregúntate si la intención del programa era realmente
modificar `x` o si la segunda asignación es un resto que debería eliminarse. Añadir `mut`
silencia este error, pero puede ocultar el problema de diseño.

### Método de lectura en ocho pasos {#metodo-diagnosticos}

1. **Lee el diagnóstico principal.** Empieza por el primer `error`, no por las advertencias.
2. **Identifica el archivo y la línea.** La flecha `-->` indica la ubicación.
3. **Observa las expresiones señaladas.** Distingue los subrayados principales de los secundarios.
4. **Lee las notas adicionales.** `note`, `help` y los bloques de contexto explican relaciones.
5. **Comprende la regla del lenguaje.** Por ejemplo: un enlace inmutable no se puede reasignar.
6. **Evalúa las sugerencias.** No las apliques mecánicamente: pueden corregir el síntoma y no la causa.
7. **Realiza una corrección razonada.** Decide si cambias el tipo, el valor, el enlace o el diseño.
8. **Ejecuta de nuevo `cargo check`.** Confirma que desaparece el error y que no aparecieron otros.

> **Dos precauciones.** La ubicación subrayada no siempre es la causa raíz: un tipo esperado
> puede venir de una firma en otra línea o de otro archivo. Y una sugerencia del compilador
> resuelve lo que el compilador puede demostrar, no necesariamente lo que querías hacer.

### Errores introductorios: sintaxis, tipos y mutabilidad {#diagnosticos-introductorios}

Estos casos aparecen en los primeros capítulos y no requieren conocer propiedad, préstamos
avanzados ni tiempos de vida. Se pueden leer después de [variables y mutabilidad](ch03-01-variables-and-mutability.html)
y [tipos de datos](ch03-02-data-types.html).

#### E0308: tipos incompatibles {#diagnostico-e0308}

**Mensaje del compilador:** <code>error[E0308]: mismatched types</code>

```rust,compile_fail,E0308,noplayground
let cantidad: u32 = "42";
```

La anotación exige `u32`, pero el literal es `&str`. Usa `42` si el dato es un
número conocido; si recibes texto, emplea `parse::<u32>()` y maneja su `Result`.
[Tipos de datos](ch03-02-data-types.html) · [E0308 oficial](https://doc.rust-lang.org/error_codes/E0308.html)

#### E0596: modificación de un enlace no mutable {#diagnostico-e0596}

**Mensaje del compilador:** <code>error[E0596]: cannot borrow &#96;s&#96; as mutable, as it is not declared as mutable</code>

```rust,compile_fail,E0596,noplayground
let s = String::from("hola");
s.push('!');
```

`push` requiere `&mut self`; el enlace propietario no admite ese préstamo. Declara
`let mut s` si quieres modificarlo. Si quieres preservar `s`, modifica una nueva
cadena. Declarar mutable un enlace a `&String` no vuelve mutable el valor prestado.
[Variables y mutabilidad](ch03-01-variables-and-mutability.html) · [E0596 oficial](https://doc.rust-lang.org/error_codes/E0596.html)

### Propiedad y movimiento {#diagnosticos-propiedad}

Conviene leer antes [¿qué es la propiedad?](ch04-01-what-is-ownership.html), especialmente
la noción de propietario y la de movimiento.

#### E0382: valor usado después de moverlo {#diagnostico-e0382}

**Mensaje del compilador:** <code>error[E0382]: borrow of moved value: &#96;s&#96;</code>

```rust,compile_fail,E0382,noplayground
let s = String::from("hola");
let destino = s;
println!("{s}");
```

`destino` recibe la propiedad; `println!` intenta tomar prestado `s` después del
movimiento. Usa `destino` si solo necesitas un propietario. Si necesitas dos cadenas
independientes, puedes clonar antes de mover; si solo quieres observar, toma prestado.
[Movimiento](ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move) · [E0382 oficial](https://doc.rust-lang.org/error_codes/E0382.html)

### Referencias y préstamos {#diagnosticos-referencias}

Conviene leer antes [referencias y préstamos](ch04-02-references-and-borrowing.html) y
las reglas de las referencias.

#### E0499: dos préstamos mutables a la vez {#diagnostico-e0499}

**Mensaje del compilador:** <code>error[E0499]: cannot borrow &#96;s&#96; as mutable more than once at a time</code>

```rust,compile_fail,E0499,noplayground
let mut s = String::new();
let a = &mut s;
let b = &mut s;
a.push('a');
b.push('b');
```

Los dos préstamos exclusivos se solapan porque `a` vuelve a usarse después de crear
`b`. Termina de usar `a` antes de crear `b`, o usa una sola referencia para ambas
operaciones.
[Referencias mutables](ch04-02-references-and-borrowing.html#mutable-references) · [E0499 oficial](https://doc.rust-lang.org/error_codes/E0499.html)

#### E0502: préstamo mutable con lecturas activas {#diagnostico-e0502}

**Mensaje del compilador:** <code>error[E0502]: cannot borrow &#96;s&#96; as mutable because it is also borrowed as immutable</code>

```rust,compile_fail,E0502,noplayground
let mut s = String::from("hola");
let vista = &s;
s.clear();
println!("{vista}");
```

`clear` requiere acceso exclusivo, pero la vista compartida todavía se usará. Imprime
primero si quieres observar el contenido anterior. Si necesitas conservarlo después
de vaciar `s`, crea una copia propia del contenido antes de modificarlo.
[Referencias mutables](ch04-02-references-and-borrowing.html#mutable-references) · [E0502 oficial](https://doc.rust-lang.org/error_codes/E0502.html)

### Traits y tipos genéricos {#diagnosticos-traits}

Conviene leer antes [definir comportamiento compartido con traits](ch10-02-traits.html).

#### E0277: falta una implementación de trait {#diagnostico-e0277}

**Mensaje del compilador:** <code>error[E0277]: &#96;Vec&lt;{integer}&gt;&#96; doesn't implement &#96;std::fmt::Display&#96;</code>

```rust,compile_fail,E0277,noplayground
fn imprime<T: std::fmt::Display>(valor: T) {
    println!("{valor}");
}
imprime(vec![1, 2]);
```

`Vec<i32>` no implementa `Display`, que exige esta función. Si quieres una vista
para depuración, define una función que acepte `Debug` y use `{:?}`. Si la salida es
para lectores, decide un formato y transforma los elementos en ese texto.
[Traits](ch10-02-traits.html) · [E0277 oficial](https://doc.rust-lang.org/error_codes/E0277.html)

### Tiempos de vida {#diagnosticos-tiempos-de-vida}

Estos errores aparecen al trabajar con referencias que deben vivir cierto tiempo. No son
necesarios para empezar: conviene leerlos después de [validar referencias con tiempos de vida](ch10-03-lifetime-syntax.html).

#### E0597: una referencia sobrevive al valor {#diagnostico-e0597}

**Mensaje del compilador:** <code>error[E0597]: &#96;s&#96; does not live long enough</code>

```rust,compile_fail,E0597,noplayground
let vista;
{
    let s = String::from("hola");
    vista = &s;
}
println!("{vista}");
```

`s` se destruye al terminar el bloque, antes del uso de la referencia. Mueve el uso
dentro del bloque, declara el propietario en el bloque exterior o mueve el valor al
enlace exterior si necesitas conservarlo.
[Tiempos de vida](ch10-03-lifetime-syntax.html) · [E0597 oficial](https://doc.rust-lang.org/error_codes/E0597.html)

#### E0106: falta especificar un tiempo de vida {#diagnostico-e0106}

**Mensaje del compilador:** <code>error[E0106]: missing lifetime specifier</code>

```rust,compile_fail,E0106,noplayground
fn saludo() -> &str {
    let s = String::from("hola");
    &s
}
```

La firma no tiene un préstamo de entrada del que se pueda inferir el tiempo de
vida del retorno. Además, anotar un tiempo de vida no prolonga el valor local.
Devuelve `String` para transferir su propiedad; si el texto viene de un argumento,
devuelve una vista de ese argumento con su tiempo de vida.
[Referencias colgantes](ch04-02-references-and-borrowing.html#dangling-references) · [E0106 oficial](https://doc.rust-lang.org/error_codes/E0106.html)
