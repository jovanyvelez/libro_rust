<!-- Old headings. Do not remove or links may break. -->

<a id="digging-into-the-traits-for-async"></a>

## Un análisis más detallado de los traits para la asincronía {#a-closer-look-at-the-traits-for-async}

A lo largo del capítulo, hemos usado los traits `Future`, `Stream` y
`StreamExt` de diversas formas. Hasta ahora, sin embargo, hemos evitado
profundizar demasiado en los detalles de cómo funcionan o cómo encajan entre
sí, lo cual está bien la mayor parte del tiempo para tu trabajo diario con
Rust. No obstante, a veces te encontrarás con situaciones en las que necesitarás
entender algunos detalles más de estos traits, junto con el tipo `Pin` y el
trait `Unpin`. En esta sección, profundizaremos lo justo para ayudarte en esos
escenarios, y dejaremos el análisis _realmente_ profundo para otra
documentación.

<!-- Old headings. Do not remove or links may break. -->

<a id="future"></a>

### El trait `Future` {#the-future-trait}

Empecemos analizando con más detalle cómo funciona el trait `Future`. Así lo
define Rust:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

pub trait Future {
    type Output;

    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;
}
```

Esa definición del trait incluye varios tipos nuevos y también algo de sintaxis
que no hemos visto antes, así que repasemos la definición pieza por pieza.

En primer lugar, el tipo asociado `Output` de `Future` indica a qué se resuelve
el future. Esto es análogo al tipo asociado `Item` del trait `Iterator`. En
segundo lugar, `Future` tiene el método `poll`, que recibe una referencia `Pin`
especial para su parámetro `self` y una referencia mutable a un tipo `Context`,
y devuelve un `Poll<Self::Output>`. Hablaremos más de `Pin` y `Context` en un
momento. Por ahora, centrémonos en lo que devuelve el método, el tipo
`Poll`:

```rust
pub enum Poll<T> {
    Ready(T),
    Pending,
}
```

Este tipo `Poll` es similar a un `Option`. Tiene una variante que contiene un
valor, `Ready(T)`, y otra que no, `Pending`. Sin embargo, ¡`Poll` significa algo
bastante distinto de `Option`! La variante `Pending` indica que el future
todavía tiene trabajo por hacer, así que quien llama tendrá que comprobarlo de
nuevo más tarde. La variante `Ready` indica que el `Future` ha terminado su
trabajo y el valor `T` está disponible.

> Nota: Es raro necesitar llamar a `poll` directamente, pero si de verdad
> necesitas hacerlo, ten en cuenta que, con la mayoría de los futures, quien
> llama no debería volver a llamar a `poll` después de que el future haya
> devuelto `Ready`. Muchos futures provocarán un panic si se vuelven a sondear
> después de estar listos. Los futures que es seguro volver a sondear lo dicen
> explícitamente en su documentación. Esto es similar al comportamiento de
> `Iterator::next`.

Cuando ves código que usa `await`, Rust lo compila internamente en código que
llama a `poll`. Si vuelves al listado 17-4, donde imprimimos el título de la
página de una sola URL una vez resuelta, verás que Rust lo compila en algo
parecido (aunque no exactamente igual) a esto:

```rust,ignore
match page_title(url).poll() {
    Ready(page_title) => match page_title {
        Some(title) => println!("The title for {url} was {title}"),
        None => println!("{url} had no title"),
    }
    Pending => {
        // But what goes here?
    }
}
```

¿Qué deberíamos hacer cuando el future sigue en `Pending`? Necesitamos alguna
forma de intentarlo otra vez, y otra, y otra, hasta que el future esté por fin
listo. En otras palabras, necesitamos un bucle:

```rust,ignore
let mut page_title_fut = page_title(url);
loop {
    match page_title_fut.poll() {
        Ready(value) => match page_title {
            Some(title) => println!("The title for {url} was {title}"),
            None => println!("{url} had no title"),
        }
        Pending => {
            // continue
        }
    }
}
```

Sin embargo, si Rust lo compilara exactamente en ese código, cada `await` sería
bloqueante, ¡exactamente lo contrario de lo que buscábamos! En su lugar, Rust
garantiza que el bucle pueda ceder el control a algo que pueda pausar el
trabajo en este future para ocuparse de otros futures y luego comprobar este de
nuevo más adelante. Como hemos visto, ese algo es un runtime asíncrono, y esta
labor de planificación y coordinación es una de sus principales funciones.

En la sección [«Enviar datos entre dos tareas con paso de
mensajes»][message-passing]<!-- ignore -->, describimos la espera sobre
`rx.recv`. La llamada a `recv` devuelve un future, y esperar el future lo
sondea. Observamos que un runtime pausará el future hasta que esté listo con
`Some(message)` o con `None` cuando el canal se cierre. Con nuestra comprensión
más profunda del trait `Future`, y en concreto de `Future::poll`, podemos ver
cómo funciona. El runtime sabe que el future no está listo cuando este devuelve
`Poll::Pending`. A la inversa, el runtime sabe que el future _sí_ está listo y
lo avanza cuando `poll` devuelve `Poll::Ready(Some(message))` o
`Poll::Ready(None)`.

Los detalles exactos de cómo lo hace un runtime quedan fuera del alcance de
este libro, pero lo esencial es comprender la mecánica básica de los futures:
un runtime _sondea_ cada future del que es responsable y lo vuelve a pausar
cuando aún no está listo.

<!-- Old headings. Do not remove or links may break. -->

<a id="pinning-and-the-pin-and-unpin-traits"></a>
<a id="the-pin-and-unpin-traits"></a>

### El tipo `Pin` y el trait `Unpin` {#the-pin-type-and-the-unpin-trait}

En el listado 17-13, usamos la macro `trpl::join!` para esperar tres futures.
Sin embargo, es común tener una colección, como un vector, con una cantidad de
futures que no se conocerá hasta el momento de la ejecución. Cambiemos el
listado 17-13 por el código del listado 17-23, que coloca los tres futures en
un vector y, en su lugar, llama a la función `trpl::join_all`, que todavía no
compilará.

<Listing number="17-23" caption="Esperar futures en una colección"  file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-23/src/main.rs:here}}
```

