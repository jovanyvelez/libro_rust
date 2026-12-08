## Futures y la sintaxis async {#futures-and-the-async-syntax}

Los elementos clave de la programación asíncrona en Rust son los _futures_
(futuros) y las palabras clave `async` y `await` de Rust.

Un _future_ es un valor que puede no estar listo ahora, pero que lo estará en
algún momento futuro. (Este mismo concepto aparece en muchos lenguajes, a veces
con otros nombres, como _task_ o _promise_.) Rust proporciona el trait `Future`
como bloque de construcción para que distintas operaciones asíncronas puedan
implementarse con estructuras de datos diferentes pero con una interfaz común.
En Rust, los futures son tipos que implementan el trait `Future`. Cada future
guarda su propia información sobre el progreso realizado y sobre qué significa
«listo».

Puedes aplicar la palabra clave `async` a bloques y funciones para indicar que
pueden interrumpirse y reanudarse. Dentro de un bloque asíncrono o una función
asíncrona, puedes usar la palabra clave `await` para _esperar un future_ (es
decir, esperar a que esté listo). Cualquier punto en el que esperes un future
dentro de un bloque o función asíncrona es un lugar potencial para que ese
bloque o función se pause y se reanude. El proceso de consultar un future para
ver si su valor ya está disponible se llama _sondeo_ (*polling*).

Otros lenguajes, como C# y JavaScript, también usan las palabras clave `async` y
`await` para la programación asíncrona. Si conoces esos lenguajes, puede que
notes algunas diferencias importantes en cómo Rust maneja la sintaxis. ¡Y por
una buena razón, como veremos!

Cuando escribimos Rust asíncrono, usamos las palabras clave `async` y `await` la
mayor parte del tiempo. Rust las compila en código equivalente que usa el trait
`Future`, de forma muy parecida a como compila los bucles `for` en código
equivalente que usa el trait `Iterator`. Sin embargo, como Rust proporciona el
trait `Future`, también puedes implementarlo para tus propios tipos de datos
cuando lo necesites. Muchas de las funciones que veremos a lo largo de este
capítulo devuelven tipos con sus propias implementaciones de `Future`.
Volveremos a la definición del trait al final del capítulo y profundizaremos en
cómo funciona, pero este nivel de detalle es suficiente para seguir avanzando.

Todo esto puede parecer un poco abstracto, así que escribamos nuestro primer
programa asíncrono: un pequeño *web scraper* (extractor de datos web). Le
pasaremos dos URL desde la línea de comandos, obtendremos ambas de forma
concurrente y devolveremos el resultado de la que termine primero. Este ejemplo
tendrá bastante sintaxis nueva, pero no te preocupes: explicaremos todo lo que
necesitas saber a medida que avancemos.

## Nuestro primer programa asíncrono {#our-first-async-program}

Para que este capítulo se centre en aprender asincronía en lugar de ocuparnos de
las distintas piezas del ecosistema, hemos creado el crate `trpl` (`trpl` es la
abreviatura de «The Rust Programming Language»). Reexporta todos los tipos,
traits y funciones que necesitarás, principalmente de los crates
[`futures`][futures-crate]<!-- ignore --> y [`tokio`][tokio]<!-- ignore -->. El
crate `futures` es un espacio oficial para la experimentación de Rust con código
asíncrono y, de hecho, es donde se diseñó originalmente el trait `Future`.
Tokio es el runtime asíncrono más usado en Rust hoy en día, especialmente para
aplicaciones web. Hay otros runtimes excelentes y pueden ser más adecuados para
tus propósitos. Usamos el crate `tokio` internamente para `trpl` porque está
bien probado y se usa ampliamente.

En algunos casos, `trpl` también renombra o envuelve las API originales para que
te centres en los detalles relevantes de este capítulo. Si quieres entender qué
hace el crate, te animamos a consultar [su código fuente][crate-source]. Podrás
ver de qué crate proviene cada reexportación, y hemos dejado comentarios
extensos que explican lo que hace el crate.

Crea un nuevo proyecto binario llamado `hello-async` y añade el crate `trpl`
como dependencia:

```console
$ cargo new hello-async
$ cd hello-async
$ cargo add trpl
```

