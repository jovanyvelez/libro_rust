<!-- Old headings. Do not remove or links may break. -->

<a id="turning-our-single-threaded-server-into-a-multithreaded-server"></a>
<a id="from-single-threaded-to-multithreaded-server"></a>

## De un servidor de un solo hilo a un servidor multihilo {#from-a-single-threaded-to-a-multithreaded-server}

Ahora mismo, el servidor procesa cada solicitud por turnos, lo que significa que
no procesará una segunda conexión hasta que termine de procesarse la primera.
Si el servidor recibiera cada vez más solicitudes, esta ejecución en serie sería
cada vez menos óptima. Si el servidor recibe una solicitud que tarda
mucho en procesarse, las solicitudes posteriores tendrán que esperar a que
termine la solicitud larga, aunque las nuevas puedan procesarse rápidamente.
Tendremos que solucionarlo, pero primero veremos el problema en acción.

<!-- Old headings. Do not remove or links may break. -->

<a id="simulating-a-slow-request-in-the-current-server-implementation"></a>

### Simulación de una solicitud lenta {#simulating-a-slow-request}

Veamos cómo una solicitud que se procesa lentamente puede afectar a otras
solicitudes dirigidas a la implementación actual de nuestro servidor. El listado
21-10 implementa el manejo de una solicitud a _/sleep_ con una respuesta lenta
simulada que hará que el servidor duerma cinco segundos antes de responder.

<Listing number="21-10" file-name="src/main.rs" caption="Simulación de una solicitud lenta mediante una pausa de cinco segundos">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-10/src/main.rs:here}}
```

</Listing>

Hemos pasado de `if` a `match` ahora que tenemos tres casos. Tenemos que aplicar
`match` explícitamente a un slice de `request_line` para hacer coincidir los
valores de los literales de cadena mediante patrones; `match` no hace la
referenciación y desreferenciación automáticas que hace el método de comparación
por igualdad.

La primera rama es la misma que el bloque `if` del listado 21-9. La segunda rama
coincide con una solicitud a _/sleep_. Cuando se recibe esa solicitud, el
servidor dormirá cinco segundos antes de generar la página HTML exitosa. La
tercera rama es la misma que el bloque `else` del listado 21-9.

Puedes ver lo primitivo que es nuestro servidor: ¡las bibliotecas reales
reconocerían varias solicitudes de una forma mucho menos verbosa!

Inicia el servidor con `cargo run`. Después, abre dos ventanas del navegador:
una para _http://127.0.0.1:7878_ y otra para _http://127.0.0.1:7878/sleep_. Si
introduces la URI _/_ varias veces, como antes, verás que responde rápidamente.
Pero si introduces _/sleep_ y luego cargas _/_, verás que _/_ espera a que
`sleep` duerma sus cinco segundos completos antes de cargarse.

Hay varias técnicas que podríamos usar para evitar que las solicitudes se
acumulen detrás de una solicitud lenta, incluida la programación asíncrona, como
hicimos en el capítulo 17; la que vamos a implementar es un grupo de hilos.

### Mejora del rendimiento con un grupo de hilos {#improving-throughput-with-a-thread-pool}

Un *grupo de hilos* (*thread pool*) es un conjunto de hilos generados que están
listos y a la espera de manejar una tarea. Cuando el programa recibe una tarea
nueva, asigna uno de los hilos del grupo a esa tarea, y ese hilo procesará la
tarea. Los hilos restantes del grupo están disponibles para manejar cualquier
otra tarea que llegue mientras el primer hilo está procesando. Cuando el primer
hilo termina de procesar su tarea, vuelve al grupo de hilos inactivos, listo
para manejar una tarea nueva. Un grupo de hilos te permite procesar conexiones
de forma concurrente, lo que aumenta el rendimiento de tu servidor.

Limitaremos el número de hilos del grupo a un número pequeño para protegernos de
los ataques DoS; si hiciéramos que nuestro programa creara un hilo nuevo por cada
solicitud que llegara, alguien que hiciera 10 millones de solicitudes a nuestro
servidor podría causar estragos agotando todos los recursos del servidor y
deteniendo por completo el procesamiento de las solicitudes.

Así pues, en lugar de generar un número ilimitado de hilos, tendremos un número
fijo de hilos esperando en el grupo. Las solicitudes que llegan se envían al
grupo para su procesamiento. El grupo mantendrá una cola de solicitudes
entrantes. Cada uno de los hilos del grupo extraerá una solicitud de esta cola,
la manejará y después pedirá otra solicitud a la cola. Con este diseño, podemos
procesar hasta _`N`_ solicitudes de forma concurrente, donde _`N`_ es el número
de hilos. Si cada hilo está respondiendo a una solicitud de larga duración, las
solicitudes siguientes todavía pueden acumularse en la cola, pero hemos
aumentado el número de solicitudes de larga duración que podemos manejar antes
de llegar a ese punto.

Esta técnica es solo una de las muchas formas de mejorar el rendimiento de un
servidor web. Otras opciones que podrías explorar son el modelo fork/join, el
modelo de E/S asíncrona de un solo hilo y el modelo de E/S asíncrona multihilo.
Si te interesa este tema, puedes leer más sobre otras soluciones e intentar
implementarlas; con un lenguaje de bajo nivel como Rust, todas estas opciones
son posibles.

Antes de empezar a implementar un grupo de hilos, hablemos de cómo debería ser
el uso del grupo. Cuando intentas diseñar código, escribir primero la interfaz
del cliente puede ayudarte a guiar el diseño. Escribe la API del código de modo
que esté estructurada tal como quieres llamarla; después, implementa la
funcionalidad dentro de esa estructura en lugar de implementar la funcionalidad
y luego diseñar la API pública.

De forma similar a como usamos el desarrollo guiado por pruebas en el proyecto
del capítulo 12, aquí usaremos el desarrollo guiado por el compilador.
Escribiremos el código que llama a las funciones que queremos y luego
observaremos los errores del compilador para determinar qué debemos cambiar a
continuación para que el código funcione. Sin embargo, antes de hacerlo,
exploraremos como punto de partida la técnica que no vamos a usar.

<!-- Old headings. Do not remove or links may break. -->

<a id="code-structure-if-we-could-spawn-a-thread-for-each-request"></a>

#### Generación de un hilo por cada solicitud {#spawning-a-thread-for-each-request}

Primero, veamos cómo podría quedar nuestro código si creara un hilo nuevo por
cada conexión. Como mencionamos antes, este no es nuestro plan final debido al
problema de generar potencialmente un número ilimitado de hilos, pero es un
punto de partida para conseguir primero un servidor multihilo que funcione.
Después añadiremos el grupo de hilos como mejora, y contrastar las dos
soluciones será más fácil.

El listado 21-11 muestra los cambios que hay que hacer en `main` para generar un
hilo nuevo que maneje cada flujo dentro del bucle `for`.

<Listing number="21-11" file-name="src/main.rs" caption="Generación de un hilo nuevo por cada flujo">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-11/src/main.rs:here}}
```