</Listing>

Colocamos cada future dentro de un `Box` para convertirlos en _objetos trait_,
tal como hicimos en la sección «Devolver errores desde `run`» del capítulo 12.
(Trataremos los objetos trait en detalle en el capítulo 18.) Usar objetos trait
nos permite tratar cada uno de los futures anónimos producidos por estos tipos
como el mismo tipo, porque todos implementan el trait `Future`.

Esto podría sorprenderte. Después de todo, ninguno de los bloques asíncronos
devuelve nada, así que cada uno produce un `Future<Output = ()>`. Recuerda, sin
embargo, que `Future` es un trait y que el compilador crea una enumeración
única para cada bloque asíncrono, incluso cuando tienen tipos de salida
idénticos. Del mismo modo que no puedes poner dos estructuras escritas a mano
diferentes en un `Vec`, no puedes mezclar enumeraciones generadas por el
compilador.

Luego pasamos la colección de futures a la función `trpl::join_all` y esperamos
el resultado. Sin embargo, esto no compila; esta es la parte relevante de los
mensajes de error.

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-23
cargo build
copy *only* the final `error` block from the errors
-->

```text
error[E0277]: `dyn Future<Output = ()>` cannot be unpinned
  --> src/main.rs:48:33
   |
48 |         trpl::join_all(futures).await;
   |                                 ^^^^^ the trait `Unpin` is not implemented for `dyn Future<Output = ()>`
   |
   = note: consider using the `pin!` macro
           consider using `Box::pin` if you need to access the pinned value outside of the current scope
   = note: required for `Box<dyn Future<Output = ()>>` to implement `Future`
note: required by a bound in `futures_util::future::join_all::JoinAll`
  --> file:///home/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/futures-util-0.3.30/src/future/join_all.rs:29:8
   |
27 | pub struct JoinAll<F>
   |            ------- required by a bound in this struct
28 | where
29 |     F: Future,
   |        ^^^^^^ required by this bound in `JoinAll`
```

La nota de este mensaje de error nos dice que deberíamos usar la macro `pin!`
para _fijar_ los valores, lo que se conoce como fijado (*pinning*): colocarlos
dentro del tipo `Pin`, que garantiza que los valores no se moverán en memoria.
El mensaje de error dice que es necesario fijarlos porque
`dyn Future<Output = ()>` necesita implementar el trait `Unpin` y actualmente
no lo hace.

