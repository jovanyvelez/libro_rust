## Errores irrecuperables con `panic!` {#unrecoverable-errors-with-panic}

A veces ocurren cosas malas en tu código y no hay nada que puedas hacer al
respecto. En esos casos, Rust cuenta con la macro `panic!`. En la práctica, hay
dos formas de provocar un *panic* (pánico): realizando una acción que haga que
nuestro código entre en panic (como acceder a un array más allá de su final) o
llamando explícitamente a la macro `panic!`. En ambos casos, provocamos un panic
en nuestro programa. De forma predeterminada, estos panics imprimen un mensaje
de fallo, desenrollan la pila, la limpian y salen. Mediante una variable de
entorno, también puedes hacer que Rust muestre la pila de llamadas cuando ocurre
un panic, para que sea más fácil localizar el origen del panic.

> ### Desenrollar la pila o abortar en respuesta a un panic {#unwinding-the-stack-or-aborting-in-response-to-a-panic}
>
> De forma predeterminada, cuando se produce un panic, el programa comienza a
> _desenrollar_ (*unwind*) la pila, lo que significa que Rust recorre la pila
> hacia atrás y limpia los datos de cada función que encuentra. Sin embargo,
> recorrer la pila hacia atrás y limpiar es mucho trabajo. Por lo tanto, Rust te
> permite elegir la alternativa de _abortar_ de inmediato, lo que termina el
> programa sin limpiar.
>
> El sistema operativo tendrá que limpiar después la memoria que el programa
> estaba usando. Si en tu proyecto necesitas que el binario resultante sea lo
> más pequeño posible, puedes cambiar del desenrollado a la opción de abortar
> cuando ocurra un panic añadiendo `panic = 'abort'` a las secciones `[profile]`
> correspondientes de tu archivo _Cargo.toml_. Por ejemplo, si quieres abortar
> ante un panic en el perfil *release*, añade esto:
>
> ```toml
> [profile.release]
> panic = 'abort'
> ```

Probemos a llamar a `panic!` en un programa sencillo:

