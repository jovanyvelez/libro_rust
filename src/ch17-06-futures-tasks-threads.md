## Todo junto: futures, tareas e hilos {#putting-it-all-together-futures-tasks-and-threads}

Como vimos en el [capítulo 16][ch16]<!-- ignore -->, los hilos proporcionan un
enfoque para la concurrencia. En este capítulo hemos visto otro enfoque: usar
la asincronía con futures y streams. Si te preguntas cuándo elegir un método u
otro, la respuesta es: ¡depende! Y en muchos casos, la elección no es hilos _o_
asincronía, sino hilos _y_ asincronía.

Muchos sistemas operativos ofrecen modelos de concurrencia basados en hilos
desde hace décadas, y por eso muchos lenguajes de programación los admiten. Sin
embargo, estos modelos no están exentos de compromisos. En muchos sistemas
operativos, usan bastante memoria por cada hilo. Además, los hilos solo son una
opción cuando tu sistema operativo y tu hardware los admiten. A diferencia de
las computadoras de escritorio y móviles convencionales, algunos sistemas
embebidos no tienen sistema operativo, así que tampoco tienen hilos.

El modelo asíncrono ofrece un conjunto de compromisos diferente y, en última
instancia, complementario. En el modelo asíncrono, las operaciones concurrentes
no requieren sus propios hilos. En su lugar, pueden ejecutarse en tareas, como
cuando usamos `trpl::spawn_task` para iniciar trabajo desde una función
síncrona en la sección de streams. Una tarea es similar a un hilo, pero, en
lugar de estar gestionada por el sistema operativo, la gestiona código de
biblioteca: el runtime.

Hay una razón por la que las API para lanzar hilos y lanzar tareas son tan
similares. Los hilos actúan como un límite para conjuntos de operaciones
síncronas; la concurrencia es posible _entre_ hilos. Las tareas actúan como un
límite para conjuntos de operaciones _asíncronas_; la concurrencia es posible
tanto _entre_ tareas como _dentro_ de ellas, porque una tarea puede alternar
entre futures en su cuerpo. Por último, los futures son la unidad de
concurrencia más granular de Rust, y cada future puede representar un árbol de
otros futures. El runtime —en concreto, su ejecutor— gestiona las tareas, y las
tareas gestionan los futures. En ese sentido, las tareas son similares a hilos
ligeros gestionados por el runtime, con capacidades adicionales que provienen
de que los gestione un runtime en lugar del sistema operativo.

Esto no significa que las tareas asíncronas siempre sean mejores que los hilos
(ni al revés). En cierto modo, la concurrencia con hilos es un modelo de
programación más sencillo que la concurrencia con `async`. Eso puede ser una
fortaleza o una debilidad. Los hilos son, en cierto modo, un mecanismo de
«lanzar y olvidar»; no tienen un equivalente nativo a un future, así que
simplemente se ejecutan hasta completarse sin ser interrumpidos, salvo por el
propio sistema operativo.

Y resulta que los hilos y las tareas a menudo funcionan muy bien juntos, porque
las tareas pueden moverse entre hilos (al menos en algunos runtimes).
¡De hecho, internamente, el runtime que hemos estado usando —incluidas las
funciones `spawn_blocking` y `spawn_task`— es multihilo de forma predeterminada!
Muchos runtimes usan un enfoque llamado _work stealing_ (robo de trabajo) para
mover tareas entre hilos de forma transparente, según cómo se estén utilizando
los hilos en ese momento, con el fin de mejorar el rendimiento general del
sistema.
Ese enfoque requiere en realidad hilos _y_ tareas y, por lo tanto, futures.

Cuando pienses en qué método usar en cada caso, ten en cuenta estas reglas
prácticas:

- Si el trabajo es _muy paralelizable_ (es decir, está limitado por la CPU),
  como procesar muchos datos donde cada parte se puede procesar por separado,
  los hilos son una mejor opción.
- Si el trabajo es _muy concurrente_ (es decir, está limitado por E/S), como
  gestionar mensajes de varias fuentes distintas que pueden llegar a
  intervalos o velocidades distintas, la asincronía es una mejor opción.

Y si necesitas tanto paralelismo como concurrencia, no tienes que elegir entre
hilos y asincronía. Puedes usarlos juntos libremente, dejando que cada uno
desempeñe el papel que mejor se le da. Por ejemplo, el listado 17-25 muestra un
ejemplo bastante común de esta mezcla en código Rust del mundo real.

<Listing number="17-25" caption="Enviar mensajes con código bloqueante en un hilo y esperar los mensajes en un bloque asíncrono" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-25/src/main.rs:all}}
```

</Listing>

Empezamos creando un canal asíncrono y luego lanzamos un hilo que toma la
propiedad del extremo emisor del canal con la palabra clave `move`. Dentro del
hilo, enviamos los números del 1 al 10, durmiendo un segundo entre cada uno. Por
último, ejecutamos un future creado con un bloque asíncrono pasado a
`trpl::block_on`, tal como hemos hecho a lo largo del capítulo. En ese future,
esperamos esos mensajes, igual que en los otros ejemplos de paso de mensajes
que hemos visto.

Para volver al escenario con el que abrimos el capítulo, imagina ejecutar un
conjunto de tareas de codificación de video con un hilo dedicado (porque la
codificación de video está limitada por el cómputo), pero notificar a la
interfaz de usuario que esas operaciones han terminado mediante un canal
asíncrono. Hay innumerables ejemplos de este tipo de combinaciones en casos de
uso del mundo real.

## Resumen {#summary}

Esta no es la última vez que verás concurrencia en este libro. El proyecto del
[capítulo 21][ch21]<!-- ignore --> aplicará estos conceptos en una situación
más realista que los ejemplos más sencillos que hemos analizado aquí y
comparará de forma más directa la resolución de problemas con hilos frente a
tareas y futures.

Independientemente del enfoque que elijas, Rust te da las herramientas que
necesitas para escribir código concurrente seguro y rápido, ya sea para un
servidor web de alto rendimiento o para un sistema operativo embebido.

A continuación, hablaremos de formas idiomáticas de modelar problemas y
estructurar soluciones a medida que tus programas de Rust se hacen más grandes.
Además, analizaremos cómo se relacionan los modismos de Rust con los que quizá
conozcas de la programación orientada a objetos.

[ch16]: ch16-00-concurrency.html
[combining-futures]: ch17-03-more-futures.html#building-our-own-async-abstractions
[streams]: ch17-04-streams.html#composing-streams
[ch21]: ch21-00-final-project-a-web-server.html
