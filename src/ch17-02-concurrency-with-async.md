<!-- Old headings. Do not remove or links may break. -->

<a id="concurrency-with-async"></a>

## Aplicar la concurrencia con async {#applying-concurrency-with-async}

En esta sección, aplicaremos la asincronía a algunos de los mismos desafíos de
concurrencia que abordamos con hilos en el capítulo 16. Como ya hablamos allí de
muchas de las ideas clave, en esta sección nos centraremos en las diferencias
entre los hilos y los futures.

En muchos casos, las API para trabajar con concurrencia usando asincronía son
muy similares a las de los hilos. En otros casos, resultan bastante diferentes.
Incluso cuando las API de los hilos y de la asincronía _parecen_ similares, a
menudo tienen un comportamiento distinto y casi siempre tienen características
de rendimiento diferentes.

<!-- Old headings. Do not remove or links may break. -->

<a id="counting"></a>

### Crear una tarea nueva con `spawn_task` {#creating-a-new-task-with-spawn_task}

La primera operación que abordamos en la sección [«Creación de un nuevo hilo
con `spawn`»][thread-spawn]<!-- ignore --> del capítulo 16 consistía en contar
en dos hilos separados. Hagamos lo mismo usando asincronía. El crate `trpl`
proporciona una función `spawn_task` muy similar a la API `thread::spawn`, y
una función `sleep` que es una versión asíncrona de la API `thread::sleep`.
Podemos combinarlas para implementar el ejemplo de conteo, como se muestra en
el listado 17-6.

<Listing number="17-6" caption="Crear una tarea nueva para imprimir una cosa mientras la tarea principal imprime otra" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-06/src/main.rs:all}}
```

</Listing>

Como punto de partida, configuramos nuestra función `main` con
`trpl::block_on` para que nuestra función de nivel superior pueda ser
asíncrona.

> Nota: A partir de este punto del capítulo, todos los ejemplos incluirán
> exactamente este mismo código envolvente con `trpl::block_on` en `main`, así
> que a menudo lo omitiremos, igual que hacemos con `main`. ¡Recuerda incluirlo
> en tu código!

Luego escribimos dos bucles dentro de ese bloque, cada uno con una llamada a
`trpl::sleep`, que espera medio segundo (500 milisegundos) antes de enviar el
siguiente mensaje. Colocamos un bucle en el cuerpo de un `trpl::spawn_task` y
el otro en un bucle `for` de nivel superior. También añadimos un `await` después
de las llamadas a `sleep`.

Este código se comporta de forma similar a la implementación basada en hilos,
incluido el hecho de que es posible que veas los mensajes aparecer en un orden
distinto en tu propia terminal al ejecutarlo:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the second task!
hi number 1 from the first task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
```

Esta versión se detiene en cuanto termina el bucle `for` del cuerpo del bloque
asíncrono principal, porque la tarea lanzada por `spawn_task` se detiene cuando
termina la función `main`. Si quieres que se ejecute hasta que la tarea termine
por completo, necesitarás usar un manejador de la tarea para esperar a que la
primera tarea finalice. Con los hilos, usábamos el método `join` para «bloquear»
hasta que el hilo terminara de ejecutarse. En el listado 17-7, podemos usar
`await` para hacer lo mismo, porque el manejador de la tarea es en sí mismo un
future. Su tipo `Output` es un `Result`, así que también lo desenvolvemos
después de esperarlo.

<Listing number="17-7" caption="Usar `await` con un manejador de la tarea para ejecutar una tarea hasta completarla" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-07/src/main.rs:handle}}
```

</Listing>

Esta versión actualizada se ejecuta hasta que terminan _ambos_ bucles:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the second task!
hi number 1 from the first task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
hi number 6 from the first task!
hi number 7 from the first task!
hi number 8 from the first task!
hi number 9 from the first task!
```

