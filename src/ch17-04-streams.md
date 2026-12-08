<!-- Old headings. Do not remove or links may break. -->

<a id="streams"></a>

## Streams: futures en secuencia {#streams-futures-in-sequence}

Recuerda cómo usamos el receptor de nuestro canal asíncrono antes en este
capítulo, en la sección [«Paso de mensajes»][17-02-messages]<!-- ignore -->. El
método `recv` asíncrono produce una secuencia de elementos a lo largo del
tiempo. Esto es un ejemplo de un patrón mucho más general conocido como
*stream* (flujo). Muchos conceptos se representan naturalmente como streams:
elementos que pasan a estar disponibles en una cola, fragmentos de datos que se
extraen de forma incremental del sistema de archivos cuando el conjunto de
datos completo es demasiado grande para la memoria de la computadora, o datos
que llegan por la red con el tiempo. Como los streams son futures, podemos
usarlos con cualquier otro tipo de future y combinarlos de formas interesantes.
Por ejemplo, podemos agrupar eventos por lotes para evitar activar demasiadas
llamadas de red, establecer tiempos de espera en secuencias de operaciones de
larga duración o limitar la frecuencia de los eventos de la interfaz de usuario
para evitar trabajo innecesario.

Vimos una secuencia de elementos en el capítulo 13, cuando analizamos el trait
Iterator en la sección [«El trait Iterator y el método
`next`»][iterator-trait]<!-- ignore -->, pero hay dos diferencias entre los
iteradores y el receptor del canal asíncrono. La primera diferencia es el
tiempo: los iteradores son síncronos, mientras que el receptor del canal es
asíncrono. La segunda diferencia es la API. Cuando trabajamos directamente con
`Iterator`, llamamos a su método `next` síncrono. Con el stream
`trpl::Receiver` en particular, en cambio, llamamos a un método `recv`
asíncrono. Por lo demás, estas API resultan muy similares, y esa similitud no
es una coincidencia. Un stream es como una forma asíncrona de iteración. Sin
embargo, mientras que `trpl::Receiver` espera específicamente recibir mensajes,
la API de streams de propósito general es mucho más amplia: proporciona el
siguiente elemento como lo hace `Iterator`, pero de forma asíncrona.

La similitud entre iteradores y streams en Rust significa que en realidad
podemos crear un stream a partir de cualquier iterador. Al igual que con un
iterador, podemos trabajar con un stream llamando a su método `next` y luego
esperando la salida, como en el listado 17-21, que todavía no compilará.

<Listing number="17-21" caption="Crear un stream a partir de un iterador e imprimir sus valores" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-21/src/main.rs:stream}}
```

</Listing>

Empezamos con un array de números, que convertimos en un iterador y al que
luego aplicamos `map` para duplicar todos los valores. Después, convertimos el
iterador en un stream con la función `trpl::stream_from_iter`. A continuación,
recorremos los elementos del stream a medida que llegan con el bucle
`while let`.

Por desgracia, cuando intentamos ejecutar el código, no compila; en su lugar,
informa de que no hay ningún método `next` disponible:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-21
cargo build
copy only the error output
-->

```text
error[E0599]: no method named `next` found for struct `tokio_stream::iter::Iter` in the current scope
  --> src/main.rs:10:40
   |
10 |         while let Some(value) = stream.next().await {
   |                                        ^^^^
   |
   = help: items from traits can only be used if the trait is in scope
help: the following traits which provide `next` are implemented but not in scope; perhaps you want to import one of them
   |
1  + use crate::trpl::StreamExt;
   |
1  + use futures_util::stream::stream::StreamExt;
   |
1  + use std::iter::Iterator;
   |
1  + use std::str::pattern::Searcher;
   |
help: there is a method `try_next` with a similar name
   |
10 |         while let Some(value) = stream.try_next().await {
   |                                        ~~~~~~~~
```

Como explica esta salida, el motivo del error del compilador es que necesitamos
el trait adecuado en el ámbito para poder usar el método `next`. Dada nuestra
explicación hasta ahora, es razonable que esperes que ese trait sea `Stream`,
pero en realidad es `StreamExt`. `Ext`, abreviatura de *extension*
(extensión), es un patrón común en la comunidad de Rust para extender un trait
con otro.

El trait `Stream` define una interfaz de bajo nivel que, en la práctica,
combina los traits `Iterator` y `Future`. `StreamExt` proporciona un conjunto
de API de nivel superior sobre `Stream`, incluido el método `next` y otros
métodos de utilidad similares a los que proporciona el trait `Iterator`.
`Stream` y `StreamExt` aún no forman parte de la biblioteca estándar de Rust,
pero la mayoría de los crates del ecosistema usan definiciones similares.

La solución al error del compilador es añadir una sentencia `use` para
`trpl::StreamExt`, como en el listado 17-22.

<Listing number="17-22" caption="Usar un iterador como base de un stream correctamente" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-22/src/main.rs:all}}
```

</Listing>

Con todas esas piezas juntas, ¡este código funciona como queremos! Además,
ahora que tenemos `StreamExt` en el ámbito, podemos usar todos sus métodos de
utilidad, igual que con los iteradores.

[17-02-messages]: ch17-02-concurrency-with-async.html#message-passing
[iterator-trait]: ch13-02-iterators.html#the-iterator-trait-and-the-next-method