La función `trpl::join_all` devuelve una estructura llamada `JoinAll`. Esa
estructura es genérica sobre un tipo `F`, que está restringido a implementar el
trait `Future`. Esperar directamente un future con `await` fija el future de
forma implícita. Por eso no necesitamos usar `pin!` en todos los lugares donde
queremos esperar futures.

Sin embargo, aquí no estamos esperando directamente un future. En su lugar,
construimos un nuevo future, JoinAll, pasando una colección de futures a la
función `join_all`. La firma de `join_all` requiere que los tipos de los
elementos de la colección implementen todos el trait `Future`, y `Box<T>`
implementa `Future` solo si el `T` que envuelve es un future que implementa el
trait `Unpin`.

¡Eso es mucho que asimilar! Para entenderlo de verdad, profundicemos un poco más
en cómo funciona realmente el trait `Future`, en particular en lo relativo al
fijado. Observa de nuevo la definición del trait `Future`:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

pub trait Future {
    type Output;

    // Required method
    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;
}
```

El parámetro `cx` y su tipo `Context` son la clave de cómo un runtime sabe
realmente cuándo comprobar un future determinado sin dejar de ser perezoso. De
nuevo, los detalles de cómo funciona quedan fuera del alcance de este capítulo,
y por lo general solo necesitas pensar en ello cuando escribes una
implementación personalizada de `Future`. Nos centraremos en cambio en el tipo
de `self`, ya que es la primera vez que vemos un método en el que `self` tiene
una anotación de tipo. Una anotación de tipo para `self` funciona como las
anotaciones de los demás parámetros de función, pero con dos diferencias clave:

- Indica a Rust qué tipo debe tener `self` para que se pueda llamar al método.
- No puede ser cualquier tipo. Está restringido al tipo sobre el que se
  implementa el método, a una referencia o un puntero inteligente a ese tipo, o
  a un `Pin` que envuelve una referencia a ese tipo.

Veremos más sobre esta sintaxis en el [capítulo 18][ch-18]<!-- ignore -->. Por
ahora, basta con saber que, si queremos sondear un future para comprobar si
está en `Pending` o en `Ready(Output)`, necesitamos una referencia mutable
envuelta en `Pin` al tipo.

`Pin` es un envoltorio para tipos similares a punteros, como `&`, `&mut`, `Box`
y `Rc`. (Técnicamente, `Pin` funciona con tipos que implementan los traits
`Deref` o `DerefMut`, pero esto equivale en la práctica a trabajar solo con
referencias y punteros inteligentes.) `Pin` no es un puntero en sí mismo y no
tiene comportamiento propio, como sí tienen `Rc` y `Arc` con el conteo de
referencias; es puramente una herramienta que el compilador puede usar para
imponer restricciones al uso de punteros.

Que `await` se implemente mediante llamadas a `poll` empieza a explicar el
mensaje de error que vimos antes, pero ese mensaje hablaba de
`Unpin`, no de `Pin`. Entonces, ¿cómo se relacionan exactamente `Pin` y
`Unpin`, y por qué `Future` necesita que `self` esté en un tipo `Pin` para
llamar a `poll`?

Recuerda lo que vimos antes en este capítulo: una serie de puntos de espera en
un future se compilan en una máquina de estados, y el compilador se asegura
de que esa máquina de estados siga todas las reglas normales de seguridad de
Rust, incluidas las de préstamo y propiedad. Para lograrlo, Rust examina qué
datos se necesitan entre un punto de espera y el siguiente, o el final del
bloque asíncrono. Luego crea una variante correspondiente en la máquina de
estados compilada. Cada variante obtiene el acceso que necesita a los datos que
se usarán en esa sección del código fuente, ya sea tomando la propiedad de esos
datos u obteniendo una referencia mutable o inmutable a ellos.

Hasta aquí todo bien: si nos equivocamos en algo relacionado con la propiedad o
las referencias de un bloque asíncrono determinado, el *borrow checker* nos lo
dirá. Cuando queremos mover el future que corresponde a ese bloque —por
ejemplo, moverlo a un `Vec` para pasarlo a `join_all`—, las cosas se complican.

Cuando movemos un future —ya sea insertándolo en una estructura de datos para
usarla como iterador con `join_all` o devolviéndolo desde una función—, en
realidad estamos moviendo la máquina de estados que Rust crea para nosotros. Y,
a diferencia de la mayoría de los otros tipos de Rust, los futures que Rust
crea para los bloques asíncronos pueden acabar con referencias a sí mismos en
los campos de cualquiera de sus variantes, como muestra la ilustración
simplificada de la figura 17-4.

<figure>

<img alt="Una tabla de una columna y tres filas que representa un future, fut1, que tiene los valores de datos 0 y 1 en las dos primeras filas y una flecha que apunta desde la tercera fila de vuelta a la segunda, lo que representa una referencia interna dentro del future." src="img/trpl17-04.svg" class="center" />

<figcaption>Figura 17-4: Un tipo de datos autorreferencial</figcaption>

</figure>

Sin embargo, de forma predeterminada, cualquier objeto que tenga una referencia
a sí mismo no se puede mover de forma segura, porque las referencias siempre
apuntan a la dirección de memoria real de aquello a lo que se refieren (consulta
la figura 17-5). Si mueves la estructura de datos en sí, esas referencias
internas quedarán apuntando a la ubicación anterior. No obstante, esa ubicación
de memoria ahora no es válida. Por un lado, su valor no se actualizará cuando
hagas cambios en la estructura de datos. Por otro —y esto es más importante—,
¡la computadora ahora es libre de reutilizar esa memoria para otros fines!
Podrías acabar leyendo datos completamente ajenos más adelante.

<figure>

<img alt="Dos tablas que representan dos futures, fut1 y fut2, cada una con una columna y tres filas, y que muestran el resultado de haber movido un future de fut1 a fut2. La primera, fut1, está atenuada, con un signo de interrogación en cada índice, lo que representa memoria desconocida. La segunda, fut2, tiene 0 y 1 en la primera y la segunda fila, y una flecha que apunta desde su tercera fila de vuelta a la segunda fila de fut1, lo que representa un puntero que hace referencia a la ubicación anterior en memoria del future antes de que se moviera." src="img/trpl17-05.svg" class="center" />

<figcaption>Figura 17-5: El resultado inseguro de mover un tipo de datos autorreferencial</figcaption>

</figure>

En teoría, el compilador de Rust podría intentar actualizar cada referencia a
un objeto siempre que se mueva, pero eso podría añadir una sobrecarga de
rendimiento considerable, especialmente si hay que actualizar toda una red de
referencias. Si en cambio pudiéramos asegurarnos de que la estructura de datos
en cuestión _no se mueve en memoria_, no tendríamos que actualizar ninguna
referencia. Esto es exactamente para lo que sirve el *borrow checker* de Rust:
en código seguro, te impide mover cualquier elemento que tenga una referencia
activa.

`Pin` se apoya en eso para darnos exactamente la garantía que necesitamos.
Cuando _fijamos_ un valor envolviendo un puntero a ese valor en `Pin`, ya no
puede moverse. Por lo tanto, si tienes `Pin<Box<SomeType>>`, en realidad fijas
el valor `SomeType`, _no_ el puntero `Box`. La figura 17-6 ilustra este
proceso.

<figure>

<img alt="Tres cajas dispuestas una al lado de otra. La primera tiene la etiqueta «Pin», la segunda «b1» y la tercera «pinned». Dentro de «pinned» hay una tabla etiquetada «fut», de una sola columna; representa un future con celdas para cada parte de la estructura de datos. Su primera celda tiene el valor «0», de su segunda celda sale una flecha que apunta a la cuarta y última celda, que contiene el valor «1», y la tercera celda tiene líneas discontinuas y puntos suspensivos para indicar que puede haber otras partes en la estructura de datos. En conjunto, la tabla «fut» representa un future que es autorreferencial. Una flecha sale de la caja etiquetada «Pin», atraviesa la caja etiquetada «b1» y termina dentro de la caja «pinned», en la tabla «fut»." src="img/trpl17-06.svg" class="center" />

<figcaption>Figura 17-6: Fijar un `Box` que apunta a un tipo de future autorreferencial</figcaption>

</figure>

De hecho, el puntero `Box` todavía puede moverse libremente. Recuerda: lo que
nos importa es asegurarnos de que los datos a los que se hace referencia en
última instancia permanezcan en su sitio. Si un puntero se mueve, _pero los
datos a los que apunta_ están en el mismo lugar, como en la figura 17-7, no hay
ningún problema potencial. (Como ejercicio independiente, consulta la
documentación de los tipos y del módulo `std::pin` e intenta deducir cómo harías
esto con un `Pin` que envuelve un `Box`.) La clave es que el tipo
autorreferencial en sí no puede moverse, porque sigue fijado.

<figure>

<img alt="Cuatro cajas dispuestas en tres columnas aproximadas, idénticas al diagrama anterior salvo por un cambio en la segunda columna. Ahora hay dos cajas en la segunda columna, etiquetadas «b1» y «b2»; «b1» está atenuada y la flecha que sale de «Pin» atraviesa «b2» en lugar de «b1», lo que indica que el puntero se ha movido de «b1» a «b2», pero los datos de «pinned» no se han movido." src="img/trpl17-07.svg" class="center" />

<figcaption>Figura 17-7: Mover un `Box` que apunta a un tipo de future autorreferencial</figcaption>

</figure>

Sin embargo, la mayoría de los tipos se pueden mover sin ningún problema,
incluso si resulta que están detrás de un puntero `Pin`. Solo tenemos que
pensar en el fijado cuando los elementos tienen referencias internas. Los
valores primitivos, como los números y los booleanos, son seguros porque,
obviamente, no tienen referencias internas. Tampoco las tienen la mayoría de
los tipos con los que trabajas normalmente en Rust. Puedes mover un `Vec`, por
ejemplo, sin preocuparte. Dado lo que hemos visto hasta ahora, si tienes un
`Pin<Vec<String>>`, tendrías que hacerlo todo a través de las API seguras pero
restrictivas que proporciona `Pin`, aunque un `Vec<String>` siempre se puede
mover de forma segura si no hay otras referencias a él. Necesitamos una forma
de decirle al compilador que está bien mover elementos en casos como este, y
ahí es donde entra en juego `Unpin`.

`Unpin` es un trait marcador, similar a los traits `Send` y `Sync` que vimos en
el capítulo 16, y por lo tanto no tiene funcionalidad propia. Los traits
marcadores existen solo para decirle al compilador que es seguro usar el tipo
que implementa un trait determinado en un contexto concreto. `Unpin` informa al
compilador de que un tipo determinado _no_ necesita cumplir ninguna garantía
sobre si el valor en cuestión se puede mover de forma segura.

<!--
  The inline `<code>` in the next block is to allow the inline `<em>` inside it,
  matching what NoStarch does style-wise, and emphasizing within the text here
  that it is something distinct from a normal type.
-->

Al igual que con `Send` y `Sync`, el compilador implementa `Unpin`
automáticamente para todos los tipos en los que puede demostrar que es seguro.
Un caso especial, de nuevo similar a `Send` y `Sync`, es aquel en el que
`Unpin` _no_ está implementado para un tipo. La notación para esto es
<code>impl !Unpin for <em>SomeType</em></code>, donde
<code><em>SomeType</em></code> es el nombre de un tipo que _sí_ necesita
cumplir esas garantías para ser seguro siempre que se use un puntero a ese tipo
en un `Pin`.

En otras palabras, hay dos cosas que tener en cuenta sobre la relación entre
`Pin` y `Unpin`. Primero, `Unpin` es el caso «normal» y `!Unpin` es el caso
especial. Segundo, que un tipo implemente `Unpin` o `!Unpin` _solo_ importa
cuando usas un puntero fijado a ese tipo como
<code>Pin<&mut <em>SomeType</em>></code>.

Para concretarlo, piensa en un `String`: tiene una longitud y los caracteres
Unicode que lo componen. Podemos envolver un `String` en `Pin`, como se ve en la
figura 17-8. Sin embargo, `String` implementa `Unpin` automáticamente, al igual
que la mayoría de los demás tipos de Rust.

<figure>

<img alt="Una caja etiquetada «Pin» a la izquierda, con una flecha que sale de ella hacia una caja etiquetada «String» a la derecha. La caja «String» contiene el dato 5usize, que representa la longitud de la cadena, y las letras «h», «e», «l», «l» y «o», que representan los caracteres de la cadena «hello» almacenada en esta instancia de String. Un rectángulo de puntos rodea la caja «String» y su etiqueta, pero no la caja «Pin»." src="img/trpl17-08.svg" class="center" />

<figcaption>Figura 17-8: Fijar un `String`; la línea de puntos indica que `String` implementa el trait `Unpin` y, por lo tanto, no está fijado</figcaption>

</figure>

Como resultado, podemos hacer cosas que serían ilegales si `String` implementara
`!Unpin`, como reemplazar una cadena por otra exactamente en la misma
ubicación de memoria, tal como se muestra en la figura 17-9. Esto no viola el
contrato de `Pin`, porque `String` no tiene referencias internas que hagan
inseguro moverlo. Precisamente por eso implementa `Unpin` en lugar de `!Unpin`.

<figure>

<img alt="Los mismos datos de la cadena «hello» del ejemplo anterior, ahora etiquetados «s1» y atenuados. La caja «Pin» del ejemplo anterior apunta ahora a una instancia de String diferente, etiquetada «s2», que es válida, tiene una longitud de 7usize y contiene los caracteres de la cadena «goodbye». s2 está rodeada por un rectángulo de puntos porque también implementa el trait Unpin." src="img/trpl17-09.svg" class="center" />

<figcaption>Figura 17-9: Reemplazar el `String` por un `String` completamente distinto en memoria</figcaption>

</figure>

Ahora sabemos lo suficiente para entender los errores que se reportaron para
esa llamada a `join_all` del listado 17-23. Al principio intentamos mover los
futures producidos por los bloques asíncronos a un
`Vec<Box<dyn Future<Output = ()>>>`, pero, como hemos visto, esos futures
pueden tener referencias internas, así que no implementan `Unpin`
automáticamente. Una vez que los fijamos, podemos pasar el tipo `Pin`
resultante al `Vec`, con la confianza de que los datos subyacentes de los
futures _no_ se moverán. El listado 17-24 muestra cómo corregir el código
llamando a la macro `pin!` donde se define cada uno de los tres futures y
ajustando el tipo del objeto trait.

<Listing number="17-24" caption="Fijar los futures para poder moverlos al vector">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-24/src/main.rs:here}}
```