Ahora podemos usar las distintas piezas que proporciona `trpl` para escribir
nuestro primer programa asíncrono. Crearemos una pequeña herramienta de línea de
comandos que obtiene dos páginas web, extrae el elemento `<title>` de cada una e
imprime el título de la página que complete todo ese proceso primero.

### Definir la función page_title {#defining-the-page_title-function}

Empecemos escribiendo una función que tome la URL de una página como parámetro,
le haga una solicitud y devuelva el texto del elemento `<title>` (consulta el
listado 17-1).

<Listing number="17-1" file-name="src/main.rs" caption="Definir una función asíncrona para obtener el elemento de título de una página HTML">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-01/src/main.rs:all}}
```

</Listing>

Primero, definimos una función llamada `page_title` y la marcamos con la palabra
clave `async`. Luego usamos la función `trpl::get` para obtener la URL que se
pase y añadimos la palabra clave `await` para esperar la respuesta. Para obtener
el texto de `response`, llamamos a su método `text` y, una vez más, lo esperamos
con la palabra clave `await`. Ambos pasos son asíncronos. Con la función `get`,
tenemos que esperar a que el servidor envíe la primera parte de su respuesta,
que incluirá encabezados HTTP, cookies, etc., y que puede entregarse por
separado del cuerpo de la respuesta. Especialmente si el cuerpo es muy grande,
puede tardar un tiempo en llegar por completo. Como tenemos que esperar a que
llegue la _totalidad_ de la respuesta, el método `text` también es asíncrono.

Tenemos que esperar explícitamente ambos futures, porque los futures en Rust son
_perezosos_: no hacen nada hasta que se lo pides con la palabra clave `await`.
(De hecho, Rust mostrará una advertencia del compilador si no usas un future.)
Esto puede recordarte el análisis de los iteradores en la sección [«Procesar una
serie de elementos con iteradores»][iterators-lazy]<!-- ignore --> del capítulo
13. Los iteradores no hacen nada a menos que llames a su método `next`, ya sea
directamente o usando bucles `for` o métodos como `map`, que usan `next`
internamente. Del mismo modo, los futures no hacen nada a menos que se lo pidas
explícitamente. Esta evaluación perezosa permite a Rust evitar ejecutar código
asíncrono hasta que realmente se necesita.

> Nota: Esto es diferente del comportamiento que vimos al usar `thread::spawn`
> en la sección [«Creación de un nuevo hilo con spawn»][thread-spawn]<!-- ignore -->
> del capítulo 16, donde la clausura que pasábamos a otro hilo empezaba a
> ejecutarse de inmediato. También es diferente de cómo muchos otros lenguajes
> abordan la asincronía. Pero es importante para que Rust pueda ofrecer sus
> garantías de rendimiento, igual que ocurre con los iteradores.

Una vez que tenemos `response_text`, podemos analizarlo sintácticamente para
convertirlo en una instancia del tipo `Html` usando `Html::parse`. En lugar de
una cadena sin procesar, ahora tenemos un tipo de datos que podemos usar para
trabajar con el HTML como una estructura de datos más rica. En particular,
podemos usar el método `select_first` para encontrar la primera aparición de un
selector CSS dado. Al pasar la cadena `"title"`, obtendremos el primer elemento
`<title>` del documento, si existe. Como puede que no haya ningún elemento
coincidente, `select_first` devuelve un `Option<ElementRef>`. Por último, usamos
el método `Option::map`, que nos permite trabajar con el elemento del `Option`
si está presente, y no hacer nada si no lo está. (También podríamos usar una
expresión `match` aquí, pero `map` es más idiomático.) En el cuerpo de la
función que pasamos a `map`, llamamos a `inner_html` sobre `title` para obtener
su contenido, que es un `String`. Al final, tenemos un `Option<String>`.

Observa que la palabra clave `await` de Rust va _después_ de la expresión que
estás esperando, no antes. Es decir, es una palabra clave _postfija_. Esto puede
diferir de lo que estás acostumbrado si has usado `async` en otros lenguajes,
pero en Rust hace que las cadenas de métodos sean mucho más agradables de
manejar. Como resultado, podríamos cambiar el cuerpo de `page_title` para
encadenar las llamadas a las funciones `trpl::get` y `text` con `await` entre
ellas, como se muestra en el listado 17-2.

<Listing number="17-2" file-name="src/main.rs" caption="Encadenar con la palabra clave `await`">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-02/src/main.rs:chaining}}
```

