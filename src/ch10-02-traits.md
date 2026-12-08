<!-- Old headings. Do not remove or links may break. -->

<a id="traits-defining-shared-behavior"></a>

## Definir comportamiento compartido con traits {#defining-shared-behavior-with-traits}

Un _trait_ define la funcionalidad que un tipo determinado tiene y que puede
compartir con otros tipos. Podemos usar traits para definir comportamiento
compartido de forma abstracta. Podemos usar _restricciones de trait_ para
especificar que un tipo genérico puede ser cualquier tipo que tenga cierto
comportamiento.

> Nota: Los traits son similares a lo que en otros lenguajes suele denominarse
> _interfaces_, aunque con algunas diferencias.

### Definir un trait {#defining-a-trait}

El comportamiento de un tipo consiste en los métodos que podemos llamar sobre
ese tipo. Distintos tipos comparten el mismo comportamiento si podemos llamar a
los mismos métodos en todos ellos. Las definiciones de traits son una forma de
agrupar firmas de métodos para definir un conjunto de comportamientos necesarios
para lograr algún propósito.

Por ejemplo, supongamos que tenemos varias estructuras que contienen distintos
tipos y cantidades de texto: una estructura `NewsArticle` que contiene una
noticia enviada desde una ubicación concreta y un `SocialPost` que puede tener,
como máximo, 280 caracteres, junto con metadatos que indican si era una
publicación nueva, una republicación o una respuesta a otra publicación.

Queremos crear un crate de biblioteca llamado `aggregator` que actúe como
agregador de medios y pueda mostrar resúmenes de datos que podrían estar
almacenados en una instancia de `NewsArticle` o de `SocialPost`. Para ello,
necesitamos un resumen de cada tipo y solicitaremos ese resumen llamando a un
método `summarize` sobre una instancia. El listado 10-12 muestra la definición de un trait `Summary`
público que expresa este comportamiento.

<Listing number="10-12" file-name="src/lib.rs" caption="Un trait `Summary` que consta del comportamiento proporcionado por un método `summarize`">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-12/src/lib.rs}}
```

</Listing>

Aquí declaramos un trait con la palabra clave `trait` y, a continuación, el
nombre del trait, que en este caso es `Summary`. También declaramos el trait
como `pub` para que los crates que dependan de este crate puedan usarlo, como
veremos en algunos ejemplos. Dentro de las llaves, declaramos las firmas de
métodos que describen el comportamiento de los tipos que implementan este
trait; en este caso, la firma es `fn summarize(&self) -> String`.

Después de la firma del método, en lugar de proporcionar una implementación
entre llaves, usamos un punto y coma. Cada tipo que implemente este trait debe
proporcionar su propio comportamiento personalizado para el cuerpo del método.
El compilador exigirá que cualquier tipo que implemente el trait `Summary`
defina el método `summarize` exactamente con esta firma.

Un trait puede tener varios métodos en su cuerpo: las firmas de los métodos se
enumeran una por línea y cada línea termina en un punto y coma.

### Implementar un trait en un tipo {#implementing-a-trait-on-a-type}

Ahora que hemos definido las firmas deseadas de los métodos del trait `Summary`,
podemos implementarlo en los tipos de nuestro agregador de medios. El listado
10-13 muestra una implementación del trait `Summary` en la estructura
`NewsArticle` que usa el titular, el autor y la ubicación para crear el valor de
retorno de `summarize`. Para la estructura `SocialPost`, definimos `summarize`
como el nombre de usuario seguido del texto completo de la publicación,
suponiendo que el contenido de la publicación ya está limitado a 280 caracteres.

<Listing number="10-13" file-name="src/lib.rs" caption="Implementar el trait `Summary` en los tipos `NewsArticle` y `SocialPost`">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-13/src/lib.rs:here}}
```

</Listing>

Implementar un trait en un tipo es similar a implementar métodos normales. La
diferencia es que, después de `impl`, escribimos el nombre del trait que queremos
implementar, luego usamos la palabra clave `for` y, a continuación,
especificamos el nombre del tipo para el que queremos implementar el trait.
Dentro del bloque `impl`, escribimos las firmas de métodos que ha definido el
trait. En lugar de añadir un punto y coma después de cada firma, usamos llaves y
rellenamos el cuerpo del método con el comportamiento específico que queremos
que tengan los métodos del trait para el tipo en cuestión.

