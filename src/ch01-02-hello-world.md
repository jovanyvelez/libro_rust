## ¡Hola, mundo! {#hello-world}

Ahora que has instalado Rust, es hora de escribir tu primer programa en Rust.
Cuando se aprende un lenguaje nuevo, es tradicional escribir un pequeño programa
que imprima el texto `Hello, world!` en la pantalla, ¡así que haremos lo mismo
aquí!

> Nota: Este libro presupone una familiaridad básica con la línea de comandos.
> Rust no impone requisitos concretos sobre tu editor, tus herramientas ni la
> ubicación de tu código, así que si prefieres usar un IDE en lugar de la línea
> de comandos, siéntete libre de usar tu IDE favorito. Muchos IDE tienen hoy
> cierto grado de soporte para Rust; consulta la documentación del IDE para
> obtener más detalles. El equipo de Rust se ha centrado en habilitar un buen
> soporte de IDE mediante `rust-analyzer`. Consulta el
> [apéndice D][devtools]<!-- ignore --> para obtener más detalles.

<!-- Old headings. Do not remove or links may break. -->
<a id="creating-a-project-directory"></a>

### Configuración del directorio del proyecto {#project-directory-setup}

Empezarás creando un directorio para guardar tu código Rust. A Rust no le
importa dónde viva tu código, pero para los ejercicios y proyectos de este libro
sugerimos crear un directorio _projects_ en tu directorio personal y guardar
todos tus proyectos allí.

Abre una terminal e introduce los siguientes comandos para crear un directorio
_projects_ y un directorio para el proyecto «Hello, world!» dentro de
_projects_.

Para Linux, macOS y PowerShell en Windows, introduce esto:

```console
$ mkdir ~/projects
$ cd ~/projects
$ mkdir hello_world
$ cd hello_world
```

Para Windows CMD, introduce esto:

```cmd
> mkdir "%USERPROFILE%\projects"
> cd /d "%USERPROFILE%\projects"
> mkdir hello_world
> cd hello_world
```

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-and-running-a-rust-program"></a>

### Fundamentos de un programa Rust {#rust-program-basics}

A continuación, crea un archivo fuente nuevo y llámalo _main.rs_. Los archivos
Rust siempre terminan con la extensión _.rs_. Si usas más de una palabra en el
nombre del archivo, la convención es separarlas con un guion bajo. Por ejemplo,
usa _hello_world.rs_ en lugar de _helloworld.rs_.

Ahora abre el archivo _main.rs_ que acabas de crear e introduce el código del
listado 1-1.

<Listing number="1-1" file-name="main.rs" caption="Un programa que imprime `Hello, world!`">

```rust
fn main() {
    println!("Hello, world!");
}
```

</Listing>

Guarda el archivo y vuelve a la ventana de la terminal, en el directorio
_~/projects/hello_world_. En Linux o macOS, introduce los siguientes comandos
para compilar y ejecutar el archivo:

```console
$ rustc main.rs
$ ./main
Hello, world!
```

En Windows, introduce el comando `.\main` en lugar de `./main`:

```powershell
> rustc main.rs
> .\main
Hello, world!
```

Independientemente de tu sistema operativo, la cadena `Hello, world!` debería
imprimirse en la terminal. Si no ves esta salida, vuelve a la parte de
[«Solución de problemas»][troubleshooting]<!-- ignore --> de la sección de
instalación para encontrar formas de obtener ayuda.

Si se imprimió `Hello, world!`, ¡felicidades! Ya has escrito oficialmente un
programa en Rust. Eso te convierte en una persona que programa en Rust:
¡bienvenida!

<!-- Old headings. Do not remove or links may break. -->

<a id="anatomy-of-a-rust-program"></a>

### Anatomía de un programa Rust {#the-anatomy-of-a-rust-program}

Repasemos este programa «Hello, world!» en detalle. Aquí está la primera pieza
del rompecabezas:

```rust
fn main() {

}
```

Estas líneas definen una función llamada `main`. La función `main` es especial:
siempre es el primer código que se ejecuta en todo programa Rust ejecutable.
Aquí, la primera línea declara una función llamada `main` que no tiene
parámetros y no devuelve nada. Si tuviera parámetros, irían dentro de los
paréntesis (`()`).

El cuerpo de la función está encerrado entre `{}`. Rust exige llaves alrededor
de todos los cuerpos de función. Es un buen estilo colocar la llave de apertura
en la misma línea que la declaración de la función, con un espacio entre ambas.