</Listing>

¡Con eso, hemos escrito con éxito nuestra primera función asíncrona! Antes de
añadir código en `main` para llamarla, hablemos un poco más sobre lo que hemos
escrito y lo que significa.

Cuando Rust ve un _bloque_ marcado con la palabra clave `async`, lo compila en
un tipo de datos anónimo y único que implementa el trait `Future`. Cuando Rust
ve una _función_ marcada con `async`, la compila en una función no asíncrona
cuyo cuerpo es un bloque asíncrono. El tipo de retorno de una función asíncrona
es el tipo de datos anónimo que el compilador crea para ese bloque asíncrono.

Por lo tanto, escribir `async fn` equivale a escribir una función que devuelve
un _future_ del tipo de retorno. Para el compilador, una definición de función
como `async fn page_title` del listado 17-1 es más o menos equivalente a una
función no asíncrona definida así:

```rust
# extern crate trpl; // required for mdbook test
use std::future::Future;
use trpl::Html;

fn page_title(url: &str) -> impl Future<Output = Option<String>> {
    async move {
        let text = trpl::get(url).await.text().await;
        Html::parse(&text)
            .select_first("title")
            .map(|title| title.inner_html())
    }
}
```

Veamos cada parte de la versión transformada:

- Usa la sintaxis `impl Trait` que analizamos en el capítulo 10, en la sección
  [«Usar traits como parámetros»][impl-trait]<!-- ignore -->.
- El valor devuelto implementa el trait `Future` con un tipo asociado `Output`.
  Observa que el tipo `Output` es `Option<String>`, el mismo que el tipo de
  retorno original de la versión `async fn` de `page_title`.
- Todo el código llamado en el cuerpo de la función original está envuelto en
  un bloque `async move`. Recuerda que los bloques son expresiones. Todo este
  bloque es la expresión que devuelve la función.
- Este bloque asíncrono produce un valor del tipo `Option<String>`, como
  acabamos de describir. Ese valor coincide con el tipo `Output` del tipo de
  retorno. Es igual que otros bloques que has visto.
- El nuevo cuerpo de la función es un bloque `async move` debido a cómo usa el
  parámetro `url`. (Hablaremos mucho más sobre `async` frente a `async move`
  más adelante en el capítulo.)

Ahora podemos llamar a `page_title` desde `main`.

<!-- Old headings. Do not remove or links may break. -->

<a id ="determining-a-single-pages-title"></a>

### Ejecutar una función asíncrona con un runtime {#executing-an-async-function-with-a-runtime}

Para empezar, obtendremos el título de una sola página, como se muestra en el
listado 17-3. Lamentablemente, este código todavía no compila.

<Listing number="17-3" file-name="src/main.rs" caption="Llamar a la función `page_title` desde `main` con un argumento proporcionado por el usuario">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-03/src/main.rs:main}}
```

</Listing>

Seguimos el mismo patrón que usamos para obtener argumentos de la línea de
comandos en la sección [«Aceptar argumentos de la línea de
comandos»][cli-args]<!-- ignore --> del capítulo 12. Luego pasamos el argumento
de la URL a `page_title` y esperamos el resultado. Como el valor que produce el
future es un `Option<String>`, usamos una expresión `match` para imprimir
mensajes distintos según si la página tenía un `<title>` o no.

El único lugar donde podemos usar la palabra clave `await` es en funciones o
bloques asíncronos, y Rust no nos permite marcar la función especial `main` como
`async`.

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-03
cargo build
copy just the compiler error
-->

```text
error[E0752]: `main` function is not allowed to be `async`
 --> src/main.rs:6:1
  |