Ahora que la biblioteca ha implementado el trait `Summary` en `NewsArticle` y
`SocialPost`, quienes usen el crate pueden llamar a los métodos del trait en
instancias de `NewsArticle` y `SocialPost` de la misma forma que llamamos a los
métodos normales. La única diferencia es que quien use el crate debe traer al
ámbito tanto el trait como los tipos. Aquí tienes un ejemplo de cómo un crate
binario podría usar nuestro crate de biblioteca `aggregator`:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-01-calling-trait-method/src/main.rs}}
```

Este código imprime `1 new post: horse_ebooks: of course, as you probably already know, people`.

Otros crates que dependen del crate `aggregator` también pueden traer el trait
`Summary` al ámbito para implementar `Summary` en sus propios tipos. Una
restricción que debes tener en cuenta es que solo podemos implementar un trait
en un tipo si el trait, el tipo o ambos son locales a nuestro crate. Por
ejemplo, podemos implementar traits de la biblioteca estándar como `Display` en
un tipo personalizado como `SocialPost` dentro de la funcionalidad de nuestro
crate `aggregator`, porque el tipo `SocialPost` es local a nuestro crate
`aggregator`. También podemos implementar `Summary` en `Vec<T>` en nuestro crate
`aggregator` porque el trait `Summary` es local a nuestro crate `aggregator`.

Pero no podemos implementar traits externos en tipos externos. Por ejemplo, no
podemos implementar el trait `Display` en `Vec<T>` dentro de nuestro crate
`aggregator`, porque `Display` y `Vec<T>` están ambos definidos en la biblioteca
estándar y no son locales a nuestro crate `aggregator`. Esta restricción forma
parte de una propiedad llamada _coherencia_ (*coherence*) y, más concretamente,
de la _regla del huérfano_ (*orphan rule*), llamada así porque el tipo padre no
está presente. Esta regla garantiza que el código de otras personas no pueda
romper el tuyo y viceversa. Sin la regla, dos crates podrían implementar el mismo
trait para el mismo tipo, y Rust no sabría qué implementación usar.

<!-- Old headings. Do not remove or links may break. -->

<a id="default-implementations"></a>

### Usar implementaciones predeterminadas {#using-default-implementations}

A veces resulta útil tener un comportamiento predeterminado para algunos o
todos los métodos de un trait, en lugar de exigir implementaciones para todos
los métodos en cada tipo. Así, cuando implementamos el trait en un tipo
concreto, podemos conservar o sobrescribir el comportamiento predeterminado de
cada método.

En el listado 10-14, especificamos una cadena de texto predeterminada para el
método `summarize` del trait `Summary` en lugar de limitarnos a definir la firma
del método, como hicimos en el listado 10-12.

<Listing number="10-14" file-name="src/lib.rs" caption="Definir un trait `Summary` con una implementación predeterminada del método `summarize`">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-14/src/lib.rs:here}}
```

</Listing>

Para usar una implementación predeterminada al resumir instancias de
`NewsArticle`, especificamos un bloque `impl` vacío con
`impl Summary for NewsArticle {}`.

Aunque ya no definimos el método `summarize` directamente en `NewsArticle`,
hemos proporcionado una implementación predeterminada y especificado que
`NewsArticle` implementa el trait `Summary`. Como resultado, todavía podemos
llamar al método `summarize` en una instancia de `NewsArticle`, así:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-02-calling-default-impl/src/main.rs:here}}
```

Este código imprime `New article available! (Read more...)`.

Crear una implementación predeterminada no requiere que cambiemos nada en la
implementación de `Summary` en `SocialPost` del listado 10-13. La razón es que
la sintaxis para sobrescribir una implementación predeterminada es la misma que
la sintaxis para implementar un método de un trait que no tiene una
implementación predeterminada.

Las implementaciones predeterminadas pueden llamar a otros métodos del mismo
trait, incluso si esos otros métodos no tienen una implementación
predeterminada. De esta forma, un trait puede proporcionar mucha funcionalidad
útil y solo exigir a los implementadores que especifiquen una pequeña parte de
ella. Por ejemplo, podríamos definir el trait `Summary` con un método
`summarize_author` cuya implementación sea obligatoria y, después, definir un
método `summarize` con una implementación predeterminada que llame al método
`summarize_author`:

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/lib.rs:here}}
```

Para usar esta versión de `Summary`, solo necesitamos definir
`summarize_author` cuando implementamos el trait en un tipo:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/lib.rs:impl}}
```

Después de definir `summarize_author`, podemos llamar a `summarize` en
instancias de la estructura `SocialPost`, y la implementación predeterminada de
`summarize` llamará a la definición de `summarize_author` que hayamos
proporcionado. Como hemos implementado `summarize_author`, el trait `Summary`
nos ha dado el comportamiento del método `summarize` sin exigirnos escribir más
código. Así es como se ve:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/main.rs:here}}
```

Este código imprime `1 new post: (Read more from @horse_ebooks...)`.

Ten en cuenta que no es posible llamar a la implementación predeterminada desde
una implementación que sobrescribe ese mismo método.

<!-- Old headings. Do not remove or links may break. -->

<a id="traits-as-parameters"></a>

