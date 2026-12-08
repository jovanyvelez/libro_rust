<!-- Old headings. Do not remove or links may break. -->

<a id="installing-binaries-from-cratesio-with-cargo-install"></a>

## Instalar binarios con `cargo install` {#installing-binaries-with-cargo-install}

El comando `cargo install` te permite instalar y usar crates binarios
localmente. No está pensado para reemplazar los paquetes del sistema; su
propósito es ser una forma cómoda para que quienes desarrollan en Rust
instalen herramientas que otras personas han compartido en
[crates.io](https://crates.io/)<!-- ignore -->. Ten en cuenta que solo puedes
instalar paquetes que tengan objetivos binarios. Un _objetivo binario_
(*binary target*) es el programa ejecutable que se crea si el crate tiene un
archivo _src/main.rs_ u otro archivo especificado como binario, a diferencia de
un objetivo de biblioteca, que no se puede ejecutar por sí solo pero es
adecuado para incluirse en otros programas. Normalmente, los crates incluyen
información en el archivo README sobre si un crate es una biblioteca, tiene un
objetivo binario o ambas cosas.

Todos los binarios instalados con `cargo install` se almacenan en el directorio
_bin_ de la raíz de instalación. Si instalaste Rust con _rustup.rs_ y no tienes
configuraciones personalizadas, este directorio será *$HOME/.cargo/bin*.
Asegúrate de que este directorio esté en tu `$PATH` para poder ejecutar los
programas que hayas instalado con `cargo install`.

Por ejemplo, en el capítulo 12 mencionamos que hay una implementación en Rust
de la herramienta `grep` llamada `ripgrep` para buscar en archivos. Para
instalar `ripgrep`, podemos ejecutar lo siguiente:

<!-- manual-regeneration
cargo install something you don't have, copy relevant output below
-->

```console
$ cargo install ripgrep
    Updating crates.io index
  Downloaded ripgrep v14.1.1
  Downloaded 1 crate (213.6 KB) in 0.40s
  Installing ripgrep v14.1.1
--snip--
   Compiling grep v0.3.2
    Finished `release` profile [optimized + debuginfo] target(s) in 6.73s
  Installing ~/.cargo/bin/rg
   Installed package `ripgrep v14.1.1` (executable `rg`)
```

La penúltima línea de la salida muestra la ubicación y el nombre del binario
instalado, que en el caso de `ripgrep` es `rg`. Siempre que el directorio de
instalación esté en tu `$PATH`, como se mencionó antes, puedes ejecutar
`rg --help`. ¡Empieza a usar una herramienta más rápida y más al estilo de Rust
para buscar en archivos!
