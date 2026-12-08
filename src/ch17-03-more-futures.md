
<!-- Old headings. Do not remove or links may break. -->

<a id="yielding"></a>

### Ceder el control al runtime {#yielding-control-to-the-runtime}

Recuerda que, como vimos en la sección [«Nuestro primer programa
asíncrono»][async-program]<!-- ignore -->, en cada punto de espera Rust le da
al runtime la oportunidad de pausar la tarea y cambiar a otra si el future que
se está esperando no está listo. Lo inverso también es cierto: Rust _solo_
pausa los bloques asíncronos y devuelve el control al runtime en un punto de
espera. Todo lo que hay entre puntos de espera es síncrono.

Eso significa que, si haces una gran cantidad de trabajo en un bloque asíncrono
sin un punto de espera, ese future impedirá que cualquier otro future avance. A
veces oirás decir que un future _provoca inanición_ en otros futures. En algunos
casos, puede que no sea un gran problema. Sin embargo, si estás haciendo algún
tipo de
configuración costosa o trabajo de larga duración, o si tienes un future que
seguirá realizando una tarea concreta indefinidamente, tendrás que pensar cuándo
y dónde devolver el control al runtime.

Simulemos una operación de larga duración para ilustrar el problema de la
inanición y luego veamos cómo resolverlo. El listado 17-14 presenta una función
`slow`.

<Listing number="17-14" caption="Usar `thread::sleep` para simular operaciones lentas" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-14/src/main.rs:slow}}
```

</Listing>

Este código usa `std::thread::sleep` en lugar de `trpl::sleep` para que llamar a
`slow` bloquee el hilo actual durante un número determinado de milisegundos.
Podemos usar `slow` para representar operaciones del mundo real que son a la vez
de larga duración y bloqueantes.

En el listado 17-15, usamos `slow` para emular este tipo de trabajo limitado por
la CPU en un par de futures.

<Listing number="17-15" caption="Llamar a la función `slow` para simular operaciones lentas" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-15/src/main.rs:slow-futures}}
```

</Listing>

Cada future devuelve el control al runtime solo _después_ de llevar a cabo
varias operaciones lentas. Si ejecutas este código, verás esta salida:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-15/
cargo run
copy just the output
-->

```text
'a' started.
'a' ran for 30ms
'a' ran for 10ms
'a' ran for 20ms
'b' started.
'b' ran for 75ms
'b' ran for 10ms
'b' ran for 15ms
'b' ran for 350ms
'a' finished.
```

Como en el listado 17-5, donde usamos `trpl::select` para hacer competir futures
que obtenían dos URL, `select` sigue terminando en cuanto `a` termina. Sin
embargo, no hay intercalación entre las llamadas a `slow` de los dos futures.
El future `a` hace todo su trabajo hasta que se espera la llamada a
`trpl::sleep`; luego, el future `b` hace todo su trabajo hasta que se espera su
propia llamada a `trpl::sleep`; y, por último, el future `a` se completa. Para
permitir que ambos futures avancen entre sus tareas lentas, necesitamos puntos
de espera para poder devolver el control al runtime. ¡Eso significa que
necesitamos algo que podamos esperar!

Ya podemos ver este tipo de cesión del control en el listado 17-15: si
quitáramos el `trpl::sleep` al final del future `a`, este se completaría sin que
el future `b` se ejecutara _en absoluto_. Intentemos usar la función
`trpl::sleep` como punto de partida para permitir que las operaciones se turnen
para avanzar, como se muestra en el listado 17-16.

<Listing number="17-16" caption="Usar `trpl::sleep` para que las operaciones se turnen para avanzar" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-16/src/main.rs:here}}
```

</Listing>

Hemos añadido llamadas a `trpl::sleep` con puntos de espera entre cada llamada a
`slow`. Ahora el trabajo de los dos futures se intercala:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-16
cargo run
copy just the output
-->

```text
'a' started.
'a' ran for 30ms
'b' started.
'b' ran for 75ms
'a' ran for 10ms
'b' ran for 10ms
'a' ran for 20ms
'b' ran for 15ms
'a' finished.
```

El future `a` todavía se ejecuta un poco antes de ceder el control a `b`, porque
llama a `slow` antes de llamar a `trpl::sleep`, pero, después de eso, los
futures se alternan cada vez que uno de ellos alcanza un punto de espera. En
este caso, lo hemos hecho después de cada llamada a `slow`, pero podríamos
dividir el trabajo de la forma que nos parezca más sensata.

Sin embargo, en realidad no queremos _dormir_ aquí: queremos avanzar lo más
rápido posible. Solo necesitamos devolver el control al runtime. Podemos hacerlo
directamente, usando la función `trpl::yield_now`. En el listado 17-17,
reemplazamos todas esas llamadas a `trpl::sleep` por `trpl::yield_now`.

<Listing number="17-17" caption="Usar `yield_now` para que las operaciones se turnen para avanzar" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-17/src/main.rs:yields}}
```

</Listing>

Este código deja más clara la intención real y puede ser significativamente más
rápido que usar `sleep`, porque los temporizadores como el que usa `sleep` a
menudo tienen límites en su granularidad. La versión de `sleep` que estamos
usando, por ejemplo, siempre dormirá al menos un milisegundo, incluso si le
pasamos una `Duration` de un nanosegundo. De nuevo, las computadoras modernas
son _rápidas_: ¡pueden hacer mucho en un milisegundo!

