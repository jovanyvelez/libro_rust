## Apéndice D: Herramientas de desarrollo útiles {#appendix-d-useful-development-tools}

En este apéndice hablamos de algunas herramientas de desarrollo útiles que
proporciona el proyecto Rust. Veremos el formato automático, formas rápidas de
aplicar correcciones de advertencias, un linter y la integración con IDE.

### Formato automático con `rustfmt` {#automatic-formatting-with-rustfmt}

La herramienta `rustfmt` vuelve a dar formato a tu código según el estilo de
código de la comunidad. Muchos proyectos colaborativos usan `rustfmt` para
evitar discusiones sobre qué estilo usar al escribir Rust: todo el mundo da
formato a su código con la herramienta.

Las instalaciones de Rust incluyen `rustfmt` de forma predeterminada, así que ya
deberías tener los programas `rustfmt` y `cargo-fmt` en tu sistema. Estos dos
comandos son análogos a `rustc` y `cargo`: `rustfmt` permite un control más
detallado y `cargo-fmt` entiende las convenciones de un proyecto que usa Cargo.
Para dar formato a cualquier proyecto de Cargo, introduce lo siguiente:

```console
$ cargo fmt
```

Ejecutar este comando vuelve a dar formato a todo el código Rust del crate
actual. Solo debería cambiar el estilo del código, no su semántica. Para obtener
más información sobre `rustfmt`, consulta [su documentación][rustfmt].

### Corregir tu código con `rustfix` {#fix-your-code-with-rustfix}

La herramienta `rustfix` se incluye con las instalaciones de Rust y puede
corregir automáticamente las advertencias del compilador que tienen una forma
clara de resolver el problema y que probablemente sea la que quieres. Antes ya
habrás visto advertencias del compilador. Por ejemplo, considera este código:

<span class="filename">Archivo: src/main.rs</span>

```rust
fn main() {
    let mut x = 42;
    println!("{x}");
}
```

Aquí estamos definiendo la variable `x` como mutable, pero en realidad nunca la
mutamos. Rust nos advierte de ello:

```console
$ cargo build
   Compiling myprogram v0.1.0 (file:///projects/myprogram)
warning: variable does not need to be mutable
 --> src/main.rs:2:9
  |
2 |     let mut x = 0;
  |         ----^
  |         |
  |         help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` on by default
```

La advertencia sugiere que eliminemos la palabra clave `mut`. Podemos aplicar
esa sugerencia automáticamente con la herramienta `rustfix` ejecutando el
comando `cargo fix`:

```console
$ cargo fix
    Checking myprogram v0.1.0 (file:///projects/myprogram)
      Fixing src/main.rs (1 fix)
    Finished dev [unoptimized + debuginfo] target(s) in 0.59s
```

Si volvemos a mirar _src/main.rs_, veremos que `cargo fix` ha cambiado el código:

<span class="filename">Archivo: src/main.rs</span>

```rust
fn main() {
    let x = 42;
    println!("{x}");
}
```

La variable `x` ahora es inmutable y la advertencia ya no aparece.

También puedes usar el comando `cargo fix` para pasar tu código entre distintas
ediciones de Rust. Las ediciones se tratan en el [apéndice E][editions]<!--
ignore -->.

### Más lints con Clippy {#more-lints-with-clippy}

La herramienta Clippy es una colección de lints que analizan tu código para que
puedas detectar errores comunes y mejorar tu código Rust. Clippy se incluye con
las instalaciones estándar de Rust.

Para ejecutar los lints de Clippy en cualquier proyecto de Cargo, introduce lo
siguiente:

```console
$ cargo clippy
```

Por ejemplo, supongamos que escribes un programa que usa una aproximación de una
constante matemática, como pi, tal como hace este programa:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = 3.1415;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

Ejecutar `cargo clippy` en este proyecto produce este error:

```text
error: approximate value of `f{32, 64}::consts::PI` found
 --> src/main.rs:2:13
  |
2 |     let x = 3.1415;
  |             ^^^^^^
  |
  = note: `#[deny(clippy::approx_constant)]` on by default
  = help: consider using the constant directly
  = help: for further information visit https://rust-lang.github.io/rust-clippy/master/index.html#approx_constant
```

Este error te indica que Rust ya tiene definida una constante `PI` más precisa y
que tu programa sería más correcto si usaras esa constante. Después cambiarías
tu código para usar la constante `PI`.

El siguiente código no produce ningún error ni advertencia de Clippy:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = std::f64::consts::PI;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

Para obtener más información sobre Clippy, consulta [su documentación][clippy].

### Integración con IDE mediante `rust-analyzer` {#ide-integration-using-rust-analyzer}

Para ayudar con la integración con IDE, la comunidad de Rust recomienda usar
[`rust-analyzer`][rust-analyzer]<!-- ignore -->. Esta herramienta es un conjunto
de utilidades centradas en el compilador que hablan el [Protocolo de servidor de
lenguajes][lsp]<!-- ignore --> (*Language Server Protocol*), una especificación
para que los IDE y los lenguajes de programación se comuniquen entre sí.
Distintos clientes pueden usar `rust-analyzer`, como [el complemento Rust
Analyzer para Visual Studio Code][vscode].

Visita la [página principal][rust-analyzer]<!-- ignore --> del proyecto
`rust-analyzer` para obtener instrucciones de instalación y después instala el
soporte del servidor de lenguajes en tu IDE concreto. Tu IDE obtendrá
capacidades como autocompletado, ir a la definición y errores en línea.

[rustfmt]: https://github.com/rust-lang/rustfmt
[editions]: appendix-05-editions.md
[clippy]: https://github.com/rust-lang/rust-clippy
[rust-analyzer]: https://rust-analyzer.github.io
[lsp]: http://langserver.org/
[vscode]: https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer
