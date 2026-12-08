# Programar un juego de adivinanzas {#programming-a-guessing-game}

¡Sumergámonos en Rust trabajando juntos en un proyecto práctico! Este capítulo
te presenta algunos conceptos comunes de Rust mostrándote cómo usarlos en un
programa real. Aprenderás sobre `let`, `match`, métodos, funciones asociadas,
crates externos (unidades de compilación) y mucho más. En los capítulos
siguientes exploraremos estas ideas con más detalle. En este capítulo, solo
practicarás los fundamentos.

Implementaremos un problema clásico de programación para principiantes: un juego
de adivinanzas. Así funciona: el programa generará un entero aleatorio entre 1 y
100. Luego pedirá al jugador que introduzca un intento. Una vez introducido el
intento, el programa indicará si es demasiado bajo o demasiado alto. Si el
intento es correcto, el juego imprimirá un mensaje de felicitación y saldrá.

## Configurar un proyecto nuevo {#setting-up-a-new-project}

Para configurar un proyecto nuevo, ve al directorio _projects_ que creaste en el
capítulo 1 y crea un proyecto nuevo con Cargo, así:

```console
$ cargo new guessing_game
$ cd guessing_game
```

El primer comando, `cargo new`, recibe el nombre del proyecto (`guessing_game`)
como primer argumento. El segundo comando cambia al directorio del proyecto
nuevo.

Observa el archivo _Cargo.toml_ generado:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial
rm -rf no-listing-01-cargo-new
cargo new no-listing-01-cargo-new --name guessing_game
cd no-listing-01-cargo-new
cargo run > output.txt 2>&1
cd ../../..
-->

<span class="filename">Archivo: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/Cargo.toml}}
```

Como viste en el capítulo 1, `cargo new` genera un programa «Hello, world!»
para ti. Echa un vistazo al archivo _src/main.rs_:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/src/main.rs}}
```

Ahora vamos a compilar este programa «Hello, world!» y ejecutarlo en el mismo
paso con el comando `cargo run`:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/output.txt}}
```

El comando `run` resulta útil cuando necesitas iterar rápidamente sobre un
proyecto, como haremos en este juego, probando cada iteración enseguida antes de
pasar a la siguiente.

Vuelve a abrir el archivo _src/main.rs_. Escribirás todo el código en este
archivo.

## Procesar un intento {#processing-a-guess}

La primera parte del programa del juego de adivinanzas solicitará una entrada al
usuario, procesará esa entrada y comprobará que tenga el formato esperado. Para
empezar, permitiremos que el jugador introduzca un intento. Introduce el código
del listado 2-1 en _src/main.rs_.

<Listing number="2-1" file-name="src/main.rs" caption="Código que obtiene un intento del usuario y lo imprime">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:all}}
```

</Listing>

Este código contiene mucha información, así que repasémoslo línea por línea.
Para obtener la entrada del usuario y luego imprimir el resultado como salida,
necesitamos traer al ámbito la biblioteca de entrada/salida `io`. La biblioteca
`io` proviene de la biblioteca estándar, conocida como `std`:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:io}}
```

De forma predeterminada, Rust tiene un conjunto de elementos definidos en la
biblioteca estándar que trae al ámbito de todos los programas. Este conjunto se
llama el _prelude_ (*preludio*), y puedes ver todo lo que contiene [en la
documentación de la biblioteca estándar][prelude].

Si un tipo que quieres usar no está en el prelude, tienes que traerlo al ámbito
explícitamente con una sentencia `use`. Usar la biblioteca `std::io` te
proporciona varias características útiles, incluida la capacidad de aceptar la
entrada del usuario.

Como viste en el capítulo 1, la función `main` es el punto de entrada al
programa:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:main}}
```

La sintaxis `fn` declara una función nueva; los paréntesis, `()`, indican que no
hay parámetros, y la llave, `{`, inicia el cuerpo de la función.

Como también aprendiste en el capítulo 1, `println!` es una macro que imprime
una cadena de texto en la pantalla:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print}}
```

Este código imprime un mensaje que indica en qué consiste el juego y solicita una
entrada al usuario.

### Almacenar valores con variables {#storing-values-with-variables}

A continuación, crearemos una _variable_ para almacenar la entrada del usuario,
así:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:string}}
```

¡Ahora el programa se pone interesante! En esta pequeña línea pasan muchas
cosas. Usamos la sentencia `let` para crear la variable. Aquí tienes otro
ejemplo:

```rust,ignore
let apples = 5;
```

Esta línea crea una variable nueva llamada `apples` y la vincula al valor `5`.
En Rust, las variables son inmutables de forma predeterminada, lo que significa
que, una vez que le damos un valor a la variable, ese valor no cambia.
Analizaremos este concepto en detalle en la sección [«Variables y
mutabilidad»][variables-and-mutability]<!-- ignore --> del capítulo 3. Para
hacer que una variable sea mutable, añadimos `mut` antes del nombre de la
variable:

