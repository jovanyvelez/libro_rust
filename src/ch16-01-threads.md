## Usar hilos para ejecutar código simultáneamente {#using-threads-to-run-code-simultaneously}

En la mayoría de los sistemas operativos actuales, el código de un programa en
ejecución se ejecuta en un _proceso_, y el sistema operativo gestiona varios
procesos a la vez. Dentro de un programa, también puedes tener partes
independientes que se ejecutan simultáneamente. Los mecanismos que ejecutan
estas partes independientes se denominan _hilos_. Por ejemplo, un servidor web
podría tener varios hilos para poder responder a más de una solicitud al mismo
tiempo.

Dividir el cálculo de tu programa en varios hilos para ejecutar varias tareas
al mismo tiempo puede mejorar el rendimiento, pero también añade complejidad.
Como los hilos pueden ejecutarse simultáneamente, no hay una garantía inherente
sobre el orden en que se ejecutarán las partes de tu código en distintos hilos.
Esto puede provocar problemas, como los siguientes:

- Condiciones de carrera, en las que los hilos acceden a datos o recursos en un
  orden inconsistente
- _Deadlocks_ (bloqueos mutuos), en los que dos hilos se esperan el uno al otro
  y ninguno puede continuar
- Errores que solo ocurren en determinadas situaciones y son difíciles de
  reproducir y corregir de forma fiable

Rust intenta mitigar los efectos negativos del uso de hilos, pero programar en
un contexto multihilo sigue requiriendo una reflexión cuidadosa y una
estructura de código distinta de la de los programas que se ejecutan en un
solo hilo.

Los lenguajes de programación implementan los hilos de varias formas distintas,
y muchos sistemas operativos proporcionan una API que el lenguaje de
programación puede llamar para crear nuevos hilos. La biblioteca estándar de
Rust utiliza un modelo de implementación de hilos _1:1_, por el cual un
programa usa un hilo del sistema operativo por cada hilo del lenguaje. Hay
crates que implementan otros modelos de hilos que ofrecen compromisos distintos
respecto al modelo 1:1. (El sistema asíncrono de Rust, que veremos en el próximo
capítulo, también proporciona otro enfoque para la concurrencia.)

### Creación de un nuevo hilo con `spawn` {#creating-a-new-thread-with-spawn}

Para crear un hilo nuevo, llamamos a la función `thread::spawn` y le pasamos
una clausura (hablamos de las clausuras en el capítulo 13) que contiene el
código que queremos ejecutar en el hilo nuevo. El ejemplo del listado 16-1
imprime algo de texto desde un hilo principal y otro texto desde un hilo nuevo.

<Listing number="16-1" file-name="src/main.rs" caption="Crear un hilo nuevo para imprimir algo mientras el hilo principal imprime otra cosa">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-01/src/main.rs}}
```

</Listing>

Ten en cuenta que, cuando el hilo principal de un programa Rust termina, todos
los hilos generados se detienen, hayan terminado de ejecutarse o no. La salida
de este programa podría ser un poco distinta cada vez, pero se parecerá a la
siguiente:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the main thread!
hi number 1 from the spawned thread!
hi number 2 from the main thread!
hi number 2 from the spawned thread!
hi number 3 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the main thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
```

Las llamadas a `thread::sleep` obligan a un hilo a detener su ejecución durante
un breve periodo, lo que permite que se ejecute otro hilo. Probablemente los
hilos se turnen, pero no está garantizado: depende de cómo tu sistema operativo
planifique los hilos. En esta ejecución, el hilo principal imprimió primero,
aunque la sentencia de impresión del hilo generado aparece antes en el código.
Y aunque le dijimos al hilo generado que imprimiera hasta que `i` fuera `9`,
solo llegó a `5` antes de que el hilo principal se detuviera.

Si ejecutas este código y solo ves la salida del hilo principal, o no ves ningún
solapamiento, intenta aumentar los números de los rangos para crear más
oportunidades de que el sistema operativo cambie de un hilo a otro.