</Listing>

Como aprendiste en el capítulo 16, `thread::spawn` crea un hilo nuevo y luego
ejecuta el código de la clausura en ese hilo nuevo. Si ejecutas este código y
cargas _/sleep_ en tu navegador, y luego _/_ en otras dos pestañas, verás que las
solicitudes a _/_ no tienen que esperar a que termine _/sleep_. Sin embargo,
como mencionamos, esto acabará saturando el sistema, porque estarías creando
hilos nuevos sin ningún límite.

Quizá recuerdes también, del capítulo 17, que este es exactamente el tipo de
situación en la que `async` y `await` brillan de verdad. Tenlo en cuenta
mientras construimos el grupo de hilos y piensa en qué cambiaría y qué seguiría
igual con asincronía.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-a-similar-interface-for-a-finite-number-of-threads"></a>

#### Creación de un número finito de hilos {#creating-a-finite-number-of-threads}

Queremos que nuestro grupo de hilos funcione de una manera similar y familiar,
de modo que pasar de hilos a un grupo de hilos no requiera grandes cambios en el
código que usa nuestra API. El listado 21-12 muestra la interfaz hipotética de
una estructura `ThreadPool` que queremos usar en lugar de `thread::spawn`.

<Listing number="21-12" file-name="src/main.rs" caption="Nuestra interfaz ideal de `ThreadPool`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-12/src/main.rs:here}}
```

</Listing>

Usamos `ThreadPool::new` para crear un grupo de hilos nuevo con un número
configurable de hilos, en este caso cuatro. Después, en el bucle `for`,
`pool.execute` tiene una interfaz similar a `thread::spawn`, ya que recibe una
clausura que el grupo debe ejecutar para cada flujo. Necesitamos implementar
`pool.execute` para que reciba la clausura y se la entregue a un hilo del grupo
para que la ejecute. Este código aún no compilará, pero lo intentaremos para que
el compilador nos guíe sobre cómo corregirlo.

<!-- Old headings. Do not remove or links may break. -->

<a id="building-the-threadpool-struct-using-compiler-driven-development"></a>

#### Construcción de `ThreadPool` con desarrollo guiado por el compilador {#building-threadpool-using-compiler-driven-development}

Haz los cambios del listado 21-12 en _src/main.rs_ y luego usemos los errores
del compilador de `cargo check` para guiar nuestro desarrollo. Este es el primer
error que obtenemos:

```console
{{#include ../listings/ch21-web-server/listing-21-12/output.txt}}
```

¡Genial! Este error nos dice que necesitamos un tipo o módulo `ThreadPool`, así
que vamos a crear uno ahora. Nuestra implementación de `ThreadPool` será
independiente del tipo de trabajo que haga nuestro servidor web. Por lo tanto,
cambiemos el crate `hello` de crate binario a crate de biblioteca para alojar la
implementación de `ThreadPool`. Después de convertir el crate en un crate de
biblioteca, también podríamos usar la biblioteca de grupo de hilos por separado
para cualquier trabajo que queramos hacer con un grupo de hilos, no solo para
atender solicitudes web.

Crea un archivo _src/lib.rs_ con el siguiente contenido, que es la definición más
simple de una estructura `ThreadPool` que podemos tener por ahora:

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/src/lib.rs}}
```

</Listing>


Después, edita el archivo _main.rs_ para traer `ThreadPool` al ámbito desde el
crate de biblioteca añadiendo el siguiente código al principio de _src/main.rs_:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/src/main.rs:here}}
```

</Listing>

Este código todavía no funcionará, pero volvamos a comprobarlo para obtener el
siguiente error que debemos resolver:

```console
{{#include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/output.txt}}
```

Este error indica que ahora debemos crear una función asociada llamada `new` para
`ThreadPool`. También sabemos que `new` debe tener un único parámetro que pueda
aceptar `4` como argumento y devolver una instancia de `ThreadPool`.
Implementemos la función `new` más simple que tenga esas características:

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-02-impl-threadpool-new/src/lib.rs}}
```

</Listing>

Elegimos `usize` como tipo del parámetro `size` porque sabemos que un número
negativo de hilos no tiene sentido. También sabemos que usaremos ese `4` como
número de elementos de una colección de hilos, que es precisamente para lo que
sirve el tipo `usize`, como se explicó en la sección [«Tipos de
enteros»][integer-types]<!--
ignore --> del capítulo 3.

Volvamos a comprobar el código:

```console
{{#include ../listings/ch21-web-server/no-listing-02-impl-threadpool-new/output.txt}}
```

Ahora el error se produce porque no tenemos un método `execute` en `ThreadPool`.
Recuerda que, en la sección [«Creación de un número finito de
hilos»](#creating-a-finite-number-of-threads)<!-- ignore -->, decidimos que
nuestro grupo de hilos debería tener una interfaz similar a `thread::spawn`.
Además, implementaremos la función `execute` para que reciba la clausura que se
le pasa y se la entregue a un hilo inactivo del grupo para que la ejecute.

Definiremos el método `execute` en `ThreadPool` para que reciba una clausura como
parámetro. Recuerda que, en [«Mover valores capturados fuera de
las clausuras»][moving-out-of-closures]<!-- ignore --> del capítulo 13, vimos que
podemos recibir clausuras como parámetros con tres traits distintos: `Fn`,
`FnMut` y `FnOnce`. Tenemos que decidir qué tipo de clausura usar aquí. Sabemos
que acabaremos haciendo algo similar a la implementación de `thread::spawn` de la
biblioteca estándar, así que podemos fijarnos en las restricciones que la firma
de `thread::spawn` impone a su parámetro. La documentación nos muestra lo
siguiente:

```rust,ignore
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
    where
        F: FnOnce() -> T,
        F: Send + 'static,
        T: Send + 'static,
```

El parámetro de tipo `F` es el que nos interesa aquí; el parámetro de tipo `T`
está relacionado con el valor de retorno y no nos preocupa. Podemos ver que
`spawn` usa `FnOnce` como restricción de trait sobre `F`. Probablemente esto
también sea lo que queremos, porque al final pasaremos a `spawn` el argumento
que recibimos en `execute`. Podemos estar aún más seguros de que
`FnOnce` es el trait que queremos usar porque el hilo que ejecuta una solicitud
solo ejecutará la clausura de esa solicitud una vez, lo que coincide con el
`Once` de `FnOnce`.

El parámetro de tipo `F` también tiene la restricción de trait `Send` y la
restricción de tiempo de vida `'static`, que son útiles en nuestra situación:
necesitamos `Send` para transferir la clausura de un hilo a otro y `'static`
porque no sabemos cuánto tardará el hilo en ejecutarse. Creemos un método
`execute` en `ThreadPool` que reciba un parámetro genérico de tipo `F` con estas
restricciones:

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-03-define-execute/src/lib.rs:here}}
```

</Listing>

Seguimos usando `()` después de `FnOnce` porque este `FnOnce` representa una
clausura que no recibe parámetros y devuelve el tipo unitario `()`. Al igual que
en las definiciones de funciones, el tipo de retorno puede omitirse de la firma,
pero incluso si no tenemos parámetros, seguimos necesitando los paréntesis.

Una vez más, esta es la implementación más simple del método `execute`: no hace
nada, pero solo estamos intentando que nuestro código compile. Volvamos a
comprobarlo:

```console
{{#include ../listings/ch21-web-server/no-listing-03-define-execute/output.txt}}
```

¡Compila! Pero ten en cuenta que, si pruebas `cargo run` y haces una solicitud
en el navegador, verás los errores que vimos al principio del capítulo.
¡Nuestra biblioteca todavía no llama a la clausura que se pasa a `execute`!

> Nota: Un dicho que quizá oigas sobre lenguajes con compiladores estrictos,
> como Haskell y Rust, es «Si el código compila, funciona». Pero este dicho no
> es universalmente cierto. ¡Nuestro proyecto compila, pero no hace
> absolutamente nada! Si estuviéramos construyendo un proyecto real y completo,
> este sería un buen momento para empezar a escribir pruebas unitarias que
> comprueben que el código compila _y_ tiene el comportamiento que queremos.

Piensa: ¿qué cambiaría aquí si ejecutáramos un _future_ (futuro) en lugar
de una clausura?

#### Validación del número de hilos en `new` {#validating-the-number-of-threads-in-new}

No estamos haciendo nada con los parámetros de `new` y `execute`. Implementemos
los cuerpos de estas funciones con el comportamiento que queremos. Para empezar,
pensemos en `new`. Antes elegimos un tipo sin signo para el parámetro `size`
porque un grupo con un número negativo de hilos no tiene sentido. Sin embargo, un
grupo con cero hilos tampoco tiene sentido, aunque cero es un `usize`
perfectamente válido. Añadiremos código para comprobar que `size` es mayor que
cero antes de devolver una instancia de `ThreadPool`, y haremos que el programa
entre en panic si recibe un cero, usando la macro `assert!`, como se muestra en
el listado 21-13.

<Listing number="21-13" file-name="src/lib.rs" caption="Implementación de `ThreadPool::new` para entrar en panic si `size` es cero">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-13/src/lib.rs:here}}
```

</Listing>

También hemos añadido documentación a nuestro `ThreadPool` mediante comentarios
de documentación. Ten en cuenta que seguimos las buenas prácticas de
documentación al añadir una sección que señala las situaciones en las que nuestra
función puede entrar en panic, como se explicó en el capítulo 14. ¡Prueba a
ejecutar `cargo doc --open` y haz clic en la estructura `ThreadPool` para ver
cómo es la documentación generada para `new`!

En lugar de añadir la macro `assert!` como hemos hecho aquí, podríamos convertir
`new` en `build` y devolver un `Result`, como hicimos con `Config::build` en el
proyecto de E/S del listado 12-9. Pero en este caso hemos decidido que intentar
crear un grupo de hilos sin ningún hilo debe ser un error irrecuperable. Si te
apetece un reto, intenta escribir una función llamada `build` con la siguiente
firma para compararla con la función `new`:

```rust,ignore
pub fn build(size: usize) -> Result<ThreadPool, PoolCreationError> {
```

#### Creación de espacio para almacenar los hilos {#creating-space-to-store-the-threads}

Ahora que sabemos que el número de hilos que vamos a almacenar en el grupo es
válido, podemos crear esos hilos y almacenarlos en la estructura `ThreadPool`
antes de devolverla. Pero ¿cómo «almacenamos» un hilo? Echemos otro
vistazo a la firma de `thread::spawn`:

```rust,ignore
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
    where
        F: FnOnce() -> T,
        F: Send + 'static,
        T: Send + 'static,
```

La función `spawn` devuelve un `JoinHandle<T>`, donde `T` es el tipo que devuelve
la clausura. Probemos a usar `JoinHandle` también y veamos qué pasa. En nuestro
caso, las clausuras que pasamos al grupo de hilos manejarán la conexión y no
devolverán nada, así que `T` será el tipo unitario `()`.

El código del listado 21-14 compilará, pero todavía no crea ningún hilo. Hemos
cambiado la definición de `ThreadPool` para que contenga un vector de instancias
de `thread::JoinHandle<()>`, hemos inicializado el vector con una capacidad de
`size`, hemos configurado un bucle `for` que ejecutará cierto código para crear
los hilos y hemos devuelto una instancia de `ThreadPool` que los contiene.

<Listing number="21-14" file-name="src/lib.rs" caption="Creación de un vector para que `ThreadPool` contenga los hilos">

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-14/src/lib.rs:here}}
```

</Listing>

Hemos traído `std::thread` al ámbito en el crate de biblioteca porque usamos
`thread::JoinHandle` como tipo de los elementos del vector en `ThreadPool`.

Una vez que recibimos un tamaño válido, nuestro `ThreadPool` crea un vector nuevo
que puede contener `size` elementos. La función `with_capacity` realiza la misma
tarea que `Vec::new`, pero con una diferencia importante: reserva espacio en el
vector de antemano. Como sabemos que necesitamos almacenar `size` elementos en el
vector, hacer esta reserva por adelantado es un poco más eficiente que usar
`Vec::new`, que cambia de tamaño a medida que se insertan elementos.

Cuando vuelvas a ejecutar `cargo check`, debería tener éxito.

<!-- Old headings. Do not remove or links may break. -->
<a id ="a-worker-struct-responsible-for-sending-code-from-the-threadpool-to-a-thread"></a>

#### Envío de código del `ThreadPool` a un hilo {#sending-code-from-the-threadpool-to-a-thread}

Dejamos un comentario en el bucle `for` del listado 21-14 sobre la creación de
hilos. Ahora veremos cómo creamos realmente los hilos. La biblioteca estándar
proporciona `thread::spawn` como forma de crear hilos, y `thread::spawn` espera
recibir algo de código que el hilo debe ejecutar en cuanto se crea. Sin embargo,
en nuestro caso queremos crear los hilos y hacer que _esperen_ código que
enviaremos más adelante. La implementación de hilos de la biblioteca estándar no
incluye ninguna forma de hacerlo; tenemos que implementarlo manualmente.

Implementaremos este comportamiento introduciendo, entre el `ThreadPool` y los
hilos, una nueva estructura de datos que gestionará este nuevo comportamiento.
Llamaremos a esta estructura de datos _Worker_, un término habitual en las
implementaciones de grupos de hilos. El `Worker` recoge el código que hay que ejecutar y
lo ejecuta en su hilo.

Piensa en las personas que trabajan en la cocina de un restaurante: los
trabajadores esperan a que lleguen pedidos de los clientes y luego se encargan de
tomar esos pedidos y prepararlos.

En lugar de almacenar un vector de instancias de `JoinHandle<()>` en el grupo de
hilos, almacenaremos instancias de la estructura `Worker`. Cada `Worker`
almacenará una única instancia de `JoinHandle<()>`. Después, implementaremos un
método en `Worker` que recibirá una clausura con el código que hay que ejecutar y
la enviará al hilo que ya se está ejecutando para que la ejecute. También
daremos a cada `Worker` un `id` para poder distinguir entre las distintas
instancias de `Worker` del grupo al registrar mensajes o depurar.

Este es el nuevo proceso que ocurrirá cuando creemos un `ThreadPool`.
Implementaremos el código que envía la clausura al hilo después de configurar
`Worker` de esta manera:

1. Define una estructura `Worker` que contenga un `id` y un `JoinHandle<()>`.
2. Cambia `ThreadPool` para que contenga un vector de instancias de `Worker`.
3. Define una función `Worker::new` que reciba un `id` numérico y devuelva una
   instancia de `Worker` que contenga el `id` y un hilo generado con una clausura
   vacía.
4. En `ThreadPool::new`, usa el contador del bucle `for` para generar un `id`,
   crea un `Worker` nuevo con ese `id` y almacena el `Worker` en el vector.

Si te apetece un desafío, intenta implementar estos cambios por tu cuenta antes
de mirar el código del listado 21-15.

¿Listo? Aquí tienes el listado 21-15, con una forma de hacer las modificaciones
anteriores.

<Listing number="21-15" file-name="src/lib.rs" caption="Modificación de `ThreadPool` para que contenga instancias de `Worker` en lugar de hilos directamente">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-15/src/lib.rs:here}}
```

</Listing>

Hemos cambiado el nombre del campo de `ThreadPool` de `threads` a `workers`
porque ahora contiene instancias de `Worker` en lugar de instancias de
`JoinHandle<()>`. Usamos el contador del bucle `for` como argumento para
`Worker::new`, y almacenamos cada `Worker` nuevo en el vector llamado `workers`.

El código externo (como nuestro servidor en _src/main.rs_) no necesita conocer
los detalles de implementación sobre cómo se usa una estructura `Worker` dentro
de `ThreadPool`, así que hacemos que la estructura `Worker` y su función `new`
sean privadas. La función `Worker::new` usa el `id` que le damos y almacena una
instancia de `JoinHandle<()>` que se crea generando un hilo nuevo con una
clausura vacía.

> Nota: Si el sistema operativo no puede crear un hilo porque no hay suficientes
> recursos del sistema, `thread::spawn` entrará en panic. Eso hará que todo
> nuestro servidor entre en panic, aunque la creación de algunos hilos pueda
> tener éxito. Por simplicidad, este comportamiento está bien, pero en una
> implementación de grupo de hilos para producción probablemente querrías usar
> [`std::thread::Builder`][builder]<!-- ignore --> y su método
> [`spawn`][builder-spawn]<!-- ignore -->, que devuelve `Result`, en su lugar.

Este código compilará y almacenará el número de instancias de `Worker` que
especificamos como argumento para `ThreadPool::new`. Pero _todavía_ no estamos
procesando la clausura que recibimos en `execute`. Veamos cómo hacerlo a
continuación.

#### Envío de solicitudes a los hilos mediante canales {#sending-requests-to-threads-via-channels}

El siguiente problema que abordaremos es que las clausuras que se pasan a
`thread::spawn` no hacen absolutamente nada. Por ahora, el método `execute`
recibe la clausura que queremos ejecutar. Pero necesitamos darle a
`thread::spawn` una clausura para ejecutar cuando creamos cada `Worker` durante
la creación del `ThreadPool`.

Queremos que las estructuras `Worker` que acabamos de crear obtengan de una cola
mantenida en el `ThreadPool` el código que hay que ejecutar y lo envíen a su hilo
para que lo ejecute.

Los canales que aprendimos en el capítulo 16 —una forma sencilla de comunicar dos
hilos— serían perfectos para este caso. Usaremos un canal como cola de trabajos,
y `execute` enviará un trabajo desde el `ThreadPool` a las instancias de
`Worker`, que enviarán el trabajo a su hilo. Este es el plan:

1. El `ThreadPool` creará un canal y conservará el transmisor.
2. Cada `Worker` conservará el receptor.
3. Crearemos una nueva estructura `Job` que contendrá las clausuras que queremos
   enviar por el canal.
4. El método `execute` enviará el trabajo que quiere ejecutar a través del
   transmisor.
5. En su hilo, el `Worker` recorrerá su receptor en un bucle y ejecutará las
   clausuras de los trabajos que reciba.

Empecemos creando un canal en `ThreadPool::new` y conservando el transmisor en
la instancia de `ThreadPool`, como se muestra en el listado 21-16. La estructura
`Job` no contiene nada por ahora, pero será el tipo de elemento que enviamos por
el canal.

<Listing number="21-16" file-name="src/lib.rs" caption="Modificación de `ThreadPool` para almacenar el transmisor de un canal que transmite instancias de `Job`">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-16/src/lib.rs:here}}
```

</Listing>

En `ThreadPool::new`, creamos nuestro canal nuevo y hacemos que el grupo conserve
el transmisor. Esto compilará correctamente.

Intentemos pasar un receptor del canal a cada `Worker` mientras el grupo de
hilos crea el canal. Sabemos que queremos usar el receptor en el hilo que generan
las instancias de `Worker`, así que haremos referencia al parámetro `receiver` en
la clausura. El código del listado 21-17 todavía no compilará del todo.

<Listing number="21-17" file-name="src/lib.rs" caption="Paso del receptor a cada `Worker`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-17/src/lib.rs:here}}
```