```rust,ignore
let apples = 5; // immutable
let mut bananas = 5; // mutable
```

> Nota: La sintaxis `//` inicia un comentario que continúa hasta el final de la
> línea. Rust ignora todo lo que hay en los comentarios. Analizaremos los
> comentarios con más detalle en el [capítulo 3][comments]<!-- ignore -->.

Volviendo al programa del juego de adivinanzas, ahora ya sabes que `let mut
guess` introducirá una variable mutable llamada `guess`. El signo igual (`=`) le
dice a Rust que queremos vincular algo a la variable ahora. A la derecha del
signo igual está el valor al que se vincula `guess`, que es el resultado de
llamar a `String::new`, una función que devuelve una instancia nueva de
`String`. [`String`][string]<!-- ignore --> es un tipo de cadena de texto
proporcionado por la biblioteca estándar que puede crecer y está codificado en
UTF-8.

La sintaxis `::` de la línea `::new` indica que `new` es una función asociada
del tipo `String`. Una _función asociada_ es una función que se implementa sobre
un tipo, en este caso `String`. Esta función `new` crea una cadena de texto
nueva y vacía. Encontrarás una función `new` en muchos tipos porque es un nombre
común para una función que crea un valor nuevo de algún tipo.

En resumen, la línea `let mut guess = String::new();` ha creado una variable
mutable que actualmente está vinculada a una instancia nueva y vacía de
`String`. ¡Uf!

### Recibir la entrada del usuario {#receiving-user-input}

Recuerda que incluimos la funcionalidad de entrada/salida de la biblioteca
estándar con `use std::io;` en la primera línea del programa. Ahora llamaremos a
la función `stdin` del módulo `io`, que nos permitirá manejar la entrada del
usuario:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:read}}
```

Si no hubiéramos importado el módulo `io` con `use std::io;` al principio del
programa, aún podríamos usar la función escribiendo esta llamada como
`std::io::stdin`. La función `stdin` devuelve una instancia de
[`std::io::Stdin`][iostdin]<!-- ignore -->, que es un tipo que representa un
manejador de la entrada estándar de tu terminal.

A continuación, la línea `.read_line(&mut guess)` llama al método
[`read_line`][read_line]<!-- ignore --> sobre el manejador de la entrada
estándar para obtener la entrada del usuario. También pasamos `&mut guess` como
argumento a `read_line` para indicarle en qué cadena de texto debe almacenar la
entrada del usuario. La tarea completa de `read_line` consiste en tomar lo que
el usuario escribe en la entrada estándar y añadirlo a una cadena de texto (sin
sobrescribir su contenido), por lo que pasamos esa cadena como argumento. El
argumento de cadena debe ser mutable para que el método pueda cambiar el
contenido de la cadena.

El `&` indica que este argumento es una _referencia_ (*reference*), que te
permite hacer que varias partes de tu código accedan a un mismo dato sin
necesidad de copiarlo varias veces en la memoria. Las referencias son una
característica compleja, y una de las principales ventajas de Rust es lo seguras
y fáciles de usar que resultan. No necesitas conocer muchos de esos detalles
para terminar este programa. Por ahora, basta con que sepas que, al igual que
las variables, las referencias son inmutables de forma predeterminada. Por lo
tanto, debes escribir `&mut guess` en lugar de `&guess` para hacerla mutable.
(El capítulo 4 explicará las referencias con más detalle.)

<!-- Old headings. Do not remove or links may break. -->

<a id="handling-potential-failure-with-the-result-type"></a>

### Manejar posibles fallos con `Result` {#handling-potential-failure-with-result}

Seguimos trabajando en esta línea de código. Ahora hablamos de una tercera línea
de texto, pero ten en cuenta que sigue formando parte de una única línea lógica
de código. La siguiente parte es este método:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:expect}}
```

Podríamos haber escrito este código así:

```rust,ignore
io::stdin().read_line(&mut guess).expect("Failed to read line");
```

Sin embargo, una línea larga es difícil de leer, así que es mejor dividirla. A
menudo conviene introducir un salto de línea y otros espacios en blanco para
separar las líneas largas cuando llamas a un método con la sintaxis
`.method_name()`. Ahora veamos qué hace esta línea.

Como mencionamos antes, `read_line` coloca lo que el usuario introduce en la
cadena de texto que le pasamos, pero también devuelve un valor `Result`.
[`Result`][result]<!-- ignore --> es una [_enumeración_][enums]<!-- ignore -->, a
menudo llamada _enum_, que es un tipo que puede estar en uno de varios estados
posibles. Llamamos a cada estado posible una _variante_.

El [capítulo 6][enums]<!-- ignore --> tratará las enumeraciones con más detalle.
El propósito de estos tipos `Result` es codificar información sobre el manejo de
errores.

Las variantes de `Result` son `Ok` y `Err`. La variante `Ok` indica que la
operación se realizó correctamente y contiene el valor que se generó con éxito.
La variante `Err` significa que la operación falló y contiene información sobre
cómo o por qué falló.