<!-- Old headings. Do not remove or links may break. -->

<a id="waiting-for-all-threads-to-finish-using-join-handles"></a>

### Esperar a que terminen todos los hilos {#waiting-for-all-threads-to-finish}

El código del listado 16-1 no solo hace que el hilo generado se detenga
prematuramente la mayoría de las veces porque el hilo principal termina, sino
que, como no hay garantía sobre el orden en que se ejecutan los hilos,
¡tampoco podemos garantizar que el hilo generado llegue a ejecutarse!

Podemos solucionar el problema de que el hilo generado no se ejecute o termine
prematuramente guardando el valor de retorno de `thread::spawn` en una
variable.
El tipo de retorno de `thread::spawn` es `JoinHandle<T>`. Un `JoinHandle<T>` es
un valor con propietario que, cuando llamamos al método `join` sobre él, esperará
a que su hilo termine. El listado 16-2 muestra cómo usar el `JoinHandle<T>` del
hilo que creamos en el listado 16-1 y cómo llamar a `join` para asegurarte de
que el hilo generado termine antes de que `main` termine.

<Listing number="16-2" file-name="src/main.rs" caption="Guardar un `JoinHandle<T>` de `thread::spawn` para garantizar que el hilo se ejecute hasta completarse">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-02/src/main.rs}}
```

</Listing>

Llamar a `join` sobre el manejador de hilo bloquea el hilo que se está ejecutando
en ese momento hasta que el hilo representado por el manejador termina.
_Bloquear_ un hilo significa impedir que ese hilo realice trabajo o salga. Como
hemos colocado la llamada a `join` después del bucle `for` del hilo principal,
ejecutar el listado 16-2 debería producir una salida similar a esta:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 1 from the spawned thread!
hi number 3 from the main thread!
hi number 2 from the spawned thread!
hi number 4 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
```

Los dos hilos siguen alternándose, pero el hilo principal espera debido a la
llamada a `handle.join()` y no termina hasta que el hilo generado haya
terminado.

Pero veamos qué ocurre si, en cambio, movemos `handle.join()` antes del bucle
`for` de `main`, así:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/no-listing-01-join-too-early/src/main.rs}}
```

</Listing>

El hilo principal esperará a que el hilo generado termine y después ejecutará
su bucle `for`, así que la salida ya no se entrelazará, como se muestra aquí:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the spawned thread!
hi number 2 from the spawned thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 3 from the main thread!
hi number 4 from the main thread!
```

Detalles pequeños, como dónde se llama a `join`, pueden influir en si tus hilos
se ejecutan al mismo tiempo o no.

### Uso de clausuras `move` con hilos {#using-move-closures-with-threads}

A menudo usaremos la palabra clave `move` con las clausuras que pasamos a
`thread::spawn`, porque de ese modo la clausura toma la propiedad de los valores
del entorno que usa y transfiere la propiedad de esos valores de un hilo a
otro. En [«Capturar referencias o mover la propiedad»][capture]<!-- ignore
--> del capítulo 13, analizamos `move` en el contexto de las clausuras. Ahora
nos centraremos más en la interacción entre `move` y `thread::spawn`.

Observa que en el listado 16-1 la clausura que pasamos a `thread::spawn` no
recibe argumentos: no usamos ningún dato del hilo principal en el código del
hilo generado. Para usar datos del hilo principal en el hilo generado, la
clausura del hilo generado debe capturar los valores que necesita. El listado
16-3 muestra un intento de crear un vector en el hilo principal y usarlo en el
hilo generado. Sin embargo, esto todavía no funcionará, como verás en un
momento.