Hasta ahora, parece que la asincronía y los hilos nos dan resultados similares,
solo que con una sintaxis distinta: usamos `await` en lugar de llamar a `join`
sobre el manejador, y esperamos las llamadas a `sleep`.

La diferencia más importante es que no necesitábamos lanzar otro hilo del
sistema operativo para hacer esto. De hecho, aquí ni siquiera necesitamos
lanzar una tarea. Como los bloques asíncronos se compilan como futures
anónimos, podemos poner cada bucle en un bloque asíncrono y hacer que el runtime
ejecute ambos hasta completarlos usando la función `trpl::join`.

En la sección [«Esperar a que terminen todos los hilos»][join-handles]<!-- ignore -->
del capítulo 16, mostramos cómo usar el método `join` sobre el tipo `JoinHandle`
que se devuelve al llamar a `std::thread::spawn`. La función
`trpl::join` es similar, pero para futures. Cuando le pasas dos futures, produce
un único future nuevo cuya salida es una tupla con la salida de cada future que
le pasaste, una vez que _ambos_ se completan. Por lo tanto, en el listado 17-8,
usamos `trpl::join` para esperar a que terminen tanto `fut1` como `fut2`. _No_
esperamos `fut1` y `fut2`, sino el nuevo future producido por `trpl::join`.
Ignoramos la salida, porque es solo una tupla con dos valores unitarios.

<Listing number="17-8" caption="Usar `trpl::join` para esperar dos futures anónimos" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-08/src/main.rs:join}}
```

</Listing>

Al ejecutarlo, vemos que ambos futures se ejecutan hasta completarse:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the first task!
hi number 1 from the second task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
hi number 6 from the first task!
hi number 7 from the first task!
hi number 8 from the first task!
hi number 9 from the first task!
```

Ahora verás exactamente el mismo orden cada vez, lo cual es muy distinto de lo
que vimos con los hilos y con `trpl::spawn_task` en el listado 17-7. Esto se
debe a que la función `trpl::join` es _equitativa_: comprueba cada future con
la misma frecuencia, alternando entre ellos, y nunca deja que uno se adelante si
el otro está listo. Con los hilos, el sistema operativo decide qué hilo
comprobar y cuánto tiempo dejarlo ejecutarse. Con Rust asíncrono, el runtime
decide qué tarea comprobar. (En la práctica, los detalles se complican, porque
un runtime asíncrono podría usar hilos del sistema operativo internamente como
parte de su gestión de la concurrencia, así que garantizar la equidad puede
requerir más trabajo por parte de un runtime, ¡pero sigue siendo posible!) Los
runtimes no tienen que garantizar la equidad en ninguna operación concreta, y a
menudo ofrecen API distintas para que elijas si quieres equidad o no.

Prueba algunas de estas variaciones al esperar los futures y observa qué hacen:

- Quita el bloque asíncrono que rodea uno o ambos bucles.
- Espera cada bloque asíncrono inmediatamente después de definirlo.
- Envuelve solo el primer bucle en un bloque asíncrono y espera el future
  resultante después del cuerpo del segundo bucle.

Como desafío adicional, ¡intenta averiguar cuál será la salida en cada caso
_antes_ de ejecutar el código!

<!-- Old headings. Do not remove or links may break. -->

<a id="message-passing"></a>
<a id="counting-up-on-two-tasks-using-message-passing"></a>

### Enviar datos entre dos tareas con paso de mensajes {#sending-data-between-two-tasks-using-message-passing}

Compartir datos entre futures también te resultará familiar: volveremos a usar
el paso de mensajes, pero esta vez con versiones asíncronas de los tipos y las
funciones. Seguiremos un camino ligeramente distinto del que tomamos en la
sección [«Transferir datos entre hilos con paso de
mensajes»][message-passing-threads]<!-- ignore --> del capítulo 16 para
ilustrar algunas de las diferencias clave entre la concurrencia basada en hilos
y la basada en futures. En el listado 17-9, empezaremos con un solo bloque
asíncrono: _no_ lanzaremos una tarea separada como lanzamos un hilo separado.