Los valores del tipo `Result`, como los valores de cualquier tipo, tienen
métodos definidos. Una instancia de `Result` tiene un [método
`expect`][expect]<!-- ignore --> que puedes llamar. Si esta instancia de `Result`
es un valor `Err`, `expect` hará que el programa se bloquee y muestre el mensaje
que pasaste como argumento a `expect`. Si el método `read_line` devuelve un
`Err`, lo más probable es que se deba a un error procedente del sistema operativo
subyacente. Si esta instancia de `Result` es un valor `Ok`, `expect` tomará el
valor de retorno que contiene `Ok` y te lo devolverá para que puedas usarlo. En
este caso, ese valor es el número de bytes de la entrada del usuario.

Si no llamas a `expect`, el programa compilará, pero recibirás una advertencia:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-02-without-expect/output.txt}}
```

Rust advierte que no has usado el valor `Result` devuelto por `read_line`, lo
que indica que el programa no ha manejado un posible error.

La forma correcta de suprimir la advertencia es escribir realmente código de
manejo de errores, pero en nuestro caso solo queremos que el programa se bloquee
cuando ocurra un problema, así que podemos usar `expect`. Aprenderás a
recuperarte de los errores en el [capítulo 9][recover]<!-- ignore -->.

### Imprimir valores con marcadores de posición de `println!` {#printing-values-with-println-placeholders}

Aparte de la llave de cierre, solo queda una línea por analizar en el código que
llevamos hasta ahora:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print_guess}}
```

Esta línea imprime la cadena de texto que ahora contiene la entrada del usuario.
El conjunto de llaves `{}` es un marcador de posición: piensa en `{}` como unas
pequeñas pinzas de cangrejo que sujetan un valor en su sitio. Al imprimir el
valor de una variable, el nombre de la variable puede ir dentro de las llaves. Al
imprimir el resultado de evaluar una expresión, coloca llaves vacías en la
cadena de formato y, a continuación, escribe una lista de expresiones separadas
por comas para imprimir en cada marcador de posición de llaves vacío, en el
mismo orden. Imprimir una variable y el resultado de una expresión en una sola
llamada a `println!` se vería así:

```rust
let x = 5;
let y = 10;

println!("x = {x} and y + 2 = {}", y + 2);
```

Este código imprimiría `x = 5 and y + 2 = 12`.

### Probar la primera parte {#testing-the-first-part}

Probemos la primera parte del juego de adivinanzas. Ejecútala con `cargo run`:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-01/
cargo clean
cargo run
input 6 -->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 6.44s
     Running `target/debug/guessing_game`
Guess the number!
Please input your guess.
6
You guessed: 6
```

En este punto, la primera parte del juego está terminada: obtenemos la entrada
del teclado y luego la imprimimos.

## Generar un número secreto {#generating-a-secret-number}

A continuación, necesitamos generar un número secreto que el usuario intentará
adivinar. El número secreto debe ser diferente cada vez para que resulte divertido
jugarlo más de una vez. Usaremos un número aleatorio entre 1 y 100
para que el juego no sea demasiado difícil. Rust aún no incluye la funcionalidad
de números aleatorios en su biblioteca estándar. Sin embargo, el equipo de Rust
sí proporciona un [crate `rand`][randcrate] con dicha funcionalidad.

<!-- Old headings. Do not remove or links may break. -->
<a id="using-a-crate-to-get-more-functionality"></a>

### Aumentar la funcionalidad con un crate {#increasing-functionality-with-a-crate}

Recuerda que un crate es una colección de archivos de código fuente Rust. El
proyecto que hemos estado construyendo es un crate binario, es decir, un
ejecutable. El crate `rand` es un crate de biblioteca, que contiene código
destinado a usarse en otros programas y que no puede ejecutarse por sí solo.

La coordinación de crates externos es donde Cargo realmente brilla. Antes de que
podamos escribir código que use `rand`, debemos modificar el archivo _Cargo.toml_
para incluir el crate `rand` como dependencia. Abre ese archivo ahora y añade la
siguiente línea al final, debajo del encabezado de sección `[dependencies]` que
Cargo creó para ti. Asegúrate de especificar `rand` exactamente como lo hacemos
aquí, con este número de versión, o puede que los ejemplos de código de este
tutorial no funcionen:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

<span class="filename">Archivo: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:8:}}
```

En el archivo _Cargo.toml_, todo lo que sigue a un encabezado forma parte de esa
sección, que continúa hasta que empieza otra. En `[dependencies]`, le dices a
Cargo de qué crates externos depende tu proyecto y qué versiones de esos crates
necesitas. En este caso, especificamos el crate `rand` con el especificador de
versión semántica `0.10.1`. Cargo entiende el [versionado
semántico][semver]<!-- ignore --> (a veces llamado _SemVer_), que es un estándar
para escribir números de versión. El especificador `0.10.1` es en realidad una
forma abreviada de `^0.10.1`, que significa cualquier versión que sea al menos
0.10.1 pero inferior a 0.11.0.