> Nota: Si quieres mantener un estilo estándar en todos tus proyectos Rust,
> puedes usar una herramienta de formato automático llamada `rustfmt` para dar
> formato a tu código de una manera concreta (más información sobre `rustfmt` en
> el [apéndice D][devtools]<!-- ignore -->). El equipo de Rust ha incluido esta
> herramienta en la distribución estándar de Rust, igual que `rustc`, ¡así que
> ya debería estar instalada en tu computadora!

El cuerpo de la función `main` contiene el siguiente código:

```rust
println!("Hello, world!");
```

Esta línea hace todo el trabajo en este pequeño programa: imprime texto en la
pantalla. Hay tres detalles importantes que observar aquí.

Primero, `println!` llama a una macro de Rust. Si en su lugar llamara a una
función, se escribiría `println` (sin el `!`). Las macros de Rust son una forma
de escribir código que genera código para extender la sintaxis de Rust, y las
veremos con más detalle en el [capítulo 20][ch20-macros]<!-- ignore -->. Por
ahora, solo necesitas saber que usar un `!` significa que estás llamando a una
macro en lugar de a una función normal y que las macros no siempre siguen las
mismas reglas que las funciones.

Segundo, ves la cadena `"Hello, world!"`. Pasamos esta cadena como argumento a
`println!`, y la cadena se imprime en la pantalla.

Tercero, terminamos la línea con un punto y coma (`;`), lo que indica que esta
expresión ha terminado y que la siguiente está lista para comenzar. La mayoría
de las líneas de código Rust terminan con un punto y coma.

<!-- Old headings. Do not remove or links may break. -->
<a id="compiling-and-running-are-separate-steps"></a>

### Compilación y ejecución {#compilation-and-execution}

Acabas de ejecutar un programa recién creado, así que examinemos cada paso del
proceso.

Antes de ejecutar un programa Rust, debes compilarlo con el compilador de Rust
introduciendo el comando `rustc` y pasándole el nombre de tu archivo fuente, así:

```console
$ rustc main.rs
```

Si vienes de C o C++, notarás que esto es similar a `gcc` o `clang`. Después de
compilar correctamente, Rust genera un ejecutable binario.

En Linux, macOS y PowerShell en Windows, puedes ver el ejecutable introduciendo
el comando `ls` en tu shell:

```console
$ ls
main  main.rs
```

En Linux y macOS verás dos archivos. Con PowerShell en Windows verás los mismos
tres archivos que verías usando CMD. Con CMD en Windows, introducirías lo
siguiente:

```cmd
> dir /B %= the /B option says to only show the file names =%
main.exe
main.pdb
main.rs
```

Esto muestra el archivo de código fuente con la extensión _.rs_, el archivo
ejecutable (_main.exe_ en Windows, pero _main_ en todas las demás plataformas)
y, cuando usas Windows, un archivo con información de depuración con la
extensión _.pdb_. A partir de aquí, ejecutas el archivo _main_ o _main.exe_, así:

```console
$ ./main # or .\main on Windows
```

Si tu _main.rs_ es tu programa «Hello, world!», esta línea imprime `Hello,
world!` en tu terminal.

Si estás más familiarizado con un lenguaje dinámico como Ruby, Python o
JavaScript, puede que no estés acostumbrado a compilar y ejecutar un programa
como pasos separados. Rust es un lenguaje de _compilación anticipada_
(*ahead-of-time*), lo que significa que puedes compilar un programa y entregar
el ejecutable a otra persona, y esa persona puede ejecutarlo incluso sin tener
Rust instalado. Si le das a alguien un archivo _.rb_, _.py_ o _.js_, necesitará
tener instalada una implementación de Ruby, Python o JavaScript
(respectivamente). Pero en esos lenguajes solo necesitas un comando para
compilar y ejecutar tu programa. En el diseño de lenguajes, todo es un
compromiso.

Compilar solo con `rustc` está bien para programas sencillos, pero a medida que
tu proyecto crezca, querrás gestionar todas las opciones y facilitar el uso
compartido de tu código. A continuación te presentaremos la herramienta Cargo,
que te ayudará a escribir programas Rust del mundo real.

[troubleshooting]: ch01-01-installation.html#troubleshooting
[devtools]: appendix-04-useful-development-tools.html
[ch20-macros]: ch20-05-macros.html
