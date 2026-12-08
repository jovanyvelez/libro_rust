## Espacios de trabajo de Cargo {#cargo-workspaces}

En el capítulo 12, creamos un paquete que incluía un crate binario y un crate de
biblioteca. A medida que tu proyecto se desarrolla, puede que descubras que el
crate de biblioteca sigue haciéndose más grande y que quieres dividir aún más tu
paquete en varios crates de biblioteca. Cargo ofrece una característica llamada
_espacios de trabajo_ (*workspaces*) que puede ayudarte a gestionar varios
paquetes relacionados que se desarrollan de forma conjunta.

### Crear un espacio de trabajo {#creating-a-workspace}

Un _espacio de trabajo_ es un conjunto de paquetes que comparten el mismo
_Cargo.lock_ y el mismo directorio de salida. Vamos a crear un proyecto con un
espacio de trabajo; usaremos código muy simple para poder centrarnos en la
estructura del espacio de trabajo. Hay varias formas de estructurar un espacio
de trabajo, así que mostraremos solo una forma habitual. Tendremos un
espacio de trabajo que contendrá un binario y dos bibliotecas. El binario, que
proporcionará la funcionalidad principal, dependerá de las dos bibliotecas. Una
biblioteca proporcionará una función `add_one` y la otra, una función `add_two`.
Estos tres crates formarán parte del mismo espacio de trabajo. Empezaremos
creando un nuevo directorio para el espacio de trabajo:

```console
$ mkdir add
$ cd add
```

A continuación, en el directorio _add_, creamos el archivo _Cargo.toml_ que
configurará todo el espacio de trabajo. Este archivo no tendrá una sección
`[package]`. En su lugar, comenzará con una sección `[workspace]` que nos
permitirá añadir miembros al espacio de trabajo. Además, nos aseguramos de usar
la versión más reciente y avanzada del algoritmo de resolución de dependencias
de Cargo en nuestro espacio de trabajo, estableciendo el valor de `resolver` en
`"3"`:

<span class="filename">Archivo: Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-01-workspace/add/Cargo.toml}}
```

A continuación, crearemos el crate binario `adder` ejecutando `cargo new` dentro
del directorio _add_:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/output-only-01-adder-crate/add
remove `members = ["adder"]` from Cargo.toml
rm -rf adder
cargo new adder
copy output below
-->

```console
$ cargo new adder
     Created binary (application) `adder` package
      Adding `adder` as member of workspace at `file:///projects/add`
```

Ejecutar `cargo new` dentro de un espacio de trabajo también añade
automáticamente el paquete recién creado a la clave `members` de la definición
`[workspace]` del archivo _Cargo.toml_ del espacio de trabajo, así:

```toml
{{#include ../listings/ch14-more-about-cargo/output-only-01-adder-crate/add/Cargo.toml}}
```

En este punto, podemos compilar el espacio de trabajo ejecutando `cargo build`.
Los archivos de tu directorio _add_ deberían tener este aspecto:

```text
├── Cargo.lock
├── Cargo.toml
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

El espacio de trabajo tiene un único directorio _target_ en el nivel superior,
en el que se colocarán los artefactos compilados; el paquete `adder` no tiene su
propio directorio _target_. Incluso si ejecutáramos `cargo build` desde dentro
del directorio _adder_, los artefactos compilados seguirían terminando en
_add/target_ en lugar de en _add/adder/target_. Cargo estructura así el
directorio _target_ de un espacio de trabajo porque los crates de un espacio de
trabajo están pensados para depender unos de otros. Si cada crate tuviera su
propio directorio _target_, cada crate tendría que recompilar todos los demás
crates del espacio de trabajo para colocar los artefactos en su propio
directorio _target_. Al compartir un único directorio _target_, los crates
pueden evitar recompilaciones innecesarias.

### Crear el segundo paquete en el espacio de trabajo {#creating-the-second-package-in-the-workspace}

A continuación, vamos a crear otro paquete miembro del espacio de trabajo y lo
llamaremos `add_one`. Genera un nuevo crate de biblioteca llamado `add_one`:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/output-only-02-add-one/add
remove `"add_one"` from `members` list in Cargo.toml
rm -rf add_one
cargo new add_one --lib
copy output below
-->

```console
$ cargo new add_one --lib
     Created library `add_one` package
      Adding `add_one` as member of workspace at `file:///projects/add`
```

El archivo _Cargo.toml_ de nivel superior incluirá ahora la ruta _add_one_ en la
lista `members`:

<span class="filename">Archivo: Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/Cargo.toml}}
```

Tu directorio _add_ debería contener ahora estos directorios y archivos:

```text
├── Cargo.lock
├── Cargo.toml
├── add_one
│   ├── Cargo.toml
│   └── src
│       └── lib.rs
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

En el archivo _add_one/src/lib.rs_, vamos a añadir una función `add_one`:

<span class="filename">Archivo: add_one/src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/add_one/src/lib.rs}}
```

Ahora podemos hacer que el paquete `adder`, que contiene nuestro binario,
dependa del paquete `add_one`, que contiene nuestra biblioteca. Primero,
tendremos que añadir a _adder/Cargo.toml_ una dependencia de ruta hacia
`add_one`.

<span class="filename">Archivo: adder/Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/adder/Cargo.toml:6:7}}
```

Cargo no da por sentado que los crates de un espacio de trabajo vayan a depender
unos de otros, así que debemos ser explícitos sobre las relaciones de
dependencia.

A continuación, vamos a usar la función `add_one` (del crate `add_one`) en el
crate `adder`. Abre el archivo _adder/src/main.rs_ y cambia la función `main`
para que llame a la función `add_one`, como en el listado 14-7.

<Listing number="14-7" file-name="adder/src/main.rs" caption="Usar el crate de biblioteca `add_one` desde el crate `adder`">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-07/add/adder/src/main.rs}}
```