<Listing number="17-9" caption="Crear un canal asíncrono y asignar las dos mitades a `tx` y `rx`" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-09/src/main.rs:channel}}
```

</Listing>

Aquí usamos `trpl::channel`, una versión asíncrona de la API de canal de
múltiples productores y un solo consumidor que usamos con hilos en el capítulo
16. La versión asíncrona de la API solo se diferencia un poco de la basada en
hilos: usa un receptor `rx` mutable en lugar de inmutable, y su método `recv`
produce un future que debemos esperar en lugar de producir el valor
directamente. Ahora podemos enviar mensajes del emisor al receptor. Observa que
no tenemos que lanzar un hilo separado ni siquiera una tarea; solo necesitamos
esperar la llamada a `rx.recv`.

El método síncrono `Receiver::recv` de `std::mpsc::channel` bloquea hasta que
recibe un mensaje. El método `trpl::Receiver::recv` no lo hace, porque es
asíncrono. En lugar de bloquear, devuelve el control al runtime hasta que se
recibe un mensaje o se cierra el extremo de envío del canal. En cambio, no
esperamos la llamada a `send`, porque no bloquea. No necesita hacerlo, porque el
canal al que enviamos es ilimitado.

> Nota: Como todo este código asíncrono se ejecuta en un bloque asíncrono
> dentro de una llamada a `trpl::block_on`, todo lo que hay en él puede evitar
> bloquear. Sin embargo, el código _fuera_ de él se bloqueará hasta que la
> función `block_on` retorne. Ese es precisamente el propósito de la
> función `trpl::block_on`: te permite _elegir_ dónde bloquear sobre un
> conjunto de código asíncrono y, por tanto, dónde hacer la transición entre
> código síncrono y asíncrono.

Fíjate en dos cosas de este ejemplo. Primero, el mensaje llegará de inmediato.
Segundo, aunque aquí usamos un future, todavía no hay concurrencia. Todo lo del
listado sucede en secuencia, igual que si no hubiera futures de por medio.

Abordemos la primera parte enviando una serie de mensajes y durmiendo entre
ellos, como se muestra en el listado 17-10.

<!-- We cannot test this one because it never stops! -->

<Listing number="17-10" caption="Enviar y recibir varios mensajes por el canal asíncrono y dormir con un `await` entre cada mensaje" file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch17-async-await/listing-17-10/src/main.rs:many-messages}}
```

</Listing>

Además de enviar los mensajes, necesitamos recibirlos. En este caso, como
sabemos cuántos mensajes llegarán, podríamos hacerlo manualmente llamando a
`rx.recv().await` cuatro veces. Sin embargo, en el mundo real generalmente
estaremos esperando un número _desconocido_ de mensajes, así que debemos seguir
esperando hasta determinar que no hay más mensajes.

En el listado 16-10, usamos un bucle `for` para procesar todos los elementos
recibidos de un canal síncrono. Sin embargo, Rust todavía no tiene una forma de
usar un bucle `for` con una serie de elementos _producida de forma asíncrona_,
así que necesitamos usar un bucle que no hemos visto antes: el bucle
condicional `while let`. Es la versión en bucle de la construcción `if let` que
vimos en la sección [«Control de flujo conciso con `if let` y
`let...else`»][if-let]<!-- ignore --> del capítulo 6. El bucle seguirá
ejecutándose mientras el patrón que especifica siga coincidiendo con el valor.

La llamada a `rx.recv` produce un future, que esperamos. El runtime pausará el
future hasta que esté listo. Cuando llega un mensaje, el future se resuelve a
`Some(message)` tantas veces como llegue un mensaje. Cuando el canal se cierra,
independientemente de si ha llegado _algún_ mensaje, el future se resolverá en
su lugar a `None` para indicar que no hay más valores y que, por lo tanto,
debemos dejar de sondear, es decir, dejar de esperar.