</Listing>

Hemos hecho algunos cambios pequeños y sencillos: pasamos el receptor a
`Worker::new` y luego lo usamos dentro de la clausura.

Cuando intentamos comprobar este código, obtenemos este error:

```console
{{#include ../listings/ch21-web-server/listing-21-17/output.txt}}
```

El código está intentando pasar `receiver` a varias instancias de `Worker`. Esto
no funcionará, como recordarás del capítulo 16: la implementación de canales que
proporciona Rust es de múltiples _productores_ y un único _consumidor_. Esto
significa que no podemos simplemente clonar el extremo receptor del canal para
corregir este código. Tampoco queremos enviar un mensaje varias veces a varios
consumidores; queremos una única lista de mensajes con varias instancias de
`Worker`, de modo que cada mensaje se procese una sola vez.

Además, extraer un trabajo de la cola del canal implica mutar el `receiver`, así
que los hilos necesitan una forma segura de compartir y modificar `receiver`; de
lo contrario, podríamos tener condiciones de carrera (como vimos en el capítulo
16).

Recuerda los punteros inteligentes seguros entre hilos que vimos en el capítulo
16: para compartir la propiedad entre varios hilos y permitir que los hilos muten
el valor, necesitamos usar `Arc<Mutex<T>>`. El tipo `Arc` permitirá que varias
instancias de `Worker` posean el receptor, y `Mutex` garantizará que solo un
`Worker` obtenga un trabajo del receptor a la vez. El listado 21-18 muestra los
cambios que debemos hacer.