Cargo considera que estas versiones tienen API públicas compatibles con la
versión 0.10.1, y esta especificación garantiza que obtendrás la última versión
de parche que siga compilando con el código de este capítulo. No se garantiza
que las versiones 0.11.0 o superiores tengan la misma API que la que usan los
siguientes ejemplos.

Ahora, sin cambiar nada del código, compilemos el proyecto, como se muestra en
el listado 2-2.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
rm Cargo.lock
cargo clean
cargo build -->

<Listing number="2-2" caption="La salida de ejecutar `cargo build` después de añadir el crate `rand` como dependencia">

```console
$ cargo build
    Updating crates.io index
     Locking 8 packages to latest Rust 1.96.0 compatible versions
  Downloaded rand_core v0.10.1
  Downloaded chacha20 v0.10.1
  Downloaded rand v0.10.1
  Downloaded 3 crates (162.9KiB) in 0.59s
   Compiling libc v0.2.186
   Compiling rand_core v0.10.1
   Compiling getrandom v0.4.3
   Compiling cfg-if v1.0.4
   Compiling chacha20 v0.10.1
   Compiling rand v0.10.1
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.03s
```

</Listing>

Es posible que veas números de versión diferentes (¡pero todos serán
compatibles con el código gracias a SemVer!) y líneas distintas (según el
sistema operativo), y puede que las líneas aparezcan en otro orden.

Cuando incluimos una dependencia externa, Cargo obtiene del _registro_
(*registry*) las últimas versiones de todo lo que esa dependencia necesita; el
registro es una copia de los datos de [Crates.io][cratesio]. En Crates.io, las
personas del ecosistema de Rust publican sus proyectos Rust de código abierto
para que otras personas los usen.

Después de actualizar el registro, Cargo comprueba la sección `[dependencies]` y
descarga los crates enumerados que aún no estén descargados. En este caso, aunque
solo enumeramos `rand` como dependencia, Cargo también se llevó otros crates de
los que `rand` depende para funcionar. Después de descargar los crates, Rust los
compila y luego compila el proyecto con las dependencias disponibles.

Si ejecutas `cargo build` de nuevo inmediatamente sin hacer ningún cambio, no
obtendrás más salida que la línea `Finished`. Cargo sabe que ya ha descargado y
compilado las dependencias, y que no has cambiado nada de ellas en tu archivo
_Cargo.toml_. Cargo también sabe que no has cambiado nada de tu código, así que
tampoco lo recompila. Al no tener nada que hacer, simplemente termina.

Si abres el archivo _src/main.rs_, haces un cambio trivial y luego lo guardas y
compilas de nuevo, solo verás dos líneas de salida:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
touch src/main.rs
cargo build -->

```console
$ cargo build
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
```

Estas líneas muestran que Cargo solo actualiza la compilación con tu pequeño
cambio en el archivo _src/main.rs_. Tus dependencias no han cambiado, así que
Cargo sabe que puede reutilizar lo que ya ha descargado y compilado para ellas.

<!-- Old headings. Do not remove or links may break. -->
<a id="ensuring-reproducible-builds-with-the-cargo-lock-file"></a>

#### Garantizar compilaciones reproducibles {#ensuring-reproducible-builds}

Cargo tiene un mecanismo que garantiza que puedes reconstruir el mismo artefacto
cada vez que tú o cualquier otra persona compile tu código: Cargo usará solo las
versiones de las dependencias que especificaste hasta que indiques lo contrario.
Por ejemplo, supongamos que la semana que viene sale la versión 0.10.2 del crate
`rand`, y que esa versión contiene una corrección de errores importante, pero
también contiene una regresión que romperá tu código. Para gestionar esto, Rust
crea el archivo _Cargo.lock_ la primera vez que ejecutas `cargo build`, así que
ahora lo tenemos en el directorio _guessing_game_.

Cuando compilas un proyecto por primera vez, Cargo determina todas las versiones
de las dependencias que cumplen los criterios y luego las escribe en el archivo
_Cargo.lock_. Cuando compiles tu proyecto en el futuro, Cargo verá que el archivo
_Cargo.lock_ existe y usará las versiones especificadas allí en lugar de volver a
hacer todo el trabajo de determinar las versiones. Esto te permite tener una
compilación reproducible de forma automática. En otras palabras, tu proyecto se
mantendrá en 0.10.1 hasta que actualices explícitamente, gracias al archivo
_Cargo.lock_. Como el archivo _Cargo.lock_ es importante para las compilaciones
reproducibles, a menudo se incluye en el control de versiones junto con el resto
del código de tu proyecto.

#### Actualizar un crate para obtener una versión nueva {#updating-a-crate-to-get-a-new-version}

