## Concurrencia con estado compartido {#shared-state-concurrency}

El paso de mensajes es una buena forma de manejar la concurrencia, pero no es la
única. Otro método sería que varios hilos accedieran a los mismos datos
compartidos. Considera de nuevo esta parte del eslogan de la documentación del
lenguaje Go: «No te comuniques compartiendo memoria».

¿Cómo sería comunicarse compartiendo memoria? Además, ¿por qué los partidarios
del paso de mensajes advierten que no se debe compartir la memoria?

En cierto modo, los canales de cualquier lenguaje de programación se parecen a
la propiedad única, porque una vez que transfieres un valor por un canal, ya no
debes usar ese valor. La concurrencia con memoria compartida es como la
propiedad múltiple: varios hilos pueden acceder a la misma ubicación de memoria
al mismo tiempo. Como viste en el capítulo 15, donde los punteros inteligentes
hicieron posible la propiedad múltiple, esta puede añadir complejidad porque
esos distintos propietarios necesitan gestión. El sistema de tipos y las reglas
de propiedad de Rust ayudan enormemente a que esa gestión sea correcta. Por
ejemplo, veamos los *mutex* (exclusión mutua), una de las primitivas de
concurrencia más comunes para la memoria compartida.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-mutexes-to-allow-access-to-data-from-one-thread-at-a-time"></a>

### Controlar el acceso con mutex {#controlling-access-with-mutexes}

Un *mutex* es la abreviatura de *exclusión mutua*: permite que solo un hilo
acceda a ciertos datos en un momento dado. Para acceder a los datos de un
mutex, un hilo primero debe indicar que quiere acceder solicitando el bloqueo
del mutex. El *bloqueo* es una estructura de datos que forma parte del
mutex y que lleva la cuenta de quién tiene actualmente acceso exclusivo a los
datos. Por lo tanto, se dice que el mutex *protege* los datos que contiene
mediante el sistema de bloqueo.

Los mutex tienen fama de ser difíciles de usar porque debes recordar dos reglas:

1. Debes intentar adquirir el bloqueo antes de usar los datos.
2. Cuando termines con los datos que el mutex protege, debes desbloquear el
   mutex para que otros hilos puedan adquirir el bloqueo.

Para imaginar un mutex con una analogía del mundo real, piensa en una mesa
redonda en una conferencia con un solo micrófono. Antes de hablar, cada ponente
tiene que pedir o indicar que quiere usar el micrófono. Cuando lo consigue,
puede hablar todo el tiempo que quiera y después pasar el micrófono al
siguiente ponente que pida la palabra. Si un ponente olvida pasar el micrófono
cuando termina, nadie más podrá hablar. Si la gestión del micrófono compartido
sale mal, ¡la mesa redonda no funcionará como estaba previsto!

Gestionar los mutex puede ser increíblemente complicado, y por eso tanta gente
es tan entusiasta de los canales. Sin embargo, gracias al sistema de
tipos y a las reglas de propiedad de Rust, no puedes equivocarte al bloquear y
desbloquear.

#### La API de `Mutex<T>` {#the-api-of-mutext}

Como ejemplo de cómo usar un mutex, empecemos por usarlo en un contexto de un
solo hilo, como se muestra en el listado 16-12.

