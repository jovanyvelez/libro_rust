## ¡Hola, Cargo! {#hello-cargo}

Cargo es el sistema de compilación y el gestor de paquetes de Rust. La mayoría de
los Rustaceans usan esta herramienta para gestionar sus proyectos Rust, porque
Cargo se encarga de muchas tareas por ti, como compilar tu código, descargar las
bibliotecas de las que depende tu código y compilar esas bibliotecas. (A las
bibliotecas que necesita tu código las llamamos _dependencias_).

Los programas Rust más sencillos, como el que hemos escrito hasta ahora, no
tienen dependencias. Si hubiéramos compilado el proyecto «Hello, world!» con
Cargo, solo habría usado la parte de Cargo que se encarga de compilar tu código.
A medida que escribas programas Rust más complejos, añadirás dependencias, y si
empiezas un proyecto usando Cargo, añadirlas será mucho más fácil.

Como la gran mayoría de los proyectos Rust usan Cargo, el resto de este libro
asume que tú también lo usas. Cargo viene instalado con Rust si usaste los
instaladores oficiales descritos en la sección [«Instalación»][installation]<!--
ignore -->. Si instalaste Rust por algún otro medio, comprueba si Cargo está
instalado introduciendo lo siguiente en tu terminal:

```console
$ cargo --version
```

Si ves un número de versión, ¡lo tienes! Si ves un error, como `command not
found`, consulta la documentación de tu método de instalación para determinar
cómo instalar Cargo por separado.

### Crear un proyecto con Cargo {#creating-a-project-with-cargo}

Vamos a crear un proyecto nuevo con Cargo y veamos en qué se diferencia de
nuestro proyecto original «Hello, world!». Vuelve a tu directorio _projects_ (o
donde hayas decidido guardar tu código). Después, en cualquier sistema
operativo, ejecuta lo siguiente:

```console
$ cargo new hello_cargo
$ cd hello_cargo
```

El primer comando crea un directorio y un proyecto nuevos llamados _hello_cargo_.
Hemos llamado a nuestro proyecto _hello_cargo_, y Cargo crea sus archivos en un
directorio con el mismo nombre.

Entra en el directorio _hello_cargo_ y lista los archivos. Verás que Cargo ha
generado dos archivos y un directorio: un archivo _Cargo.toml_ y un directorio
_src_ con un archivo _main.rs_ dentro.

También ha inicializado un repositorio Git nuevo junto con un archivo
_.gitignore_. No se generarán archivos de Git si ejecutas `cargo new` dentro de
un repositorio Git existente; puedes cambiar este comportamiento con
`cargo new --vcs=git`.

> Nota: Git es un sistema de control de versiones muy común. Puedes hacer que
> `cargo new` use otro sistema de control de versiones o ninguno con la opción
> `--vcs`. Ejecuta `cargo new --help` para ver las opciones disponibles.

Abre _Cargo.toml_ en el editor de texto que prefieras. Debería parecerse al
código del listado 1-2.

<Listing number="1-2" file-name="Cargo.toml" caption="Contenido de *Cargo.toml* generado por `cargo new`">

```toml
[package]
name = "hello_cargo"
version = "0.1.0"
edition = "2024"

[dependencies]
```

</Listing>

Este archivo está en el formato [_TOML_][toml]<!-- ignore --> (_Tom's Obvious,
Minimal Language_), que es el formato de configuración de Cargo.

La primera línea, `[package]`, es un encabezado de sección que indica que las
siguientes declaraciones configuran un paquete. A medida que añadamos más
información a este archivo, añadiremos otras secciones.

Las tres líneas siguientes establecen la información de configuración que Cargo
necesita para compilar tu programa: el nombre, la versión y la edición de Rust
que se debe usar. Hablaremos de la clave `edition` en el
[apéndice E][appendix-e]<!-- ignore -->.