Cuando _sí_ quieres actualizar un crate, Cargo proporciona el comando `update`,
que ignorará el archivo _Cargo.lock_ y determinará todas las últimas versiones
que cumplan tus especificaciones en _Cargo.toml_. Cargo escribirá entonces esas
versiones en el archivo _Cargo.lock_. De lo contrario, de forma predeterminada,
Cargo solo buscará versiones superiores a 0.10.1 e inferiores a 0.11.0. Si el
crate `rand` ha publicado las dos versiones nuevas 0.10.2 y 0.999.0, verías lo
siguiente si ejecutaras `cargo update`:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
cargo update
assuming there is a new version of rand; otherwise use another update
as a guide to creating the hypothetical output shown here -->

```console
$ cargo update
    Updating crates.io index
     Locking 1 package to latest Rust 1.96.0 compatible version
    Updating rand v0.10.1 -> v0.10.2 (available: v0.999.0)
```

Cargo ignora la versión 0.999.0. En este punto, también notarías un cambio en tu
archivo _Cargo.lock_ que indica que la versión del crate `rand` que usas ahora es
0.10.2. Para usar `rand` versión 0.999.0 o cualquier versión de la serie
0.999._x_, tendrías que actualizar el archivo _Cargo.toml_ para que se viera así
(no hagas realmente este cambio, porque los siguientes ejemplos suponen que usas
`rand` 0.10):

```toml
[dependencies]
rand = "0.999.0"
```

La próxima vez que ejecutes `cargo build`, Cargo actualizará el registro de
crates disponibles y volverá a evaluar tus requisitos de `rand` según la versión
nueva que hayas especificado.

Hay mucho más que decir sobre [Cargo][doccargo]<!-- ignore --> y [su
ecosistema][doccratesio]<!-- ignore -->, algo que trataremos en el capítulo 14,
pero por ahora eso es todo lo que necesitas saber. Cargo facilita mucho la
reutilización de bibliotecas, de modo que los Rustaceans pueden escribir
proyectos más pequeños que se ensamblan a partir de varios paquetes.

### Generar un número aleatorio {#generating-a-random-number}

Empecemos a usar `rand` para generar un número que adivinar. El siguiente paso
es actualizar _src/main.rs_, como se muestra en el listado 2-3.

<Listing number="2-3" file-name="src/main.rs" caption="Añadir código para generar un número aleatorio">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:all}}
```

</Listing>

Primero, añadimos la línea `use rand::prelude::*;`. El módulo `prelude` contiene
las partes más usadas del crate `rand`, y `use` hace que esos elementos estén
disponibles en el ámbito de nuestro programa.

A continuación, añadimos dos líneas en el medio. En la primera, llamamos a la
función `rand::rng`, que nos proporciona el generador de números aleatorios
concreto que vamos a usar: uno local al hilo de ejecución actual y con una
semilla proporcionada por el sistema operativo. Luego llamamos al método
`random_range` sobre el generador de números aleatorios. Este método está
definido por el trait `RngExt`, que forma parte del módulo `rand::prelude` que
trajimos al ámbito con la sentencia `use rand::prelude::*;`. El método
`random_range` recibe una expresión de rango como argumento y genera un número
aleatorio dentro de ese rango. El tipo de expresión de rango que usamos aquí
tiene la forma `start..=end` e incluye los límites inferior y superior, así que
debemos especificar `1..=100` para solicitar un número entre 1 y 100.

> Nota: No sabrás de antemano qué debes traer al ámbito ni qué métodos y
> funciones llamar de un crate, así que cada crate tiene documentación con
> instrucciones para usarlo. Otra característica útil de Cargo es que ejecutar el
> comando `cargo doc --open` generará localmente la documentación proporcionada
> por todas tus dependencias y la abrirá en tu navegador. Si te interesa otra
> funcionalidad del crate `rand`, por ejemplo, ejecuta `cargo doc --open` y haz
> clic en `rand` en la barra lateral de la izquierda.

La segunda línea nueva imprime el número secreto. Esto es útil mientras
desarrollamos el programa para poder probarlo, pero la eliminaremos de la versión
final. ¡No tiene mucha gracia como juego si el programa imprime la respuesta en
cuanto empieza!

Prueba a ejecutar el programa varias veces:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-03/
cargo run
4
cargo run
5
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

Deberías obtener números aleatorios diferentes, y todos ellos deberían estar
entre 1 y 100. Si recibes advertencias, puedes ignorarlas sin problema. Si
recibes errores, comprueba que tienes `rand = "0.10.1"` en tu *Cargo.toml*, ya
que las versiones futuras de `rand` pueden tener una API diferente; no obstante,
cualquier versión de la serie `0.10` debería funcionar con el código de este
capítulo.

## Comparación del intento con el número secreto {#comparing-the-guess-to-the-secret-number}

Ahora que tenemos la entrada del usuario y un número aleatorio, podemos
compararlos. Ese paso se muestra en el listado 2-4. Ten en cuenta que este
código aún no compilará, como explicaremos.

<Listing number="2-4" file-name="src/main.rs" caption="Manejar los posibles valores de retorno de comparar dos números">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-04/src/main.rs:here}}
```