<Listing number="16-12" file-name="src/main.rs" caption="Explorar la API de `Mutex<T>` en un contexto de un solo hilo por simplicidad">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-12/src/main.rs}}
```

</Listing>

Como ocurre con muchos tipos, creamos un `Mutex<T>` usando la función asociada `new`.
Para acceder a los datos que hay dentro del mutex, usamos el método `lock` para
adquirir el bloqueo. Esta llamada bloqueará el hilo actual, de modo que no podrá
hacer ningún trabajo hasta que sea nuestro turno de tener el bloqueo.

La llamada a `lock` fallaría si otro hilo que tuviera el bloqueo entrara en
panic. En ese caso, nadie podría volver a obtener el bloqueo, así que hemos
optado por usar `unwrap` y hacer que este hilo entre en panic si nos encontramos en
esa situación.

Una vez adquirido el bloqueo, podemos tratar el valor de retorno, llamado `num`
en este caso, como una referencia mutable a los datos internos. El sistema de
tipos garantiza que adquirimos un bloqueo antes de usar el valor de `m`. El tipo
de `m` es `Mutex<i32>`, no `i32`, así que *debemos* llamar a `lock` para poder
usar el valor `i32`. No podemos olvidarnos; de lo contrario, el sistema de tipos
no nos dejará acceder al `i32` interno.

La llamada a `lock` devuelve un tipo llamado `MutexGuard`, envuelto en un
`LockResult` que manejamos con la llamada a `unwrap`. El tipo `MutexGuard`
implementa `Deref` para apuntar a nuestros datos internos; el tipo también tiene
una implementación de `Drop` que libera el bloqueo automáticamente cuando un
`MutexGuard` sale del ámbito, lo que ocurre al final del ámbito interno. Como
resultado, no corremos el riesgo de olvidar liberar el bloqueo e impedir que
otros hilos usen el mutex, porque la liberación del bloqueo ocurre
automáticamente.

Después de liberar el bloqueo, podemos imprimir el valor del mutex y ver que
pudimos cambiar el `i32` interno a `6`.

<!-- Old headings. Do not remove or links may break. -->

<a id="sharing-a-mutext-between-multiple-threads"></a>

#### Acceso compartido a `Mutex<T>` {#shared-access-to-mutext}

Ahora intentemos compartir un valor entre varios hilos usando `Mutex<T>`.
Crearemos 10 hilos y haremos que cada uno incremente un contador en 1, de modo
que el contador pase de 0 a 10. El ejemplo del listado 16-13 tendrá un error de
compilación, y usaremos ese error para aprender más sobre el uso de `Mutex<T>` y
sobre cómo Rust nos ayuda a usarlo correctamente.

<Listing number="16-13" file-name="src/main.rs" caption="Diez hilos que incrementan un contador protegido por un `Mutex<T>`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-13/src/main.rs}}
```

</Listing>

Creamos una variable `counter` para guardar un `i32` dentro de un `Mutex<T>`,
como hicimos en el listado 16-12. A continuación, creamos 10 hilos iterando
sobre un rango de números. Usamos `thread::spawn` y damos a todos los hilos la
misma clausura: una que mueve el contador al hilo, adquiere un bloqueo sobre el
`Mutex<T>` llamando al método `lock` y luego suma 1 al valor del mutex. Cuando
un hilo termina de ejecutar su clausura, `num` sale del ámbito y libera el
bloqueo para que otro hilo pueda adquirirlo.

En el hilo principal, recopilamos todos los manejadores de los hilos. Luego, como
hicimos en el listado 16-2, llamamos a `join` en cada manejador para asegurarnos
de que todos los hilos terminen. En ese momento, el hilo principal adquirirá el
bloqueo e imprimirá el resultado de este programa.

Adelantamos que este ejemplo no compilaría. ¡Ahora averigüemos por qué!

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-13/output.txt}}
```

El mensaje de error indica que el valor `counter` se movió en la iteración
anterior del bucle. Rust nos dice que no podemos mover la propiedad de `counter`
a varios hilos. Corrijamos el error de compilación con el mecanismo de propiedad
múltiple que analizamos en el capítulo 15.

#### Propiedad múltiple con varios hilos {#multiple-ownership-with-multiple-threads}

En el capítulo 15, dimos un valor a varios propietarios usando el puntero
inteligente `Rc<T>` para crear un valor con conteo de referencias. Hagamos lo
mismo aquí y veamos qué pasa. Envolveremos el `Mutex<T>` en `Rc<T>` en el
listado 16-14 y clonaremos el `Rc<T>` antes de mover la propiedad al hilo.

<Listing number="16-14" file-name="src/main.rs" caption="Intentar usar `Rc<T>` para permitir que varios hilos sean propietarios del `Mutex<T>`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-14/src/main.rs}}
```

</Listing>