La última línea, `[dependencies]`, es el inicio de una sección en la que puedes
enumerar las dependencias de tu proyecto. En Rust, los paquetes de código se
denominan _crates_. No necesitaremos otros crates para este proyecto, pero sí en
el primer proyecto del capítulo 2, así que usaremos esta sección de dependencias
entonces.

Ahora abre _src/main.rs_ y echa un vistazo:

<span class="filename">Archivo: src/main.rs</span>

```rust
fn main() {
    println!("Hello, world!");
}
```

¡Cargo ha generado un programa «Hello, world!» para ti, igual que el que
escribimos en el listado 1-1! Hasta ahora, las diferencias entre nuestro
proyecto y el que generó Cargo son que Cargo colocó el código en el directorio
_src_ y que tenemos un archivo de configuración _Cargo.toml_ en el directorio
principal.

Cargo espera que tus archivos fuente estén dentro del directorio _src_. El
directorio principal del proyecto solo es para archivos README, información de
licencia, archivos de configuración y cualquier otra cosa que no esté
relacionada con tu código. Usar Cargo te ayuda a organizar tus proyectos. Hay un
lugar para cada cosa, y cada cosa está en su lugar.

Si empezaste un proyecto que no usa Cargo, como hicimos con el proyecto «Hello,
world!», puedes convertirlo en un proyecto que sí lo use. Mueve el código del
proyecto al directorio _src_ y crea un archivo _Cargo.toml_ adecuado. Una forma
sencilla de obtener ese archivo _Cargo.toml_ es ejecutar `cargo init`, que lo
creará automáticamente por ti.

### Compilar y ejecutar un proyecto de Cargo {#building-and-running-a-cargo-project}

¡Veamos ahora qué cambia cuando compilamos y ejecutamos el programa «Hello,
world!» con Cargo! Desde tu directorio _hello_cargo_, compila tu proyecto
introduciendo el siguiente comando:

```console
$ cargo build
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 2.85 secs
```

Este comando crea un archivo ejecutable en _target/debug/hello_cargo_ (o
_target\debug\hello_cargo.exe_ en Windows) en lugar de crearlo en tu directorio
actual. Como la compilación predeterminada es una compilación de depuración,
Cargo coloca el binario en un directorio llamado _debug_. Puedes ejecutar el
archivo con este comando:

```console
$ ./target/debug/hello_cargo # or .\target\debug\hello_cargo.exe on Windows
Hello, world!
```

Si todo va bien, `Hello, world!` debería imprimirse en la terminal. Ejecutar
`cargo build` por primera vez también hace que Cargo cree un archivo nuevo en el
nivel superior: _Cargo.lock_. Este archivo registra las versiones exactas de las
dependencias de tu proyecto. Este proyecto no tiene dependencias, así que el
archivo es un poco escueto. Nunca tendrás que modificar este archivo a mano;
Cargo gestiona su contenido por ti.

Acabamos de compilar un proyecto con `cargo build` y lo ejecutamos con
`./target/debug/hello_cargo`, pero también podemos usar `cargo run` para
compilar el código y ejecutar el ejecutable resultante con un solo comando:

```console
$ cargo run
    Finished dev [unoptimized + debuginfo] target(s) in 0.0 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Usar `cargo run` es más cómodo que tener que recordar ejecutar `cargo build` y
luego usar la ruta completa al binario, así que la mayoría de las personas que
desarrollan usan `cargo run`.

Observa que esta vez no vimos una salida que indicara que Cargo estaba
compilando `hello_cargo`. Cargo dedujo que los archivos no habían cambiado, así
que no volvió a compilar, sino que solo ejecutó el binario. Si hubieras
modificado el código fuente, Cargo habría recompilado el proyecto antes de
ejecutarlo, y habrías visto esta salida:

```console
$ cargo run
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.33 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Cargo también proporciona un comando llamado `cargo check`. Este comando
comprueba rápidamente que tu código compile, pero no genera un ejecutable:

```console
$ cargo check
   Checking hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.32 secs
```