El bucle `while let` reúne todo esto. Si el resultado de llamar a
`rx.recv().await` es `Some(message)`, obtenemos acceso al mensaje y podemos
usarlo en el cuerpo del bucle, igual que podíamos hacer con `if let`. Si el
resultado es `None`, el bucle termina. Cada vez que el bucle completa una
iteración, vuelve a alcanzar el punto de espera, así que el runtime lo pausa de
nuevo hasta que llega otro mensaje.

El código ahora envía y recibe correctamente todos los mensajes.
Desafortunadamente, todavía hay un par de problemas. Por un lado, los mensajes
no llegan a intervalos de medio segundo. Llegan todos a la vez, 2 segundos
(2000 milisegundos) después de que iniciamos el programa. Por otro lado, ¡este
programa tampoco termina nunca! En su lugar, espera indefinidamente mensajes
nuevos. Tendrás que detenerlo con <kbd>ctrl</kbd>-<kbd>C</kbd>.

#### El código dentro de un bloque asíncrono se ejecuta de forma lineal {#code-within-one-async-block-executes-linearly}

Empecemos examinando por qué los mensajes llegan todos a la vez después de la
demora completa, en lugar de llegar con intervalos entre ellos. Dentro de un
bloque asíncrono dado, el orden en que aparecen las palabras clave `await` en
el código es también el orden en que se ejecutan durante la ejecución del
programa.

Solo hay un bloque asíncrono en el listado 17-10, así que todo lo que contiene
se ejecuta de forma lineal. Todavía no hay concurrencia. Todas las llamadas a
`tx.send` ocurren intercaladas con todas las llamadas a `trpl::sleep` y sus
puntos de espera asociados. Solo entonces llega el bucle `while let` a pasar por
alguno de los puntos de `await` de las llamadas a `recv`.

Para obtener el comportamiento que queremos, en el que la demora ocurre entre
cada mensaje, necesitamos poner las operaciones de `tx` y `rx` en
sus propios bloques asíncronos, como se muestra en el listado 17-11. Así, el
runtime puede ejecutar cada uno por separado usando `trpl::join`, igual que en
el listado 17-8. Una vez más, esperamos el resultado de llamar a `trpl::join`,
no los futures individuales. Si esperáramos los futures individuales en
secuencia, acabaríamos de nuevo en un flujo secuencial, exactamente lo que
estamos intentando _no_ hacer.

<!-- We cannot test this one because it never stops! -->

<Listing number="17-11" caption="Separar `send` y `recv` en sus propios bloques `async` y esperar los futures de esos bloques" file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch17-async-await/listing-17-11/src/main.rs:futures}}
```

</Listing>

Con el código actualizado del listado 17-11, los mensajes se imprimen a
intervalos de 500 milisegundos, en lugar de todos de golpe después de 2
segundos.

#### Mover la propiedad a un bloque asíncrono {#moving-ownership-into-an-async-block}

Sin embargo, el programa sigue sin terminar nunca, debido a cómo interactúa el
bucle `while let` con `trpl::join`:

- El future devuelto por `trpl::join` se completa solo cuando _ambos_ futures
  que se le pasaron se han completado.
- El future `tx_fut` se completa cuando termina de dormir después de enviar el
  último mensaje de `vals`.
- El future `rx_fut` no se completará hasta que termine el bucle `while let`.
- El bucle `while let` no terminará hasta que la espera de `rx.recv` produzca
  `None`.
- Esperar a `rx.recv` devolverá `None` solo cuando se cierre el otro extremo del
  canal.
- El canal se cerrará solo si llamamos a `rx.close` o cuando se libere el
  extremo del emisor, `tx`.
- No llamamos a `rx.close` en ningún lugar, y `tx` no se liberará hasta que
  termine el bloque asíncrono más externo pasado a `trpl::block_on`.
- El bloque no puede terminar porque está bloqueado a la espera de que se
  complete `trpl::join`, lo que nos lleva de vuelta al principio de esta lista.

Ahora mismo, el bloque asíncrono en el que enviamos los mensajes solo _toma
prestado_ `tx`, porque enviar un mensaje no requiere la propiedad, pero si
pudiéramos _mover_ `tx` a ese bloque asíncrono, se liberaría cuando el bloque
terminara. En la sección [«Capturar referencias o mover la
propiedad»][capture-or-move]<!-- ignore --> del capítulo 13, aprendiste a usar
la palabra clave `move` con clausuras y, como vimos en la sección [«Uso de
clausuras `move` con hilos»][move-threads]<!-- ignore --> del capítulo 16, a
menudo necesitamos mover datos a las clausuras cuando trabajamos con hilos. La
misma dinámica básica se aplica a los bloques asíncronos, así que la palabra
clave `move` funciona con los bloques asíncronos igual que con las clausuras.

En el listado 17-12, cambiamos el bloque usado para enviar mensajes de `async`
a `async move`.

<Listing number="17-12" caption="Una revisión del código del listado 17-11 que se detiene correctamente al terminar" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-12/src/main.rs:with-move}}
```