Esto significa que la asincronía puede ser útil incluso para tareas limitadas
por el cómputo, según lo que esté haciendo el resto de tu programa, porque
proporciona una herramienta útil para estructurar las relaciones entre distintas
partes del programa (aunque a costa de la sobrecarga de la máquina de estados
asíncrona). Esta es una forma de _multitarea cooperativa_, en la que cada future
tiene la capacidad de decidir cuándo cede el control mediante puntos de espera.
Por lo tanto, cada future también tiene la responsabilidad de evitar bloquearse
durante demasiado tiempo. ¡En algunos sistemas operativos embebidos basados en
Rust, esta es la _única_ forma de multitarea!

En código del mundo real, por supuesto, normalmente no alternarás llamadas a
funciones con puntos de espera en cada línea. Aunque ceder el control de esta
forma es relativamente económico, no es gratuito. En muchos casos, intentar
dividir una tarea limitada por el cómputo podría hacerla mucho más lenta, así
que a veces es mejor para el rendimiento _general_ dejar que una operación se
bloquee brevemente. Mide siempre para ver cuáles son los cuellos de botella de
rendimiento reales de tu código. No obstante, es importante tener presente la
dinámica subyacente si _estás_ viendo que una gran cantidad de trabajo ocurre
en serie cuando esperabas que ocurriera de forma concurrente.

### Construir nuestras propias abstracciones asíncronas {#building-our-own-async-abstractions}

También podemos componer futures entre sí para crear patrones nuevos. Por
ejemplo, podemos construir una función `timeout` con bloques de construcción
asíncronos que ya tenemos. Cuando terminemos, el resultado será otro bloque de
construcción que podríamos usar para crear aún más abstracciones asíncronas.

El listado 17-18 muestra cómo esperaríamos que funcionara este `timeout` con un
future lento.

<Listing number="17-18" caption="Usar nuestro `timeout` imaginario para ejecutar una operación lenta con un límite de tiempo" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-18/src/main.rs:here}}
```

</Listing>

¡Implementémoslo! Para empezar, pensemos en la API de `timeout`:

- Debe ser una función asíncrona en sí misma para que podamos esperarla.
- Su primer parámetro debe ser un future que ejecutar. Podemos hacerlo genérico
  para que funcione con cualquier future.
- Su segundo parámetro será el tiempo máximo de espera. Si usamos una `Duration`,
  será fácil pasarla a `trpl::sleep`.
- Debe devolver un `Result`. Si el future se completa correctamente, el `Result`
  será `Ok` con el valor producido por el future. Si el tiempo de espera se
  agota primero, el `Result` será `Err` con la duración que se estuvo esperando.

El listado 17-19 muestra esta declaración.

<!-- This is not tested because it intentionally does not compile. -->

<Listing number="17-19" caption="Definir la firma de `timeout`" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-19/src/main.rs:declaration}}
```

</Listing>

Eso satisface nuestros objetivos para los tipos. Ahora pensemos en el
_comportamiento_ que necesitamos: queremos hacer competir el future recibido
contra la duración. Podemos usar `trpl::sleep` para crear un future
temporizador a partir de la duración y usar `trpl::select` para ejecutar ese
temporizador junto con el future que pasa quien llama.

En el listado 17-20, implementamos `timeout` con una coincidencia de patrones
sobre el resultado de esperar `trpl::select`.

<Listing number="17-20" caption="Definir `timeout` con `select` y `sleep`" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-20/src/main.rs:implementation}}
```

</Listing>

La implementación de `trpl::select` no es equitativa: siempre sondea los
argumentos en el orden en que se pasan (otras implementaciones de `select`
eligen al azar qué argumento sondear primero). Por lo tanto, pasamos
`future_to_try` a `select` en primer lugar para que tenga la oportunidad de
completarse incluso si `max_time` es una duración muy corta. Si `future_to_try`
termina primero, `select` devolverá `Left` con la salida de `future_to_try`. Si
`timer` termina primero, `select` devolverá `Right` con la salida del
temporizador, `()`.

Si `future_to_try` tiene éxito y obtenemos un `Left(output)`, devolvemos
`Ok(output)`. Si, en cambio, se agota el temporizador de espera y obtenemos un
`Right(())`, ignoramos el `()` con `_` y devolvemos `Err(max_time)`.

Con eso, tenemos un `timeout` funcional construido a partir de otros dos
componentes auxiliares asíncronos. Si ejecutamos nuestro código, imprimirá el
modo de fallo después del tiempo de espera:

```text
Failed after 2 seconds
```

Como los futures se componen con otros futures, puedes construir herramientas
realmente potentes usando bloques de construcción asíncronos más pequeños. Por
ejemplo, puedes usar este mismo enfoque para combinar tiempos de espera con
reintentos y, a su vez, usarlos con operaciones como llamadas de red (como las
del listado 17-5).

En la práctica, normalmente trabajarás directamente con `async` y `await` y, de
forma secundaria, con funciones como `select` y macros como `join!` para
controlar cómo se ejecutan los futures más externos.

Hemos visto varias formas de trabajar con múltiples futures al mismo tiempo. A
continuación, veremos cómo trabajar con múltiples futures en secuencia a lo
largo del tiempo mediante _streams_.

[async-program]: ch17-01-futures-and-syntax.html#our-first-async-program