¿Por qué no querrías un ejecutable? A menudo, `cargo check` es mucho más rápido
que `cargo build` porque se salta el paso de generar un ejecutable. Si estás
comprobando tu trabajo continuamente mientras escribes el código, ¡usar
`cargo check` acelerará el proceso de saber si tu proyecto sigue compilando!
Por eso, muchos Rustaceans ejecutan `cargo check` periódicamente mientras
escriben su programa para asegurarse de que compila. Después ejecutan
`cargo build` cuando están listos para usar el ejecutable.

Recapitulemos lo que hemos aprendido hasta ahora sobre Cargo:

- Podemos crear un proyecto con `cargo new`.
- Podemos compilar un proyecto con `cargo build`.
- Podemos compilar y ejecutar un proyecto en un solo paso con `cargo run`.
- Podemos compilar un proyecto sin generar un binario para comprobar errores con
  `cargo check`.
- En lugar de guardar el resultado de la compilación en el mismo directorio que
  nuestro código, Cargo lo guarda en el directorio _target/debug_.

Una ventaja adicional de usar Cargo es que los comandos son los mismos
independientemente del sistema operativo en el que trabajes. Así que, a partir de
este punto, ya no daremos instrucciones específicas para Linux y macOS frente a
Windows.

### Compilar para release {#building-for-release}

Cuando tu proyecto esté finalmente listo para publicarse, puedes usar
`cargo build --release` para compilarlo con optimizaciones. Este comando creará
un ejecutable en _target/release_ en lugar de _target/debug_. Las optimizaciones
hacen que tu código Rust se ejecute más rápido, pero activarlas alarga el tiempo
que tarda en compilarse el programa. Por eso hay dos perfiles diferentes: uno
para el desarrollo, cuando quieres recompilar rápido y a menudo, y otro para
compilar el programa final que entregarás a una persona usuaria, que no se
recompilará repetidamente y que se ejecutará lo más rápido posible. Si estás
midiendo el tiempo de ejecución de tu código, asegúrate de ejecutar
`cargo build --release` y de medir con el ejecutable de _target/release_.

<!-- Old headings. Do not remove or links may break. -->
<a id="cargo-as-convention"></a>

### Aprovechar las convenciones de Cargo {#leveraging-cargos-conventions}

En proyectos sencillos, Cargo no aporta mucho valor frente a usar simplemente
`rustc`, pero demostrará su utilidad a medida que tus programas se vuelvan más
complejos. Cuando los programas crecen a varios archivos o necesitan una
dependencia, es mucho más fácil dejar que Cargo coordine la compilación.

Aunque el proyecto `hello_cargo` es sencillo, ahora usa gran parte de las
herramientas reales que usarás en el resto de tu trayectoria con Rust. De hecho,
para trabajar en cualquier proyecto existente, puedes usar los siguientes
comandos para obtener el código con Git, cambiar al directorio de ese proyecto y
compilarlo:

```console
$ git clone example.org/someproject
$ cd someproject
$ cargo build
```

Para obtener más información sobre Cargo, consulta [su documentación][cargo].

## Resumen {#summary}

¡Ya tienes un gran comienzo en tu recorrido por Rust! En este capítulo has
aprendido a:

- Instalar la última versión estable de Rust con `rustup`.
- Actualizar a una versión más reciente de Rust.
- Abrir la documentación instalada localmente.
- Escribir y ejecutar un programa «Hello, world!» usando `rustc` directamente.
- Crear y ejecutar un proyecto nuevo siguiendo las convenciones de Cargo.

Este es un buen momento para compilar un programa más sustancial y
acostumbrarte a leer y escribir código Rust. Así que, en el capítulo 2,
compilaremos un programa de juego de adivinanzas. Si prefieres empezar
aprendiendo cómo funcionan los conceptos comunes de programación en Rust,
consulta el capítulo 3 y luego vuelve al capítulo 2.

[installation]: ch01-01-installation.html#installation
[toml]: https://toml.io
[appendix-e]: appendix-05-editions.html
[cargo]: https://doc.rust-lang.org/cargo/