Una vez más, compilamos y obtenemos… ¡errores distintos! El compilador nos está
enseñando mucho:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-14/output.txt}}
```

¡Vaya, ese mensaje de error es muy extenso! Esta es la parte importante en la
que debes fijarte: `` `Rc<Mutex<i32>>` cannot be sent between threads safely ``.
El compilador también nos dice el motivo: `` the trait `Send` is not implemented
for `Rc<Mutex<i32>>` ``. Hablaremos de `Send` en la siguiente sección: es uno de
los traits que garantizan que los tipos que usamos con hilos estén pensados para
situaciones de concurrencia.

Por desgracia, `Rc<T>` no es seguro para compartir entre hilos. Cuando `Rc<T>`
gestiona el conteo de referencias, incrementa el conteo en cada llamada a
`clone` y lo reduce cuando se libera cada clon. Pero no usa ninguna primitiva de
concurrencia para asegurarse de que otro hilo no pueda interrumpir los cambios
del conteo. Esto podría dar lugar a conteos incorrectos: errores sutiles que, a
su vez, podrían provocar fugas de memoria o que un valor se libere antes de que
hayamos terminado con él. Lo que necesitamos es un tipo exactamente igual a
`Rc<T>`, pero que modifique el conteo de referencias de forma segura entre
hilos.

#### Conteo de referencias atómico con `Arc<T>` {#atomic-reference-counting-with-arct}

Por suerte, `Arc<T>` *sí* es un tipo como `Rc<T>` que se puede usar de forma
segura en situaciones de concurrencia. La *a* significa *atómico*, es decir, es
un tipo con *conteo de referencias atómico*. Los atómicos son otro tipo de
primitiva de concurrencia que no cubriremos en detalle aquí: consulta la
documentación de la biblioteca estándar sobre
[`std::sync::atomic`][atomic]<!-- ignore --> si quieres más detalles. Por ahora,
solo necesitas saber que los atómicos funcionan como los tipos primitivos, pero
se pueden compartir de forma segura entre hilos.

Entonces quizá te preguntes por qué no todos los tipos primitivos son atómicos y
por qué los tipos de la biblioteca estándar no usan `Arc<T>` internamente de
forma predeterminada. La razón es que la seguridad entre hilos
conlleva una penalización de rendimiento que solo quieres pagar cuando
realmente lo necesitas. Si solo realizas operaciones con valores dentro de un
único hilo, tu código puede ejecutarse más rápido si no tiene que imponer las
garantías que ofrecen los atómicos.

Volvamos a nuestro ejemplo: `Arc<T>` y `Rc<T>` tienen la misma API, así que
corregimos nuestro programa cambiando la línea `use`, la llamada a `new` y la
llamada a `clone`. El código del listado 16-15 por fin compilará y se ejecutará.

<Listing number="16-15" file-name="src/main.rs" caption="Usar un `Arc<T>` para envolver el `Mutex<T>` y poder compartir la propiedad entre varios hilos">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-15/src/main.rs}}
```

</Listing>

Este código imprimirá lo siguiente:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Result: 10
```

¡Lo conseguimos! Contamos de 0 a 10, lo que puede no parecer muy impresionante,
pero nos enseñó mucho sobre `Mutex<T>` y la seguridad entre hilos. También
podrías usar la estructura de este programa para realizar operaciones más
complicadas que simplemente incrementar un contador. Con esta estrategia, puedes
dividir un cálculo en partes independientes, repartir esas partes entre hilos y
luego usar un `Mutex<T>` para que cada hilo actualice el resultado final con su
parte.

Ten en cuenta que, si realizas operaciones numéricas simples, el
[módulo `std::sync::atomic` de la biblioteca estándar][atomic]<!-- ignore -->
proporciona tipos más simples que `Mutex<T>`. Estos tipos ofrecen acceso
atómico, concurrente y seguro a los tipos primitivos. En este ejemplo elegimos
usar `Mutex<T>` con un tipo primitivo para poder concentrarnos en cómo funciona
`Mutex<T>`.

<!-- Old headings. Do not remove or links may break. -->

<a id="similarities-between-refcelltrct-and-mutextarct"></a>

### Comparar `RefCell<T>`/`Rc<T>` y `Mutex<T>`/`Arc<T>` {#comparing-refcelltrct-and-mutextarct}

Habrás notado que `counter` es inmutable, pero pudimos obtener una referencia
mutable al valor que contiene; esto significa que `Mutex<T>` proporciona
mutabilidad interior, como la familia `Cell`. Del mismo modo que usamos
`RefCell<T>` en el capítulo 15 para permitirnos mutar el contenido de un
`Rc<T>`, usamos `Mutex<T>` para mutar el contenido de un `Arc<T>`.

Otro detalle que debes tener en cuenta es que Rust no puede protegerte de todo
tipo de errores lógicos cuando usas `Mutex<T>`. Recuerda del capítulo 15 que
usar `Rc<T>` conllevaba el riesgo de crear ciclos de referencias, en los que dos
valores `Rc<T>` se refieren mutuamente y provocan fugas de memoria. Del mismo
modo, `Mutex<T>` conlleva el riesgo de crear *deadlocks* (bloqueos mutuos).
Estos se producen cuando una operación necesita adquirir los bloqueos de dos
recursos y dos hilos han adquirido uno cada uno, lo que hace que se esperen
mutuamente para siempre. Si te interesan los deadlocks, prueba a crear un
programa Rust que tenga un deadlock; después, investiga estrategias para mitigar
deadlocks con mutex en cualquier lenguaje y anímate a implementarlas en Rust. La
documentación de la API de la biblioteca estándar sobre `Mutex<T>` y `MutexGuard`
ofrece información útil.

Terminaremos este capítulo hablando de los traits `Send` y `Sync` y de cómo
podemos usarlos con tipos personalizados.

[atomic]: ../std/sync/atomic/index.html