<Listing number="21-18" file-name="src/lib.rs" caption="Uso de `Arc` y `Mutex` para compartir el receptor entre las instancias de `Worker`">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-18/src/lib.rs:here}}
```

</Listing>

En `ThreadPool::new`, colocamos el receptor dentro de un `Arc` y un `Mutex`. Para
cada `Worker` nuevo, clonamos el `Arc` para incrementar el conteo de referencias,
de modo que las instancias de `Worker` puedan compartir la propiedad del
receptor.

¡Con estos cambios, el código compila! ¡Ya casi lo tenemos!

#### Implementación del método `execute` {#implementing-the-execute-method}

Implementemos por fin el método `execute` en `ThreadPool`. También cambiaremos
`Job` de una estructura a un alias de tipo para un objeto trait que represente el
tipo de clausura que recibe `execute`. Como se explicó en la sección [«Sinónimos
de tipos y alias de tipos»][type-aliases]<!-- ignore --> del capítulo 20, los
alias de tipo nos permiten acortar los tipos largos para que sean más fáciles de
usar. Mira el listado 21-19.

<Listing number="21-19" file-name="src/lib.rs" caption="Creación de un alias de tipo `Job` para un `Box` que contiene cada clausura y posterior envío del trabajo por el canal">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-19/src/lib.rs:here}}
```