</Listing>

¡Compilemos el espacio de trabajo ejecutando `cargo build` en el directorio
_add_ de nivel superior!

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-07/add
cargo build
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo build
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.22s
```

Para ejecutar el crate binario desde el directorio _add_, podemos indicar qué
paquete del espacio de trabajo queremos ejecutar usando el argumento `-p` y el
nombre del paquete con `cargo run`:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-07/add
cargo run -p adder
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo run -p adder
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.00s
     Running `target/debug/adder`
Hello, world! 10 plus one is 11!
```

Esto ejecuta el código de _adder/src/main.rs_, que depende del crate `add_one`.

<!-- Old headings. Do not remove or links may break. -->

<a id="depending-on-an-external-package-in-a-workspace"></a>

### Depender de un paquete externo {#depending-on-an-external-package}

Ten en cuenta que el espacio de trabajo tiene un solo archivo _Cargo.lock_ en el
nivel superior, en lugar de tener un _Cargo.lock_ en el directorio de cada
crate. Esto garantiza que todos los crates usen la misma versión de todas las
dependencias. Si añadimos el paquete `rand` a los archivos _adder/Cargo.toml_ y
_add_one/Cargo.toml_, Cargo resolverá ambos a una sola versión de `rand` y lo
registrará en el único _Cargo.lock_. Hacer que todos los crates del espacio de
trabajo usen las mismas dependencias significa que los crates siempre serán
compatibles entre sí. Vamos a añadir el crate `rand` a la sección
`[dependencies]` del archivo _add_one/Cargo.toml_ para poder usar el crate
`rand` en el crate `add_one`:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch02-00-guessing-game-tutorial.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
-->

<span class="filename">Archivo: add_one/Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-03-workspace-with-external-dependency/add/add_one/Cargo.toml:6:7}}
```

Ahora podemos añadir `use rand;` al archivo _add_one/src/lib.rs_, y compilar
todo el espacio de trabajo ejecutando `cargo build` en el directorio _add_
incorporará y compilará el crate `rand`. Obtendremos una advertencia porque no
hacemos referencia al `rand` que trajimos al ámbito:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/no-listing-03-workspace-with-external-dependency/add
cargo build
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo build
    Updating crates.io index
  Downloaded rand v0.10.1
   --snip--
   Compiling rand v0.10.1
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
warning: unused import: `rand`
 --> add_one/src/lib.rs:1:5
  |
1 | use rand;
  |     ^^^^
  |
  = note: `#[warn(unused_imports)]` (part of `#[warn(unused)]`) on by default