</Listing>

Cuando ejecutamos _esta_ versión del código, se detiene de forma ordenada
después de enviar y recibir el último mensaje. A continuación, veamos qué
habría que cambiar para enviar datos desde más de un future.

#### Unir varios futures con la macro `join!` {#joining-a-number-of-futures-with-the-join-macro}

Este canal asíncrono también es un canal de múltiples productores, así que
podemos llamar a `clone` sobre `tx` si queremos enviar mensajes desde varios
futures, como se muestra en el listado 17-13.

<Listing number="17-13" caption="Usar varios productores con bloques asíncronos" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-13/src/main.rs:here}}
```

</Listing>

Primero, clonamos `tx` y creamos `tx1` fuera del primer bloque asíncrono.
Movemos `tx1` a ese bloque tal como hicimos antes con `tx`. Después, movemos el
`tx` original a un bloque asíncrono _nuevo_, donde enviamos más mensajes con una
demora un poco mayor. Da la casualidad de que colocamos este nuevo bloque
asíncrono después del bloque asíncrono para recibir mensajes, pero bien podría
ir antes. Lo importante es el orden en que se esperan los futures, no el orden
en que se crean.

Ambos bloques asíncronos para enviar mensajes deben ser bloques `async move`
para que tanto `tx` como `tx1` se liberen cuando esos bloques terminen. De lo
contrario, volveremos al mismo bucle infinito en el que empezamos.

Por último, pasamos de `trpl::join` a `trpl::join!` para manejar el future
adicional: la macro `join!` espera un número arbitrario de futures cuando
conocemos su número en tiempo de compilación. Más adelante en este capítulo
hablaremos de esperar una colección con un número desconocido de futures.

Ahora vemos todos los mensajes de ambos futures emisores y, como esos futures
usan demoras ligeramente distintas después de enviar, los mensajes también se
reciben con esos intervalos diferentes:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
received 'hi'
received 'more'
received 'from'
received 'the'
received 'messages'
received 'future'
received 'for'
received 'you'
```

Hemos explorado cómo usar el paso de mensajes para enviar datos entre futures,
cómo se ejecuta secuencialmente el código dentro de un bloque asíncrono, cómo
mover la propiedad a un bloque asíncrono y cómo unir varios futures. A
continuación, hablemos de cómo y por qué indicarle al runtime que puede cambiar
a otra tarea.

[thread-spawn]: ch16-01-threads.html#creating-a-new-thread-with-spawn
[join-handles]: ch16-01-threads.html#waiting-for-all-threads-to-finish
[message-passing-threads]: ch16-02-message-passing.html
[if-let]: ch06-03-if-let.html
[capture-or-move]: ch13-01-closures.html#capturing-references-or-moving-ownership
[move-threads]: ch16-01-threads.html#using-move-closures-with-threads