</Listing>

Primero, añadimos otra sentencia `use`, que trae al ámbito, desde la biblioteca
estándar, un tipo llamado `std::cmp::Ordering`. El tipo `Ordering` es otra
enumeración y tiene las variantes `Less`, `Greater` y `Equal`. Estos son los tres
resultados posibles cuando comparas dos valores.

Luego añadimos cinco líneas nuevas al final que usan el tipo `Ordering`. El
método `cmp` compara dos valores y se puede llamar sobre cualquier cosa que se
pueda comparar. Recibe una referencia a aquello con lo que quieras comparar:
aquí, compara `guess` con `secret_number`. Después, devuelve una variante de la
enumeración `Ordering` que trajimos al ámbito con la sentencia `use`. Usamos una
expresión [`match`][match]<!-- ignore --> para decidir qué hacer a continuación
según la variante de `Ordering` que devolvió la llamada a `cmp` con los valores
de `guess` y `secret_number`.

Una expresión `match` se compone de _ramas_. Una rama consta de un _patrón_ con
el que comparar y el código que debe ejecutarse si el valor dado a `match` encaja
con el patrón de esa rama. Rust toma el valor dado a `match` y revisa el patrón
de cada rama en orden. Los patrones y la construcción `match` son características
potentes de Rust: te permiten expresar diversas situaciones que tu código podría
encontrar y garantizan que las manejes todas. Estas características se tratarán
en detalle en el capítulo 6 y el capítulo 19, respectivamente.

Veamos un ejemplo con la expresión `match` que usamos aquí. Supongamos que el
usuario ha introducido 50 como intento y que el número secreto generado
aleatoriamente esta vez es 38.

Cuando el código compara 50 con 38, el método `cmp` devolverá
`Ordering::Greater` porque 50 es mayor que 38. La expresión `match` recibe el
valor `Ordering::Greater` y empieza a comprobar el patrón de cada rama. Mira el
patrón de la primera rama, `Ordering::Less`, y ve que el valor
`Ordering::Greater` no coincide con `Ordering::Less`, así que ignora el código de
esa rama y pasa a la siguiente. El patrón de la siguiente rama es
`Ordering::Greater`, que _sí_ coincide con `Ordering::Greater`. El código
asociado de esa rama se ejecutará e imprimirá `Too big!` en la pantalla. La
expresión `match` termina después de la primera coincidencia, así que en este
escenario no mirará la última rama.

Sin embargo, el código del listado 2-4 aún no compilará. Probémoslo:

<!--
The error numbers in this output should be that of the code **WITHOUT** the
anchor or snip comments
-->

```console
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-04/output.txt}}
```

El núcleo del error indica que hay _tipos incompatibles_. Rust tiene un sistema
de tipos fuerte y estático. Sin embargo, también tiene inferencia de tipos.
Cuando escribimos `let mut guess = String::new()`, Rust pudo inferir que `guess`
debía ser un `String` y no nos obligó a escribir el tipo. `secret_number`, en
cambio, es un tipo numérico. Algunos tipos numéricos de Rust pueden tener un
valor entre 1 y 100: `i32`, un número de 32 bits; `u32`, un número sin signo de
32 bits; `i64`, un número de 64 bits; y otros. A menos que se especifique lo
contrario, Rust usa `i32` de forma predeterminada, que es el tipo de
`secret_number` a menos que añadas información de tipo en otro lugar que haga que
Rust infiera un tipo numérico diferente. La razón del error es que Rust no puede
comparar una cadena de texto con un tipo numérico.

