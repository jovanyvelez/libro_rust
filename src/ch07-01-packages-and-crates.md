## Paquetes y crates {#packages-and-crates}

Las primeras partes del sistema de módulos que veremos son los paquetes y los
crates.

Un _crate_ es la menor cantidad de código que el compilador de Rust considera a
la vez. Aunque ejecutes `rustc` en lugar de `cargo` y le pases un único archivo
de código fuente (como hicimos en [«Fundamentos de un programa
Rust»][basics]<!-- ignore --> del capítulo 1), el compilador considera que ese
archivo es un crate. Los crates pueden contener módulos, y los módulos pueden
estar definidos en otros archivos que se compilan con el crate, como veremos en
las próximas secciones.

Un crate puede adoptar una de dos formas: un crate binario o un crate de
biblioteca. Los _crates binarios_ son programas que puedes compilar a un
ejecutable y ejecutar, como un programa de línea de comandos o un servidor. Cada
uno debe tener una función llamada `main` que defina qué ocurre cuando se
ejecuta. Todos los crates que hemos creado hasta ahora han sido crates binarios.

Los _crates de biblioteca_ no tienen una función `main` y no se compilan a un
ejecutable. En su lugar, definen funcionalidad destinada a compartirse con
varios proyectos. Por ejemplo, el crate `rand` que usamos en el [capítulo
2][rand]<!-- ignore --> proporciona funcionalidad que genera números aleatorios.
La mayoría de las veces, cuando los Rustaceans dicen «crate», se refieren a un
crate de biblioteca, y usan «crate» de forma intercambiable con el concepto
general de «biblioteca» en programación.

La _raíz del crate_ es un archivo de código fuente desde el que el compilador de
Rust comienza y que constituye el módulo raíz de tu crate (explicaremos los
módulos en profundidad en [«Controlar el ámbito y la privacidad con
módulos»][modules]<!-- ignore -->).

Un _paquete_ es una agrupación de uno o más crates que proporciona un conjunto
de funcionalidades. Un paquete contiene un archivo _Cargo.toml_ que describe
cómo compilar esos crates. Cargo es en realidad un paquete que contiene el crate
binario de la herramienta de línea de comandos que has estado usando para
compilar tu código. El paquete Cargo también contiene un crate de biblioteca del
que depende el crate binario. Otros proyectos pueden depender del crate de
biblioteca de Cargo para usar la misma lógica que usa la herramienta de línea de
comandos de Cargo.

Un paquete puede contener tantos crates binarios como quieras, pero como máximo
un solo crate de biblioteca. Un paquete debe contener al menos un crate, ya sea
un crate de biblioteca o uno binario.

Veamos qué ocurre cuando creamos un paquete. Primero, introducimos el comando
`cargo new my-project`:

```console
$ cargo new my-project
     Created binary (application) `my-project` package
$ ls my-project
Cargo.toml
src
$ ls my-project/src
main.rs
```

Después de ejecutar `cargo new my-project`, usamos `ls` para ver qué crea Cargo.
En el directorio _my-project_ hay un archivo _Cargo.toml_, que nos da un
paquete. También hay un directorio _src_ que contiene _main.rs_. Abre
_Cargo.toml_ en tu editor de texto y observa que no se menciona _src/main.rs_.
Cargo sigue la convención de que _src/main.rs_ es la raíz de un crate binario
con el mismo nombre que el paquete. Del mismo modo, Cargo sabe que, si el
directorio del paquete contiene _src/lib.rs_, el paquete contiene un crate de
biblioteca con el mismo nombre que el paquete, y que _src/lib.rs_ es la raíz de
ese crate. Cargo pasa los archivos raíz del crate a `rustc` para compilar la
biblioteca o el binario.

Aquí tenemos un paquete que solo contiene _src/main.rs_, lo que significa que
solo contiene un crate binario llamado `my-project`. Si un paquete contiene
_src/main.rs_ y _src/lib.rs_, tiene dos crates: uno binario y otro de
biblioteca, ambos con el mismo nombre que el paquete. Un paquete puede tener
varios crates binarios si colocas archivos en el directorio _src/bin_: cada
archivo será un crate binario independiente.

[basics]: ch01-02-hello-world.html#rust-program-basics
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