### Usar traits como parámetros {#using-traits-as-parameters}

Ahora que sabes definir e implementar traits, podemos explorar cómo usar traits
para definir funciones que acepten muchos tipos distintos. Usaremos el trait
`Summary` que implementamos en los tipos `NewsArticle` y `SocialPost` del
listado 10-13 para definir una función `notify` que llame al método `summarize`
sobre su parámetro `item`, que es de algún tipo que implementa el trait
`Summary`. Para ello, usamos la sintaxis `impl Trait`, así:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-04-traits-as-parameters/src/lib.rs:here}}
```

En lugar de un tipo concreto para el parámetro `item`, especificamos la palabra
clave `impl` y el nombre del trait. Este parámetro acepta cualquier tipo que
implemente el trait especificado. En el cuerpo de `notify`, podemos llamar a
cualquier método de `item` que provenga del trait `Summary`, como `summarize`.
Podemos llamar a `notify` y pasarle cualquier instancia de `NewsArticle` o
`SocialPost`. El código que llame a la función con cualquier otro tipo, como un
`String` o un `i32`, no compilará, porque esos tipos no implementan `Summary`.

<!-- Old headings. Do not remove or links may break. -->

<a id="fixing-the-largest-function-with-trait-bounds"></a>

#### Sintaxis de restricciones de trait {#trait-bound-syntax}

La sintaxis `impl Trait` funciona para casos sencillos, pero en realidad es
azúcar sintáctico para una forma más larga conocida como _restricción de trait_;
tiene este aspecto:

```rust,ignore
pub fn notify<T: Summary>(item: &T) {
    println!("Breaking news! {}", item.summarize());
}
```

Esta forma más larga es equivalente al ejemplo de la sección anterior, pero es
más verbosa. Colocamos las restricciones de trait en la declaración del
parámetro de tipo genérico, después de dos puntos y entre corchetes angulares.

La sintaxis `impl Trait` es cómoda y produce un código más conciso en casos
simples, mientras que la sintaxis completa de restricciones de trait puede
expresar más complejidad en otros casos. Por ejemplo, podemos tener dos
parámetros que implementen `Summary`. Hacerlo con la sintaxis `impl Trait` se ve
así:

```rust,ignore
pub fn notify(item1: &impl Summary, item2: &impl Summary) {
```

Usar `impl Trait` es apropiado si queremos que esta función permita que `item1`
y `item2` tengan tipos distintos (siempre que ambos tipos implementen
`Summary`). Sin embargo, si queremos obligar a que ambos parámetros tengan el
mismo tipo, debemos usar una restricción de trait, así:

```rust,ignore
pub fn notify<T: Summary>(item1: &T, item2: &T) {
```

El tipo genérico `T` especificado como el tipo de los parámetros `item1` e
`item2` restringe la función de modo que el tipo concreto del valor pasado como
argumento para `item1` e `item2` debe ser el mismo.

<!-- Old headings. Do not remove or links may break. -->

<a id="specifying-multiple-trait-bounds-with-the--syntax"></a>

#### Múltiples restricciones de trait con la sintaxis `+` {#multiple-trait-bounds-with-the--syntax}

También podemos especificar más de una restricción de trait. Supongamos que
queremos que `notify` use el formato de visualización además de `summarize` en
`item`: especificamos en la definición de `notify` que `item` debe implementar
tanto `Display` como `Summary`. Podemos hacerlo con la sintaxis `+`:

```rust,ignore
pub fn notify(item: &(impl Summary + Display)) {
```

La sintaxis `+` también es válida con restricciones de trait en tipos genéricos:

```rust,ignore
pub fn notify<T: Summary + Display>(item: &T) {
```

Con las dos restricciones de trait especificadas, el cuerpo de `notify` puede
llamar a `summarize` y usar `{}` para formatear `item`.

#### Restricciones de trait más claras con cláusulas `where` {#clearer-trait-bounds-with-where-clauses}

Usar demasiadas restricciones de trait tiene sus desventajas. Cada genérico
tiene sus propias restricciones de trait, por lo que las funciones con varios
parámetros de tipo genérico pueden contener mucha información de restricciones
de trait entre el nombre de la función y su lista de parámetros, lo que hace que
la firma de la función sea difícil de leer. Por esta razón, Rust tiene una
sintaxis alternativa para especificar restricciones de trait dentro de una
cláusula `where` después de la firma de la función. En lugar de escribir esto:

```rust,ignore
fn some_function<T: Display + Clone, U: Clone + Debug>(t: &T, u: &U) -> i32 {
```

podemos usar una cláusula `where`, así:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-07-where-clause/src/lib.rs:here}}
```

La firma de esta función está menos recargada: el nombre de la función, la lista
de parámetros y el tipo de retorno están más cerca unos de otros, de forma
similar a una función sin muchas restricciones de trait.

### Devolver tipos que implementan traits {#returning-types-that-implement-traits}

También podemos usar la sintaxis `impl Trait` en la posición de retorno para
devolver un valor de algún tipo que implementa un trait, como se muestra aquí:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-05-returning-impl-trait/src/lib.rs:here}}
```

Al usar `impl Summary` como tipo de retorno, especificamos que la función
`returns_summarizable` devuelve algún tipo que implementa el trait `Summary`
sin nombrar el tipo concreto. En este caso, `returns_summarizable` devuelve un
`SocialPost`, pero el código que llama a esta función no necesita saberlo.

La capacidad de especificar un tipo de retorno solo por el trait que implementa
es especialmente útil en el contexto de las clausuras y los iteradores, que
veremos en el capítulo 13. Las clausuras y los iteradores crean tipos que solo
el compilador conoce o tipos que son muy largos de especificar. La sintaxis
`impl Trait` te permite especificar de forma concisa que una función devuelve
algún tipo que implementa el trait `Iterator` sin necesidad de escribir un tipo
muy largo.

Sin embargo, solo puedes usar `impl Trait` si devuelves un único tipo. Por
ejemplo, este código, que devuelve un `NewsArticle` o un `SocialPost` con el
tipo de retorno especificado como `impl Summary`, no funcionaría:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-06-impl-trait-returns-one-type/src/lib.rs:here}}
```

Devolver un `NewsArticle` o un `SocialPost` no está permitido debido a las
restricciones sobre cómo se implementa la sintaxis `impl Trait` en el
compilador. Veremos cómo escribir una función con este comportamiento en la
sección [«Usar objetos trait para abstraer el comportamiento compartido»][trait-objects]<!-- ignore --> del capítulo 18.

### Usar restricciones de trait para implementar métodos de forma condicional {#using-trait-bounds-to-conditionally-implement-methods}

Al usar una restricción de trait con un bloque `impl` que utiliza parámetros de
tipo genérico, podemos implementar métodos de forma condicional para tipos que
implementan los traits especificados. Por ejemplo, el tipo `Pair<T>` del listado
10-15 siempre implementa la función `new` para devolver una nueva instancia de
`Pair<T>` (recuerda, de la sección [«Sintaxis de métodos»][methods]<!-- ignore -->
del capítulo 5, que `Self` es un alias del tipo del bloque `impl`, que en este
caso es `Pair<T>`). Pero en el siguiente bloque `impl`, `Pair<T>` solo
implementa el método `cmp_display` si su tipo interno `T` implementa el trait
`PartialOrd`, que permite la comparación, _y_ el trait `Display`, que permite la
impresión.

<Listing number="10-15" file-name="src/lib.rs" caption="Implementar métodos de forma condicional en un tipo genérico según las restricciones de trait">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-15/src/lib.rs}}
```

</Listing>

También podemos implementar un trait de forma condicional para cualquier tipo
que implemente otro trait. Una implementación de un trait para cualquier tipo
que cumpla las restricciones de trait se denomina _implementación blanket_
(general) y se usa ampliamente en la biblioteca estándar de Rust. Por
ejemplo, la biblioteca estándar implementa el trait `ToString` para cualquier
tipo que implemente el trait `Display`. El bloque `impl` de la biblioteca
estándar se parece a este código:

```rust,ignore
impl<T: Display> ToString for T {
    // --snip--
}
```

Como la biblioteca estándar tiene esta implementación blanket, podemos llamar
al método `to_string` definido por el trait `ToString` en cualquier tipo que
implemente el trait `Display`. Por ejemplo, podemos convertir enteros en sus
valores `String` correspondientes así, porque los enteros implementan `Display`:

```rust
let s = 3.to_string();
```

Las implementaciones blanket aparecen en la documentación del trait, en la
sección «Implementors».

Los traits y las restricciones de trait nos permiten escribir código que usa
parámetros de tipo genéricos para reducir la duplicación, pero también indicar
al compilador que queremos que el tipo genérico tenga un comportamiento
concreto. El compilador puede entonces usar la información de las restricciones
de trait para comprobar que todos los tipos concretos usados con nuestro código
proporcionan el comportamiento correcto. En los lenguajes con tipado dinámico,
obtendríamos un error en tiempo de ejecución si llamáramos a un método de un
tipo que no lo define. Pero Rust traslada estos errores al tiempo de compilación,
de modo que nos obliga a corregir los problemas antes de que nuestro código
pueda siquiera ejecutarse. Además, no tenemos que escribir código que compruebe
el comportamiento en tiempo de ejecución, porque ya lo hemos comprobado en
tiempo de compilación. Esto mejora el rendimiento sin tener que renunciar a la
flexibilidad de los genéricos.

[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[methods]: ch05-03-method-syntax.html#method-syntax