</Listing>

Este ejemplo ahora compila y se ejecuta, y podríamos añadir o quitar futures
del vector en tiempo de ejecución y unirlos todos.

`Pin` y `Unpin` son importantes sobre todo para crear bibliotecas de bajo nivel,
o cuando construyes el propio runtime, más que para el código Rust del día a
día. No obstante, cuando veas estos traits en los mensajes de error, ¡ahora
tendrás una idea mejor de cómo corregir tu código!

> Nota: Esta combinación de `Pin` y `Unpin` permite implementar de forma segura
> toda una clase de tipos complejos en Rust que, de otro modo, resultarían
> difíciles precisamente porque son autorreferenciales. Los tipos que
> requieren `Pin` aparecen con mayor frecuencia en el Rust asíncrono actual,
> pero de vez en cuando también puedes encontrarlos en otros contextos.
>
> Los detalles de cómo funcionan `Pin` y `Unpin`, y las reglas que deben
> cumplir, se explican ampliamente en la documentación de la API de `std::pin`,
> así que, si te interesa aprender más, es un excelente punto de partida.
>
> Si quieres entender cómo funcionan las cosas internamente con aún más
> detalle, consulta los capítulos [2][under-the-hood]<!-- ignore --> y
> [4][pinning]<!-- ignore --> de
> [_Asynchronous Programming in Rust_][async-book].