6 | async fn main() {
  | ^^^^^^^^^^^^^^^ `main` function is not allowed to be `async`
```

La razón por la que `main` no puede marcarse como `async` es que el código
asíncrono necesita un _runtime_ (entorno de ejecución): un crate de Rust que
gestiona los detalles de ejecutar código asíncrono. La función `main` de un
programa puede _inicializar_ un runtime, pero no es un runtime en sí misma.
(Veremos más sobre por qué es así en un momento.) Todo programa Rust que ejecute
código asíncrono tiene al menos un lugar donde configura un runtime que ejecuta
los futures.

La mayoría de los lenguajes que admiten asincronía incluyen un runtime, pero
Rust no. En su lugar, hay muchos runtimes asíncronos disponibles, y cada uno
toma compromisos diferentes según el caso de uso al que se dirige. Por ejemplo,
un servidor web de alto rendimiento con muchos núcleos de CPU y una gran
cantidad de RAM tiene necesidades muy distintas de las de un microcontrolador
con un solo núcleo, poca RAM y sin capacidad de asignación en el montículo. Los
crates que proporcionan esos runtimes también suelen ofrecer versiones
asíncronas de funcionalidad común, como E/S de archivos o de red.

Aquí, y a lo largo del resto del capítulo, usaremos la función `block_on` del
crate `trpl`, que toma un future como argumento y bloquea el hilo actual hasta
que ese future se ejecute por completo. Internamente, llamar a `block_on`
configura un runtime usando el crate `tokio`, que se emplea para ejecutar el
future pasado (el comportamiento de `block_on` del crate `trpl` es similar al de
las funciones `block_on` de otros crates de runtime). Una vez que el future se
completa, `block_on` devuelve el valor que el future produjo.

Podríamos pasar el future devuelto por `page_title` directamente a `block_on` y,
una vez completado, podríamos hacer coincidencia de patrones sobre el
`Option<String>` resultante como intentamos hacer en el listado 17-3. Sin
embargo, para la mayoría de los ejemplos del capítulo (y la mayor parte del
código asíncrono del mundo real), haremos más de una sola llamada a una función
asíncrona, así que, en su lugar, pasaremos un bloque `async` y esperaremos
explícitamente el resultado de la llamada a `page_title`, como en el listado
17-4.

<Listing number="17-4" caption="Esperar un bloque asíncrono con `trpl::block_on`" file-name="src/main.rs">

<!-- should_panic,noplayground because mdbook test does not pass args -->

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch17-async-await/listing-17-04/src/main.rs:run}}
```

</Listing>

Cuando ejecutamos este código, obtenemos el comportamiento que esperábamos al
principio:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-04
cargo build # skip all the build noise
cargo run -- "https://www.rust-lang.org"
# copy the output here
-->

```console
$ cargo run -- "https://www.rust-lang.org"
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.05s
     Running `target/debug/async_await 'https://www.rust-lang.org'`
The title for https://www.rust-lang.org was
            Rust Programming Language
```

¡Uf, por fin tenemos código asíncrono que funciona! Pero antes de añadir el
código para hacer competir dos sitios entre sí, volvamos brevemente nuestra
atención a cómo funcionan los futures.

Cada _punto de espera_—es decir, cada lugar donde el código usa la palabra
clave `await`—representa un lugar donde el control se devuelve al runtime. Para
que eso funcione, Rust necesita llevar un registro del estado involucrado en el
bloque asíncrono, de modo que el runtime pueda poner en marcha otro trabajo y
luego volver cuando esté listo para intentar avanzar de nuevo en el primero.
Esto es una máquina de estados invisible, como si hubieras escrito una
enumeración como esta para guardar el estado actual en cada punto de espera:

```rust
{{#rustdoc_include ../listings/ch17-async-await/no-listing-state-machine/src/lib.rs:enum}}
```

Sin embargo, escribir a mano el código para pasar de un estado a otro sería
tedioso y propenso a errores, especialmente cuando más adelante necesites añadir
más funcionalidad y más estados al código. Por suerte, el compilador de Rust
crea y gestiona automáticamente las estructuras de datos de la máquina de
estados para el código asíncrono. Las reglas habituales de préstamo y propiedad
en torno a las estructuras de datos siguen aplicándose y, afortunadamente, el
compilador también se encarga de comprobarlas por nosotros y proporciona
mensajes de error útiles. Veremos algunos de ellos más adelante en el capítulo.

En última instancia, algo tiene que ejecutar esta máquina de estados, y ese algo
es un runtime. (Por eso puedes encontrar menciones de _ejecutores_ cuando
investigues sobre runtimes: un ejecutor es la parte de un runtime responsable de
ejecutar el código asíncrono.)

Ahora puedes ver por qué el compilador nos impidió convertir `main` en una
función asíncrona en el listado 17-3. Si `main` fuera una función asíncrona, algo
más tendría que gestionar la máquina de estados del future que devolviera
`main`, ¡pero `main` es el punto de partida del programa! En su lugar, llamamos
a la función `trpl::block_on` desde `main` para configurar un runtime y ejecutar
el future devuelto por el bloque `async` hasta que termine.

> Nota: Algunos runtimes proporcionan macros para que _puedas_ escribir una
> función `main` asíncrona. Esas macros reescriben `async fn main() { ... }`
> como una `fn
> main` normal, que hace lo mismo que hicimos a mano en el listado 17-4: llamar
> a una función que ejecuta un future hasta completarlo, tal como lo hace
> `trpl::block_on`.

Ahora juntemos estas piezas y veamos cómo podemos escribir código concurrente.

<!-- Old headings. Do not remove or links may break. -->

<a id="racing-our-two-urls-against-each-other"></a>

### Hacer competir dos URL entre sí de forma concurrente {#racing-two-urls-against-each-other-concurrently}

En el listado 17-5, llamamos a `page_title` con dos URL distintas pasadas desde
la línea de comandos y las hacemos competir seleccionando el future que termine
primero.

<Listing number="17-5" caption="Llamar a `page_title` para dos URL y ver cuál devuelve primero" file-name="src/main.rs">

<!-- should_panic,noplayground because mdbook does not pass args -->

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch17-async-await/listing-17-05/src/main.rs:all}}
```

</Listing>

Empezamos llamando a `page_title` para cada una de las URL proporcionadas por
el usuario. Guardamos los futures resultantes como `title_fut_1` y
`title_fut_2`. Recuerda que todavía no hacen nada, porque los futures son
perezosos y aún no los hemos esperado. Luego pasamos los futures a
`trpl::select`, que devuelve un valor para indicar cuál de los futures que se le
pasaron termina primero.

> Nota: Internamente, `trpl::select` se basa en una función `select` más general
> definida en el crate `futures`. La función `select` del crate `futures` puede
> hacer muchas cosas que la función `trpl::select` no puede, pero también tiene
> cierta complejidad adicional que podemos omitir por ahora.

Cualquiera de los dos futures puede «ganar» legítimamente, así que no tiene
sentido devolver un `Result`. En su lugar, `trpl::select` devuelve un tipo que
no hemos visto antes, `trpl::Either`. El tipo `Either` es algo similar a
`Result` en el sentido de que tiene dos casos. Sin embargo, a diferencia de
`Result`, `Either` no tiene incorporada ninguna noción de éxito o fracaso. En su
lugar, usa `Left` y `Right` para indicar «uno u otro»:

```rust
enum Either<A, B> {
    Left(A),
    Right(B),
}
```

La función `select` devuelve `Left` con la salida de ese future si gana el
primer argumento, y `Right` con la salida del segundo future si gana _ese_. Esto
coincide con el orden en que aparecen los argumentos al llamar a la función: el
primer argumento está a la izquierda del segundo.

También actualizamos `page_title` para que devuelva la misma URL que se le pasó.
Así, si la página que devuelve primero no tiene un `<title>` que podamos
resolver, aún podemos imprimir un mensaje significativo. Con esa información
disponible, terminamos actualizando nuestra salida de `println!` para indicar
tanto qué URL terminó primero como cuál es el `<title>`, si lo hay, de la página
web en esa URL.

¡Acabas de construir un pequeño *web scraper* que funciona! Elige un par de URL
y ejecuta la herramienta de línea de comandos. Puede que descubras que algunos
sitios son sistemáticamente más rápidos que otros, mientras que en otros casos
el sitio más rápido varía de una ejecución a otra. Lo más importante es que has
aprendido los conceptos básicos para trabajar con futures, así que ahora podemos
profundizar en lo que podemos hacer con la asincronía.

[impl-trait]: ch10-02-traits.html#traits-as-parameters
[iterators-lazy]: ch13-02-iterators.html
[thread-spawn]: ch16-01-threads.html#creating-a-new-thread-with-spawn
[cli-args]: ch12-01-accepting-command-line-arguments.html

<!-- TODO: map source link version to version of Rust? -->

[crate-source]: https://github.com/rust-lang/book/tree/main/packages/trpl
[futures-crate]: https://crates.io/crates/futures
[tokio]: https://tokio.rs