</Listing>

Después de crear un nuevo `Job` a partir de la clausura que recibimos en
`execute`, enviamos ese trabajo por el extremo de envío del canal. Llamamos a
`unwrap` sobre `send` para el caso de que el envío falle. Esto podría ocurrir
si, por ejemplo, hacemos que todos nuestros hilos dejen de ejecutarse, lo que
significa que el extremo receptor ha dejado de recibir mensajes nuevos. Por el
momento, no podemos hacer que nuestros hilos dejen de ejecutarse: nuestros hilos
siguen ejecutándose mientras exista el grupo. La razón por la que usamos `unwrap`
es que sabemos que el caso de fallo no ocurrirá, pero el compilador no lo sabe.

¡Pero aún no hemos terminado! En el `Worker`, la clausura que pasamos a
`thread::spawn` todavía solo _hace referencia_ al extremo receptor del canal. En
su lugar, necesitamos que la clausura se ejecute en un bucle infinito, pidiendo
un trabajo al extremo receptor del canal y ejecutándolo cuando lo reciba.
Hagamos en `Worker::new` el cambio que se muestra en el listado 21-20.

<Listing number="21-20" file-name="src/lib.rs" caption="Recepción y ejecución de los trabajos en el hilo de la instancia de `Worker`">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-20/src/lib.rs:here}}
```

</Listing>

Aquí, primero llamamos a `lock` sobre el `receiver` para adquirir el mutex y
luego llamamos a `unwrap` para provocar un panic si hay algún error. Adquirir un
bloqueo podría fallar si el mutex está en un estado _envenenado_, lo que puede
ocurrir si algún otro hilo entró en panic mientras tenía el bloqueo en lugar de
liberarlo. En esta situación, llamar a `unwrap` para que este hilo entre en panic
es la acción correcta. No dudes en cambiar este `unwrap` por un `expect` con un
mensaje de error que tenga sentido para ti.

Si obtenemos el bloqueo del mutex, llamamos a `recv` para recibir un `Job` del
canal. Un último `unwrap` también pasa por alto cualquier error aquí, que podría
ocurrir si el hilo que tiene el transmisor se ha apagado, de forma similar a como
el método `send` devuelve `Err` si el receptor se apaga.

La llamada a `recv` bloquea, así que, si todavía no hay ningún trabajo, el hilo
actual esperará hasta que haya uno disponible. El `Mutex<T>` garantiza que solo
un hilo `Worker` a la vez intente solicitar un trabajo.

¡Nuestro grupo de hilos ya está en funcionamiento! Ejecútalo con `cargo run` y haz
algunas solicitudes:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-20
cargo run
make some requests to 127.0.0.1:7878
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
warning: field `workers` is never read
 --> src/lib.rs:7:5
  |
6 | pub struct ThreadPool {
  |            ---------- field in this struct
7 |     workers: Vec<Worker>,
  |     ^^^^^^^
  |
  = note: `#[warn(dead_code)]` on by default