<Listing file-name="src/main.rs">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-01-panic/src/main.rs}}
```

</Listing>

Cuando ejecutes el programa, verás algo como esto:

```console
{{#include ../listings/ch09-error-handling/no-listing-01-panic/output.txt}}
```

La llamada a `panic!` provoca el mensaje de error que aparece en las dos últimas
líneas. La primera línea muestra nuestro mensaje de panic y el lugar de nuestro
código fuente donde se produjo: _src/main.rs:2:5_ indica que es la segunda línea,
quinto carácter, de nuestro archivo _src/main.rs_.

En este caso, la línea indicada forma parte de nuestro código y, si vamos a esa
línea, vemos la llamada a la macro `panic!`. En otros casos, la llamada a
`panic!` puede estar en código al que llama nuestro código, y el nombre de
archivo y el número de línea que indica el mensaje de error corresponderán al
código de otra persona donde se llama a la macro `panic!`, no a la línea de
nuestro código que finalmente dio lugar a la llamada a `panic!`.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-a-panic-backtrace"></a>

Podemos usar el *backtrace* (traza de la pila) de las funciones desde las que
provino la llamada a `panic!` para averiguar qué parte de nuestro código está
causando el problema. Para entender cómo usar un backtrace de `panic!`, veamos
otro ejemplo y cómo se ve cuando una llamada a `panic!` proviene de una
biblioteca debido a un error en nuestro código, en lugar de que nuestro código
llame directamente a la macro. El listado 9-1 contiene código que intenta
acceder a un índice de un vector fuera del rango de índices válidos.

<Listing number="9-1" file-name="src/main.rs" caption="Intentar acceder a un elemento más allá del final de un vector, lo que provocará una llamada a `panic!`">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-01/src/main.rs}}
```

</Listing>

En este caso, intentamos acceder al elemento 100 de nuestro vector (que está en
el índice 99, porque la indexación empieza en cero), pero el vector solo tiene
tres elementos. En esta situación, Rust entrará en panic. Se supone que `[]`
devuelve un elemento, pero si pasas un índice no válido, no hay ningún elemento
que Rust pueda devolver aquí que sea correcto.

En C, intentar leer más allá del final de una estructura de datos es
comportamiento indefinido. Podrías obtener lo que haya en la ubicación de
memoria que correspondería a ese elemento en la estructura de datos, aunque esa
memoria no pertenezca a la estructura. Esto se conoce como _sobrelectura de
búfer_ (*buffer overread*) y puede dar lugar a vulnerabilidades de seguridad si
un atacante es capaz de manipular el índice para leer datos a los que no debería
tener acceso y que están almacenados después de la estructura de datos.

Para proteger tu programa de este tipo de vulnerabilidad, si intentas leer un
elemento en un índice que no existe, Rust detendrá la ejecución y se negará a
continuar. Probémoslo:

```console
{{#include ../listings/ch09-error-handling/listing-09-01/output.txt}}
```

Este error señala la línea 4 de nuestro archivo _main.rs_, donde intentamos
acceder al índice 99 del vector de `v`.

La línea `note:` nos indica que podemos establecer la variable de entorno
`RUST_BACKTRACE` para obtener un backtrace de lo que ocurrió exactamente para
causar el error. Un _backtrace_ es una lista de todas las funciones a las que se
ha llamado para llegar a este punto. Los backtraces en Rust funcionan como en
otros lenguajes: la clave para leer el backtrace es empezar por arriba y leer
hasta encontrar archivos que hayas escrito tú. Ese es el punto donde se originó
el problema. Las líneas por encima de ese punto son código al que ha llamado tu
código; las líneas por debajo son código que llamó a tu código. Estas líneas
anteriores y posteriores pueden incluir código del núcleo de Rust, de la
biblioteca estándar o de crates que estés usando. Intentemos obtener un
backtrace estableciendo la variable de entorno `RUST_BACKTRACE` en cualquier
valor distinto de `0`. El listado 9-2 muestra una salida similar a la que verás.

<!-- manual-regeneration
cd listings/ch09-error-handling/listing-09-01
RUST_BACKTRACE=1 cargo run
copy the backtrace output below
check the backtrace number mentioned in the text below the listing
-->

<Listing number="9-2" caption="El backtrace generado por una llamada a `panic!` que se muestra cuando se establece la variable de entorno `RUST_BACKTRACE`">

```console
$ RUST_BACKTRACE=1 cargo run
thread 'main' panicked at src/main.rs:4:6:
index out of bounds: the len is 3 but the index is 99
stack backtrace:
   0: rust_begin_unwind
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/std/src/panicking.rs:692:5
   1: core::panicking::panic_fmt
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:75:14
   2: core::panicking::panic_bounds_check
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:273:5
   3: <usize as core::slice::index::SliceIndex<[T]>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:274:10
   4: core::slice::index::<impl core::ops::index::Index<I> for [T]>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:16:9
   5: <alloc::vec::Vec<T,A> as core::ops::index::Index<I>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/alloc/src/vec/mod.rs:3361:9
   6: panic::main
             at ./src/main.rs:4:6
   7: core::ops::function::FnOnce::call_once
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/ops/function.rs:250:5
note: Some details are omitted, run with `RUST_BACKTRACE=full` for a verbose backtrace.
```

</Listing>

¡Eso es mucha salida! La salida exacta que veas puede variar según tu sistema
operativo y tu versión de Rust. Para obtener backtraces con esta información,
deben estar habilitados los símbolos de depuración. Los símbolos de depuración
están habilitados de forma predeterminada cuando usas `cargo build` o `cargo
run` sin la opción `--release`, como hacemos aquí.

En la salida del listado 9-2, la línea 6 del backtrace apunta a la línea de
nuestro proyecto que está causando el problema: la línea 4 de _src/main.rs_. Si
no queremos que nuestro programa entre en panic, deberíamos empezar la
investigación en la ubicación a la que apunta la primera línea que mencione un
archivo que hayamos escrito. En el listado 9-1, donde escribimos
deliberadamente código que entraría en panic, la forma de corregir el panic es
no solicitar un elemento fuera del rango de índices del vector. Cuando tu código
entre en panic en el futuro, tendrás que averiguar qué acción está realizando el
código y con qué valores para provocar el panic, y qué debería hacer en su
lugar.

Volveremos a `panic!` y a cuándo debemos y no debemos usar `panic!` para manejar
condiciones de error en la sección [«¿`panic!` o no
`panic!`?»][to-panic-or-not-to-panic]<!-- ignore -->, más adelante en este
capítulo. A continuación, veremos cómo recuperarse de un error usando `Result`.

[to-panic-or-not-to-panic]: ch09-03-to-panic-or-not-to-panic.html#to-panic-or-not-to-panic