### El trait `Stream` {#the-stream-trait}

Ahora que comprendes mejor los traits `Future`, `Pin` y `Unpin`, podemos
centrarnos en el trait `Stream`. Como aprendiste antes en el capítulo, los
streams son similares a iteradores asíncronos. Sin embargo, a diferencia de
`Iterator` y `Future`, `Stream` no tiene una definición en la biblioteca
estándar en el momento de escribir esto, pero _sí_ existe una definición muy
común del crate `futures` que se usa en todo el ecosistema.

Repasemos las definiciones de los traits `Iterator` y `Future` antes de ver
cómo un trait `Stream` podría combinarlas. De `Iterator` tomamos la idea de una
secuencia: su método `next` proporciona un `Option<Self::Item>`. De `Future`
tomamos la idea de que algo esté listo a lo largo del tiempo: su método `poll`
proporciona un `Poll<Self::Output>`. Para representar una secuencia de
elementos que van quedando listos con el tiempo, definimos un trait `Stream`
que reúne esas características:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

trait Stream {
    type Item;

    fn poll_next(
        self: Pin<&mut Self>,
        cx: &mut Context<'_>
    ) -> Poll<Option<Self::Item>>;
}
```

El trait `Stream` define un tipo asociado llamado `Item` para el tipo de los
elementos que produce el stream. Esto es similar a `Iterator`, donde puede
haber de cero a muchos elementos, y distinto de `Future`, donde siempre hay un
único `Output`, incluso si es el tipo unitario `()`.

`Stream` también define un método para obtener esos elementos. Lo llamamos
`poll_next`, para dejar claro que sondea de la misma manera que `Future::poll` y
produce una secuencia de elementos igual que lo hace `Iterator::next`. Su tipo
de retorno combina `Poll` con `Option`. El tipo externo es `Poll`, porque hay
que comprobar si está listo, igual que con un future. El tipo interno es
`Option`, porque necesita indicar si hay más mensajes, igual que con un
iterador.

Es probable que algo muy similar a esta definición acabe formando parte de la
biblioteca estándar de Rust. Mientras tanto, forma parte del conjunto de
herramientas de la mayoría de los runtimes, así que puedes confiar en ella, ¡y
todo lo que veremos a continuación debería aplicarse en general!

Sin embargo, en los ejemplos que vimos en la sección [«Streams: futures en
secuencia»][streams]<!-- ignore -->, no usamos `poll_next` _ni_ `Stream`, sino
que usamos `next` y `StreamExt`. _Podríamos_ trabajar directamente con la API
`poll_next` escribiendo a mano nuestras propias máquinas de estados `Stream`,
por supuesto, igual que _podríamos_ trabajar con futures directamente mediante
su método `poll`. No obstante, usar `await` es mucho más agradable, y el trait
`StreamExt` proporciona el método `next` para que podamos hacer precisamente
eso:

```rust
{{#rustdoc_include ../listings/ch17-async-await/no-listing-stream-ext/src/lib.rs:here}}
```

<!--
TODO: update this if/when tokio/etc. update their MSRV and switch to using async functions
in traits, since the lack thereof is the reason they do not yet have this.
-->

> Nota: La definición concreta que usamos antes en el capítulo es ligeramente
> distinta de esta, porque admite versiones de Rust que todavía no soportaban
> el uso de funciones asíncronas en traits. Por eso tiene este aspecto:
>
> ```rust,ignore
> fn next(&mut self) -> Next<'_, Self> where Self: Unpin;
> ```
>
> Ese tipo `Next` es una `struct` que implementa `Future` y nos permite nombrar
> el tiempo de vida de la referencia a `self` con `Next<'_, Self>`, de modo que
> `await` puede funcionar con este método.

El trait `StreamExt` también alberga todos los métodos interesantes disponibles
para usar con streams. `StreamExt` se implementa automáticamente para cada tipo
que implementa `Stream`, pero estos traits se definen por separado para permitir
que la comunidad haga evolucionar las API de conveniencia sin afectar al trait
fundamental.

En la versión de `StreamExt` que se usa en el crate `trpl`, el trait no solo
define el método `next`, sino que también proporciona una implementación
predeterminada de `next` que gestiona correctamente los detalles de llamar a
`Stream::poll_next`. Esto significa que, incluso cuando necesitas escribir tu
propio tipo de datos de stream, _solo_ tienes que implementar `Stream`, y
entonces cualquiera que use tu tipo de datos podrá usar automáticamente
`StreamExt` y sus métodos con ese tipo.

Eso es todo lo que vamos a cubrir sobre los detalles de bajo nivel de estos
traits. Para terminar, ¡veamos cómo encajan entre sí los futures (incluidos los
streams), las tareas y los hilos!

[message-passing]: ch17-02-concurrency-with-async.md#sending-data-between-two-tasks-using-message-passing
[ch-18]: ch18-00-oop.html
[async-book]: https://rust-lang.github.io/async-book/
[under-the-hood]: https://rust-lang.github.io/async-book/02_execution/01_chapter.html
[pinning]: https://rust-lang.github.io/async-book/04_pinning/01_chapter.html
[first-async]: ch17-01-futures-and-syntax.html#our-first-async-program
[any-number-futures]: ch17-03-more-futures.html#working-with-any-number-of-futures
[streams]: ch17-04-streams.html
