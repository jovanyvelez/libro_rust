## Controlar cómo se ejecutan las pruebas {#controlling-how-tests-are-run}

Del mismo modo que `cargo run` compila tu código y luego ejecuta el binario
resultante, `cargo test` compila tu código en modo de prueba y ejecuta el
binario de pruebas resultante. El comportamiento predeterminado del binario que
produce `cargo test` es ejecutar todas las pruebas en paralelo y capturar la
salida generada durante su ejecución, lo que evita que se muestre y facilita la
lectura de la salida relacionada con los resultados de las pruebas. Sin embargo,
puedes especificar opciones de línea de comandos para cambiar este
comportamiento predeterminado.

Algunas opciones de línea de comandos se pasan a `cargo test` y otras al binario
de pruebas resultante. Para separar estos dos tipos de argumentos, enumera
primero los argumentos que van a `cargo test`, después el separador `--` y luego
los que van al binario de pruebas. Ejecutar `cargo test --help` muestra las
opciones que puedes usar con `cargo test`, y ejecutar `cargo test -- --help`
muestra las opciones que puedes usar después del separador. Estas opciones
también están documentadas en [la sección «Tests» de _The `rustc`
Book_][tests].

[tests]: https://doc.rust-lang.org/rustc/tests/index.html

### Ejecutar las pruebas en paralelo o en secuencia {#running-tests-in-parallel-or-consecutively}

Cuando ejecutas varias pruebas, de forma predeterminada se ejecutan en paralelo
usando hilos, lo que significa que terminan más rápido y recibes los resultados
antes. Como las pruebas se ejecutan al mismo tiempo, debes asegurarte de que no
dependan entre sí ni de ningún estado compartido, incluido un entorno
compartido, como el directorio de trabajo actual o las variables de entorno.

Por ejemplo, supongamos que cada una de tus pruebas ejecuta código que crea en
el disco un archivo llamado _test-output.txt_ y escribe algunos datos en él.
Después, cada prueba lee los datos de ese archivo y verifica que contiene un
valor concreto, distinto en cada prueba. Como las pruebas se ejecutan al mismo
tiempo, una prueba podría sobrescribir el archivo entre el momento en que otra
lo escribe y el momento en que lo lee. Entonces, la segunda prueba fallará, no
porque el código sea incorrecto, sino porque las pruebas se han interferido
entre sí al ejecutarse en paralelo. Una solución es asegurarte de que cada
prueba escriba en un archivo distinto; otra es ejecutar las pruebas de una en
una.

Si no quieres ejecutar las pruebas en paralelo o si quieres un control más
preciso sobre el número de hilos utilizados, puedes pasar al binario de pruebas
la opción `--test-threads` y el número de hilos que quieres usar. Observa el
siguiente ejemplo:

```console
$ cargo test -- --test-threads=1
```

Hemos establecido el número de hilos de prueba en `1`, lo que indica al programa
que no use paralelismo. Ejecutar las pruebas con un solo hilo tardará más que
ejecutarlas en paralelo, pero no se interferirán entre sí si comparten estado.

### Mostrar la salida de las funciones {#showing-function-output}

De forma predeterminada, si una prueba pasa, la biblioteca de pruebas de Rust
captura todo lo que se imprime en la salida estándar. Por ejemplo, si llamamos a
`println!` en una prueba y la prueba pasa, no veremos la salida de `println!` en
la terminal; solo veremos la línea que indica que la prueba pasó. Si una prueba
falla, veremos lo que se imprimió en la salida estándar junto con el resto del
mensaje de fallo.

Como ejemplo, el listado 11-10 contiene una función absurda que imprime el valor
de su parámetro y devuelve 10, además de una prueba que pasa y otra que falla.

<Listing number="11-10" file-name="src/lib.rs" caption="Pruebas para una función que llama a `println!`">

```rust,panics,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-10/src/lib.rs}}
```

</Listing>