En última instancia, queremos convertir el `String` que el programa lee como
entrada en un tipo numérico para poder compararlo numéricamente con el número
secreto. Lo hacemos añadiendo esta línea al cuerpo de la función `main`:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/src/main.rs:here}}
```

La línea es:

```rust,ignore
let guess: u32 = guess.trim().parse().expect("Please type a number!");
```

Creamos una variable llamada `guess`. Pero espera, ¿el programa no tiene ya una
variable llamada `guess`? Sí, la tiene, pero Rust nos permite, de forma muy útil,
sombrear el valor anterior de `guess` con uno nuevo. El _sombreado_
(*shadowing*) nos permite reutilizar el nombre de la variable `guess` en lugar
de obligarnos a crear dos variables únicas, como `guess_str` y `guess`, por
ejemplo. Trataremos esto con más detalle en el [capítulo
3][shadowing]<!-- ignore -->, pero por ahora basta con saber que esta
característica se usa a menudo cuando quieres convertir un valor de un tipo a
otro.

Vinculamos esta nueva variable a la expresión `guess.trim().parse()`. El `guess`
de la expresión se refiere a la variable `guess` original que contenía la entrada
como cadena de texto. El método `trim` de una instancia de `String` elimina los
espacios en blanco del principio y del final, algo que debemos hacer antes de
convertir la cadena en un `u32`, que solo puede contener datos numéricos. El
usuario debe pulsar <kbd>enter</kbd> para completar la lectura de `read_line` e
introducir su intento, lo que añade un carácter de nueva línea a la cadena. Por
ejemplo, si el usuario escribe <kbd>5</kbd> y pulsa <kbd>enter</kbd>, `guess` se
ve así: `5\n`. El `\n` representa un «salto de línea». (En Windows, pulsar
<kbd>enter</kbd> produce un retorno de carro y un salto de línea, `\r\n`.) El
método `trim` elimina `\n` o `\r\n`, de modo que solo queda `5`.

El [método `parse` de las cadenas de texto][parse]<!-- ignore --> convierte una
cadena en otro tipo. Aquí lo usamos para convertir una cadena en un número.
Debemos indicar a Rust el tipo numérico exacto que queremos usando `let guess:
u32`. Los dos puntos (`:`) después de `guess` indican a Rust que vamos a anotar
el tipo de la variable. Rust tiene varios tipos numéricos integrados; el `u32`
que aparece aquí es un entero sin signo de 32 bits. Es una buena opción
predeterminada para un número positivo pequeño. Aprenderás sobre otros tipos
numéricos en el [capítulo 3][integers]<!-- ignore -->.

Además, la anotación `u32` de este programa de ejemplo y la comparación con
`secret_number` hacen que Rust infiera que `secret_number` también debe ser un
`u32`. Así, ahora la comparación será entre dos valores del mismo tipo.

El método `parse` solo funcionará con caracteres que puedan convertirse
lógicamente en números, por lo que puede provocar errores fácilmente. Si, por
ejemplo, la cadena contuviera `A👍%`, no habría forma de convertirla en un
número. Como puede fallar, el método `parse` devuelve un tipo `Result`, igual que
hace el método `read_line` (analizado antes en [«Manejar posibles fallos con
`Result`»](#handling-potential-failure-with-result)<!-- ignore -->). Trataremos
este `Result` de la misma manera usando de nuevo el método `expect`. Si `parse`
devuelve una variante `Err` de `Result` porque no pudo crear un número a partir
de la cadena, la llamada a `expect` hará que el juego se bloquee e imprimirá el
mensaje que le damos. Si `parse` puede convertir la cadena en un número
correctamente, devolverá la variante `Ok` de `Result`, y `expect` devolverá el
número que queremos a partir del valor `Ok`.

Ejecutemos ahora el programa:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/
touch src/main.rs
cargo run
  76
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.26s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 58
Please input your guess.
  76
You guessed: 76
Too big!
```

¡Bien! Aunque se añadieron espacios antes del intento, el programa aun así
dedujo que el usuario había introducido 76. Ejecuta el programa varias veces para
comprobar el comportamiento con distintos tipos de entrada: acierta el número,
introduce un número demasiado alto e introduce uno demasiado bajo.

Ya tenemos funcionando la mayor parte del juego, pero el usuario solo puede hacer
un intento. ¡Cambiemos eso añadiendo un bucle!

## Permitir varios intentos con un bucle {#allowing-multiple-guesses-with-looping}

La palabra clave `loop` crea un bucle infinito. Añadiremos un bucle para dar a
los usuarios más oportunidades de adivinar el número:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-04-looping/src/main.rs:here}}
```

Como puedes ver, hemos movido a un bucle todo lo que hay desde el mensaje para
introducir el intento en adelante. Asegúrate de añadir otros cuatro espacios de
sangría a las líneas dentro del bucle y ejecuta el programa de nuevo. Ahora el
programa pedirá otro intento para siempre, lo que en realidad introduce un
problema nuevo. ¡Parece que el usuario no puede salir!

El usuario siempre puede interrumpir el programa con el atajo de teclado
<kbd>ctrl</kbd>-<kbd>C</kbd>. Pero hay otra forma de escapar de este monstruo
insaciable, como se mencionó al analizar `parse` en [«Comparación del intento
con el número secreto»](#comparing-the-guess-to-the-secret-number)<!-- ignore -->:
si el usuario introduce una respuesta que no sea un número, el programa se
bloqueará. Podemos aprovechar eso para permitir que el usuario salga, como se
muestra aquí:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-04-looping/
touch src/main.rs
cargo run
(too small guess)
(too big guess)
(correct guess)
quit
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.23s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 59
Please input your guess.
45
You guessed: 45
Too small!
Please input your guess.
60
You guessed: 60
Too big!
Please input your guess.
59
You guessed: 59
You win!
Please input your guess.
quit

thread 'main' (6694925) panicked at src/main.rs:28:47:
Please type a number!: ParseIntError { kind: InvalidDigit }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Escribir `quit` hará que se salga del juego, pero, como notarás, también lo hará
cualquier otra entrada que no sea un número. Esto no es precisamente lo ideal;
queremos que el juego también se detenga cuando se acierte el número correcto.

### Salir después de un intento correcto {#quitting-after-a-correct-guess}

Programemos el juego para que se cierre cuando el usuario gane añadiendo una
sentencia `break`:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-05-quitting/src/main.rs:here}}
```