warning: `add_one` (lib) generated 1 warning (run `cargo fix --lib -p add_one` to apply 1 suggestion)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.95s
```

El archivo _Cargo.lock_ de nivel superior contiene ahora información sobre la
dependencia de `add_one` respecto a `rand`. Sin embargo, aunque `rand` se use en
algún lugar del espacio de trabajo, no podemos usarlo en otros crates del
espacio de trabajo a menos que añadamos `rand` también a sus archivos
_Cargo.toml_. Por ejemplo, si añadimos `use rand;` al archivo _adder/src/main.rs_
del paquete `adder`, obtendremos un error:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/output-only-03-use-rand/add
cargo build
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo build
  --snip--
   Compiling adder v0.1.0 (file:///projects/add/adder)
error[E0432]: unresolved import `rand`
 --> adder/src/main.rs:2:5
  |
2 | use rand;
  |     ^^^^ no external crate `rand`
```

Para solucionarlo, edita el archivo _Cargo.toml_ del paquete `adder` e indica
que `rand` también es una dependencia de ese paquete. Compilar el paquete
`adder` añadirá `rand` a la lista de dependencias de `adder` en _Cargo.lock_,
pero no se descargará ninguna copia adicional de `rand`. Cargo se asegurará de
que todos los crates de todos los paquetes del espacio de trabajo que usen el
paquete `rand` utilicen la misma versión, siempre que especifiquen versiones
compatibles de `rand`, lo que nos ahorra espacio y garantiza que los crates del
espacio de trabajo sean compatibles entre sí.

Si los crates del espacio de trabajo especifican versiones incompatibles de la
misma dependencia, Cargo resolverá cada una de esas versiones, pero seguirá
intentando resolver el menor número de versiones posible.

### Añadir una prueba a un espacio de trabajo {#adding-a-test-to-a-workspace}

Como mejora adicional, vamos a añadir una prueba para la función
`add_one::add_one` dentro del crate `add_one`:

<span class="filename">Archivo: add_one/src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add/add_one/src/lib.rs}}
```

Ahora ejecuta `cargo test` en el directorio _add_ de nivel superior. Ejecutar
`cargo test` en un espacio de trabajo estructurado como este ejecutará las
pruebas de todos los crates del espacio de trabajo:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add
cargo test
copy output below; the output updating script doesn't handle subdirectories in
paths properly
-->

```console
$ cargo test
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 0.20s
     Running unittests src/lib.rs (target/debug/deps/add_one-93c49ee75dc46543)

running 1 test
test tests::it_works ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running unittests src/main.rs (target/debug/deps/adder-3a47283c568d2b6a)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests add_one

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

La primera sección de la salida muestra que la prueba `it_works` del crate
`add_one` pasó. La siguiente sección muestra que no se encontró ninguna prueba
en el crate `adder`, y la última sección muestra que no se encontró ninguna
prueba de documentación en el crate `add_one`.

También podemos ejecutar las pruebas de un crate concreto de un espacio de
trabajo desde el directorio de nivel superior usando la opción `-p` y
especificando el nombre del crate que queremos probar:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add
cargo test -p add_one
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo test -p add_one
    Finished `test` profile [unoptimized + debuginfo] target(s) in 0.00s
     Running unittests src/lib.rs (target/debug/deps/add_one-93c49ee75dc46543)

running 1 test
test tests::it_works ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests add_one

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

Esta salida muestra que `cargo test` solo ejecutó las pruebas del crate `add_one`
y no ejecutó las pruebas del crate `adder`.

Si publicas los crates del espacio de trabajo en
[crates.io](https://crates.io/)<!-- ignore -->, cada crate del espacio de trabajo
deberá publicarse por separado. Al igual que con `cargo test`, podemos publicar
un crate concreto de nuestro espacio de trabajo usando la opción `-p` y
especificando el nombre del crate que queremos publicar.

Como práctica adicional, ¡añade un crate `add_two` a este espacio de trabajo de
forma similar a como lo hicimos con el crate `add_one`!

A medida que tu proyecto crezca, considera usar un espacio de trabajo: te
permite trabajar con componentes más pequeños y fáciles de entender que con un
único bloque de código enorme. Además, mantener los crates en un espacio de
trabajo puede facilitar la coordinación entre ellos si suelen cambiar al mismo
tiempo.