Cuando ejecutamos estas pruebas con `cargo test`, vemos la siguiente salida:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-10/output.txt}}
```

Ten en cuenta que en esta salida no vemos por ningún lado `I got the value 4`,
que se imprime cuando se ejecuta la prueba que pasa. Esa salida se ha capturado.
La salida de la prueba que falló, `I got the value 8`, aparece en la sección del
resumen de las pruebas, que también muestra la causa del fallo.

Si queremos ver también los valores impresos por las pruebas que pasan, podemos
indicar a Rust que muestre la salida de las pruebas exitosas con
`--show-output`:

```console
$ cargo test -- --show-output
```

Cuando volvemos a ejecutar las pruebas del listado 11-10 con la opción
`--show-output`, vemos la siguiente salida:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-01-show-output/output.txt}}
```

### Ejecutar un subconjunto de pruebas por nombre {#running-a-subset-of-tests-by-name}

A veces, ejecutar un conjunto completo de pruebas puede llevar mucho tiempo. Si
estás trabajando en código de un área concreta, es posible que quieras ejecutar
solo las pruebas relacionadas con ese código. Puedes elegir qué pruebas ejecutar
pasando a `cargo test` el nombre o los nombres de las pruebas que quieres
ejecutar como argumento.

Para mostrar cómo ejecutar un subconjunto de pruebas, primero crearemos tres
pruebas para nuestra función `add_two`, como se muestra en el listado 11-11, y
elegiremos cuáles ejecutar.

<Listing number="11-11" file-name="src/lib.rs" caption="Tres pruebas con tres nombres distintos">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-11/src/lib.rs}}
```

</Listing>

Si ejecutamos las pruebas sin pasar ningún argumento, como vimos antes, todas se
ejecutarán en paralelo:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-11/output.txt}}
```

#### Ejecutar una sola prueba {#running-single-tests}

Podemos pasar el nombre de cualquier función de prueba a `cargo test` para
ejecutar solo esa prueba:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-02-single-test/output.txt}}
```

Solo se ejecutó la prueba llamada `one_hundred`; las otras dos no coincidían con
ese nombre. La salida de las pruebas nos indica que había más pruebas que no se
ejecutaron al mostrar `2 filtered out` al final.

No podemos especificar los nombres de varias pruebas de esta forma; solo se usará
el primer valor que se pase a `cargo test`. Pero hay una manera de ejecutar
varias pruebas.

#### Filtrar para ejecutar varias pruebas {#filtering-to-run-multiple-tests}

Podemos especificar parte del nombre de una prueba, y se ejecutarán todas las
pruebas cuyo nombre coincida con ese valor. Por ejemplo, como dos de nuestras
pruebas contienen `add` en el nombre, podemos ejecutar esas dos con
`cargo test add`:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-03-multiple-tests/output.txt}}
```

Este comando ejecutó todas las pruebas que contienen `add` en el nombre y
descartó la prueba llamada `one_hundred`. Ten en cuenta también que el módulo en
el que aparece una prueba forma parte de su nombre, así que podemos ejecutar
todas las pruebas de un módulo filtrando por el nombre del módulo.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-some-tests-unless-specifically-requested"></a>

### Ignorar pruebas salvo que se soliciten explícitamente {#ignoring-tests-unless-specifically-requested}

A veces, algunas pruebas concretas pueden tardar mucho en ejecutarse, así que
quizá quieras excluirlas en la mayoría de las ejecuciones de `cargo test`. En
lugar de enumerar como argumentos todas las pruebas que sí quieres ejecutar,
puedes anotar las pruebas que consumen mucho tiempo con el atributo `ignore`
para excluirlas, como se muestra aquí:

<span class="filename">Archivo: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-11-ignore-a-test/src/lib.rs:here}}
```

Después de `#[test]`, añadimos la línea `#[ignore]` a la prueba que queremos
excluir. Ahora, cuando ejecutamos las pruebas, `it_works` se ejecuta, pero
`expensive_test` no:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-11-ignore-a-test/output.txt}}
```

La función `expensive_test` aparece como `ignored`. Si queremos ejecutar solo las
pruebas ignoradas, podemos usar `cargo test -- --ignored`:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-04-running-ignored/output.txt}}
```

Controlando qué pruebas se ejecutan, puedes asegurarte de que los resultados de
`cargo test` se devuelvan rápidamente. Cuando llegues a un punto en el que tenga
sentido comprobar los resultados de las pruebas `ignored` y tengas tiempo de
esperar, puedes ejecutar `cargo test -- --ignored`. Si quieres ejecutar todas
las pruebas, estén ignoradas o no, puedes ejecutar
`cargo test -- --include-ignored`.