warning: fields `id` and `thread` are never read
  --> src/lib.rs:48:5
   |
47 | struct Worker {
   |        ------ fields in this struct
48 |     id: usize,
   |     ^^
49 |     thread: thread::JoinHandle<()>,
   |     ^^^^^^

warning: `hello` (lib) generated 2 warnings
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 4.91s
     Running `target/debug/hello`
Worker 0 got a job; executing.
Worker 2 got a job; executing.
Worker 1 got a job; executing.
Worker 3 got a job; executing.
Worker 0 got a job; executing.
Worker 2 got a job; executing.
Worker 1 got a job; executing.
Worker 3 got a job; executing.
Worker 0 got a job; executing.
Worker 2 got a job; executing.
```

¡Éxito! Ahora tenemos un grupo de hilos que atiende las conexiones de forma
asíncrona. Nunca se crean más de cuatro hilos, así que nuestro sistema no se
sobrecargará si el servidor recibe muchas solicitudes. Si hacemos una solicitud a
_/sleep_, el servidor podrá atender otras solicitudes haciendo que otro hilo las
ejecute.

> Nota: Si abres _/sleep_ en varias ventanas del navegador simultáneamente, es
> posible que se carguen de una en una en intervalos de cinco segundos. Algunos
> navegadores web ejecutan varias instancias de la misma solicitud de forma
> secuencial por motivos de caché. Esta limitación no la causa nuestro servidor
> web.

Este es un buen momento para detenerse y considerar cómo sería el código de los
listados 21-18, 21-19 y 21-20 si usáramos _futures_ en lugar de una clausura
para el trabajo que hay que hacer. ¿Qué tipos cambiarían? ¿En qué se
diferenciarían las firmas de los métodos, si es que cambiarían? ¿Qué partes del
código seguirían igual?

Después de aprender sobre el bucle `while let` en los capítulos 17 y 19, quizá te
preguntes por qué no escribimos el código del hilo `Worker` como se muestra en el
listado 21-21.

<Listing number="21-21" file-name="src/lib.rs" caption="Una implementación alternativa de `Worker::new` con `while let`">

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-21/src/lib.rs:here}}
```

</Listing>

Este código compila y se ejecuta, pero no produce el comportamiento deseado de
los hilos: una solicitud lenta seguirá haciendo que otras solicitudes esperen
para ser procesadas. La razón es un tanto sutil: la estructura `Mutex` no tiene
un método `unlock` público porque la propiedad del bloqueo se basa en el tiempo
de vida del `MutexGuard<T>` dentro del `LockResult<MutexGuard<T>>` que devuelve
el método `lock`. En tiempo de compilación, el _borrow checker_ puede entonces
imponer la regla de que no se puede acceder a un recurso protegido por un `Mutex`
a menos que tengamos el bloqueo. Sin embargo, esta implementación también puede
provocar que el bloqueo se mantenga más tiempo del previsto si no tenemos en
cuenta el tiempo de vida del `MutexGuard<T>`.

El código del listado 21-20, que usa `let job =
receiver.lock().unwrap().recv().unwrap();`, funciona porque, con `let`, los
valores temporales usados en la expresión del lado derecho del signo igual se
liberan inmediatamente cuando termina la sentencia `let`. Sin embargo, `while
let` (y `if let` y `match`) no libera los valores temporales hasta el final del
bloque asociado. En el listado 21-21, el bloqueo se mantiene durante toda la
llamada a `job()`, lo que significa que otras instancias de `Worker` no pueden
recibir trabajos.

[type-aliases]: ch20-03-advanced-types.html#type-synonyms-and-type-aliases
[integer-types]: ch03-02-data-types.html#integer-types
[moving-out-of-closures]: ch13-01-closures.html#moving-captured-values-out-of-closures
[builder]: ../std/thread/struct.Builder.html
[builder-spawn]: ../std/thread/struct.Builder.html#method.spawn