Añadir la línea `break` después de `You win!` hace que el programa salga del
bucle cuando el usuario acierta el número secreto correctamente. Salir del bucle
también significa salir del programa, porque el bucle es la última parte de
`main`.

### Manejar entradas no válidas {#handling-invalid-input}

Para refinar aún más el comportamiento del juego, en lugar de bloquear el
programa cuando el usuario introduce algo que no es un número, hagamos que el
juego ignore las entradas no numéricas para que el usuario pueda seguir
adivinando. Podemos hacerlo modificando la línea en la que `guess` se convierte
de `String` a `u32`, como se muestra en el listado 2-5.

<Listing number="2-5" file-name="src/main.rs" caption="Ignorar un intento que no es un número y pedir otro intento en lugar de bloquear el programa">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:here}}
```

</Listing>

Pasamos de una llamada a `expect` a una expresión `match` para dejar de bloquear
el programa ante un error y empezar a manejarlo. Recuerda que `parse` devuelve un
tipo `Result`, y `Result` es una enumeración que tiene las variantes `Ok` y
`Err`. Aquí usamos una expresión `match`, igual que hicimos con el resultado
`Ordering` del método `cmp`.

Si `parse` logra convertir la cadena en un número, devolverá un valor `Ok` que
contiene el número resultante. Ese valor `Ok` coincidirá con el patrón de la
primera rama, y la expresión `match` simplemente devolverá el valor `num` que
`parse` produjo y colocó dentro del valor `Ok`. Ese número terminará justo donde
queremos, en la nueva variable `guess` que estamos creando.

Si `parse` _no_ logra convertir la cadena en un número, devolverá un valor `Err`
que contiene más información sobre el error. El valor `Err` no coincide con el
patrón `Ok(num)` de la primera rama de `match`, pero sí coincide con el patrón
`Err(_)` de la segunda rama. El guion bajo, `_`, es un valor comodín; en este
ejemplo, decimos que queremos hacer coincidir todos los valores `Err`, sin
importar la información que contengan. Así, el programa ejecutará el código de la
segunda rama, `continue`, que le indica que pase a la siguiente iteración del
`loop` y pida otro intento. En efecto, el programa ignora todos los errores que
`parse` pueda encontrar.

Ahora todo en el programa debería funcionar como se espera. Probémoslo:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-05/
cargo run
(too small guess)
(too big guess)
foo
(correct guess)
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 61
Please input your guess.
10
You guessed: 10
Too small!
Please input your guess.
99
You guessed: 99
Too big!
Please input your guess.
foo
Please input your guess.
61
You guessed: 61
You win!
```

¡Excelente! Con un pequeño ajuste final, terminaremos el juego de
adivinanzas. Recuerda que el programa sigue imprimiendo el número secreto. Eso
funcionaba bien para las pruebas, pero arruina el juego. Eliminemos el `println!`
que imprime el número secreto. El listado 2-6 muestra el código final.

<Listing number="2-6" file-name="src/main.rs" caption="Código completo del juego de adivinanzas">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-06/src/main.rs}}
```

</Listing>

En este punto, has construido con éxito el juego de adivinanzas. ¡Felicidades!

## Resumen {#summary}

Este proyecto fue una forma práctica de presentarte muchos conceptos nuevos de
Rust: `let`, `match`, funciones, el uso de crates externos y más. En los próximos
capítulos, aprenderás sobre estos conceptos con más detalle. El capítulo 3 cubre
conceptos que tienen la mayoría de los lenguajes de programación, como variables,
tipos de datos y funciones, y muestra cómo usarlos en Rust. El capítulo 4 explora
la propiedad (*ownership*), una característica que hace que Rust sea diferente de
otros lenguajes. El capítulo 5 aborda las estructuras y la sintaxis de métodos,
y el capítulo 6 explica cómo funcionan las enumeraciones.

[prelude]: ../std/prelude/index.html
[variables-and-mutability]: ch03-01-variables-and-mutability.html#variables-and-mutability
[comments]: ch03-04-comments.html
[string]: ../std/string/struct.String.html
[iostdin]: ../std/io/struct.Stdin.html
[read_line]: ../std/io/struct.Stdin.html#method.read_line
[result]: ../std/result/enum.Result.html
[enums]: ch06-00-enums.html
[expect]: ../std/result/enum.Result.html#method.expect
[recover]: ch09-02-recoverable-errors-with-result.html
[randcrate]: https://crates.io/crates/rand
[semver]: http://semver.org
[cratesio]: https://crates.io/
[doccargo]: https://doc.rust-lang.org/cargo/
[doccratesio]: https://doc.rust-lang.org/cargo/reference/publishing.html
[match]: ch06-02-match.html
[shadowing]: ch03-01-variables-and-mutability.html#shadowing
[parse]: ../std/primitive.str.html#method.parse
[integers]: ch03-02-data-types.html#integer-types