<Listing number="16-3" file-name="src/main.rs" caption="Intento de usar en otro hilo un vector creado por el hilo principal">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-03/src/main.rs}}
```

</Listing>

La clausura usa `v`, así que capturará `v` y lo convertirá en parte del entorno
de la clausura. Como `thread::spawn` ejecuta esta clausura en un hilo nuevo,
deberíamos poder acceder a `v` dentro de ese hilo nuevo. Pero cuando compilamos
este ejemplo, obtenemos el siguiente error:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-03/output.txt}}
```

Rust _infiere_ cómo capturar `v`, y como `println!` solo necesita una referencia
a `v`, la clausura intenta tomar prestado `v`. Sin embargo, hay un problema:
Rust no puede saber cuánto tiempo se ejecutará el hilo generado, así que no sabe
si la referencia a `v` siempre será válida.

El listado 16-4 presenta un escenario en el que es más probable que haya una
referencia a `v` que no sea válida.

<Listing number="16-4" file-name="src/main.rs" caption="Un hilo con una clausura que intenta capturar una referencia a `v` de un hilo principal que libera `v`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-04/src/main.rs}}
```

</Listing>

Si Rust nos permitiera ejecutar este código, cabría la posibilidad de que el
hilo generado pasara inmediatamente a segundo plano sin ejecutarse en absoluto.
El hilo generado contiene una referencia a `v`, pero el hilo principal libera
`v` de inmediato mediante la función `drop` que analizamos en el capítulo 15.
Después, cuando el hilo generado empieza a ejecutarse, `v` ya no es válida, así
que una referencia a ella también es inválida. ¡Oh, no!

Para corregir el error del compilador del listado 16-3, podemos seguir el
consejo del mensaje de error:

<!-- manual-regeneration
after automatic regeneration, look at listings/ch16-fearless-concurrency/listing-16-03/output.txt and copy the relevant part
-->

```text
help: to force the closure to take ownership of `v` (and any other referenced variables), use the `move` keyword
  |
6 |     let handle = thread::spawn(move || {
  |                                ++++
```

Al añadir la palabra clave `move` antes de la clausura, forzamos a la clausura
a tomar la propiedad de los valores que usa, en lugar de permitir que Rust
infiera que debe tomarlos prestados. La modificación del listado 16-3 que se
muestra en el listado 16-5 se compilará y ejecutará como pretendemos.

<Listing number="16-5" file-name="src/main.rs" caption="Usar la palabra clave `move` para forzar que una clausura tome la propiedad de los valores que usa">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-05/src/main.rs}}
```

</Listing>

Podríamos vernos tentados a intentar lo mismo para corregir el código del
listado 16-4, en el que el hilo principal llamaba a `drop`, usando una clausura
`move`. Sin embargo, esta corrección no funcionará porque lo que el listado 16-4
intenta hacer está prohibido por un motivo distinto. Si añadiéramos `move` a la
clausura, moveríamos `v` al entorno de la clausura y ya no podríamos llamar a
`drop` sobre ella en el hilo principal. En su lugar, obtendríamos este error del
compilador:

```console
{{#include ../listings/ch16-fearless-concurrency/output-only-01-move-drop/output.txt}}
```

¡Las reglas de propiedad de Rust nos han salvado otra vez! Obtuvimos un error
con el código del listado 16-3 porque Rust estaba siendo conservador y solo
tomaba prestado `v` para el hilo, lo que significaba que el hilo principal
podía, en teoría, invalidar la referencia del hilo generado. Al indicarle a
Rust que mueva la propiedad de `v` al hilo generado, le garantizamos que el
hilo principal ya no usará `v`. Si cambiamos el listado 16-4 de la misma
manera, estaremos violando las reglas de propiedad cuando intentemos usar `v` en
el hilo principal. La palabra clave `move` anula el comportamiento conservador
predeterminado de Rust, que consiste en tomar prestado; no nos permite violar
las reglas de propiedad.

Ahora que hemos visto qué son los hilos y los métodos que proporciona la API de
hilos, veamos algunas situaciones en las que podemos usar hilos.

[capture]: ch13-01-closures.html#capturing-references-or-moving-ownership
