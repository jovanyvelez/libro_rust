## Tipos avanzados {#advanced-types}

El sistema de tipos de Rust tiene algunas características que hemos mencionado
hasta ahora pero que aún no hemos analizado. Empezaremos hablando de los
newtypes en general y examinaremos por qué son útiles como tipos. Después
pasaremos a los alias de tipo, una característica similar a los newtypes pero
con una semántica ligeramente distinta. También hablaremos del tipo `!` y de los
tipos de tamaño dinámico.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-newtype-pattern-for-type-safety-and-abstraction"></a>

### Seguridad de tipos y abstracción con el patrón newtype {#type-safety-and-abstraction-with-the-newtype-pattern}

Esta sección supone que ya has leído la sección anterior [«Implementar traits
externos con el patrón newtype»][newtype]<!-- ignore -->. El patrón newtype
también es útil para tareas que van más allá de las que hemos visto hasta ahora,
como imponer estáticamente que los valores nunca se confundan e indicar las
unidades de un valor. Viste un ejemplo del uso de newtypes para indicar
unidades en el listado 20-16: recuerda que las estructuras `Millimeters` y
`Meters` envolvían valores `u32` en un newtype. Si escribiéramos una función con
un parámetro de tipo `Millimeters`, no podríamos compilar un programa que
intentara llamar por error a esa función con un valor de tipo `Meters` o con un
`u32` simple.

También podemos usar el patrón newtype para abstraer algunos detalles de
implementación de un tipo: el nuevo tipo puede exponer una API pública distinta
de la API del tipo interno privado.

Los newtypes también pueden ocultar la implementación interna. Por ejemplo,
podríamos proporcionar un tipo `People` que envuelva un
`HashMap<i32, String>` que almacena el ID de una persona asociado a su nombre.
El código que use `People` solo interactuaría con la API pública que
proporcionamos, como un método para añadir una cadena con un nombre a la colección
`People`; ese código no necesitaría saber que internamente asignamos un ID
`i32` a los nombres. El patrón newtype es una forma ligera de lograr la
encapsulación para ocultar los detalles de implementación, de la que hablamos
en la sección [«La encapsulación oculta los detalles de
implementación»][encapsulation-that-hides-implementation-details]<!-- ignore -->
del capítulo 18.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-type-synonyms-with-type-aliases"></a>

### Sinónimos de tipo y alias de tipo {#type-synonyms-and-type-aliases}

Rust ofrece la posibilidad de declarar un _alias de tipo_ para dar otro nombre
a un tipo existente. Para ello usamos la palabra clave `type`. Por ejemplo,
podemos crear el alias `Kilometers` para `i32` así:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-04-kilometers-alias/src/main.rs:here}}
```

Ahora el alias `Kilometers` es un _sinónimo_ de `i32`; a diferencia de los
tipos `Millimeters` y `Meters` que creamos en el listado 20-16, `Kilometers` no
es un tipo nuevo y separado. Los valores que tienen el tipo `Kilometers` se
tratarán igual que los valores de tipo `i32`:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-04-kilometers-alias/src/main.rs:there}}
```

Como `Kilometers` e `i32` son el mismo tipo, podemos sumar valores de ambos
tipos y podemos pasar valores `Kilometers` a funciones que aceptan parámetros
`i32`. Sin embargo, con este método no obtenemos las ventajas de la
comprobación de tipos que nos ofrece el patrón newtype del que hablamos antes.
En otras palabras, si en algún momento mezclamos valores `Kilometers` e `i32`,
el compilador no nos dará un error.

El caso de uso principal de los sinónimos de tipo es reducir la repetición. Por
ejemplo, podríamos tener un tipo largo como este:

```rust,ignore
Box<dyn Fn() + Send + 'static>
```

Escribir este tipo largo en las firmas de funciones y como anotaciones de tipo
por todo el código puede resultar tedioso y propenso a errores. Imagina tener
un proyecto lleno de código como el del listado 20-25.

<Listing number="20-25" caption="Uso de un tipo largo en muchos lugares">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-25/src/main.rs:here}}
```

</Listing>

Un alias de tipo hace que este código sea más manejable al reducir la
repetición. En el listado 20-26, hemos introducido un alias llamado `Thunk`
para el tipo extenso y podemos reemplazar todos los usos del tipo por el alias
más corto `Thunk`.

<Listing number="20-26" caption="Introducción de un alias de tipo, `Thunk`, para reducir la repetición">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-26/src/main.rs:here}}
```

</Listing>

¡Este código es mucho más fácil de leer y escribir! Elegir un nombre
significativo para un alias de tipo también puede ayudar a comunicar tu
intención (_thunk_ es una palabra para código que se evaluará más adelante, así
que es un nombre apropiado para una clausura que se almacena).

Los alias de tipo también se usan habitualmente con el tipo `Result<T, E>` para
reducir la repetición. Considera el módulo `std::io` de la biblioteca estándar.
Las operaciones de E/S a menudo devuelven un `Result<T, E>` para manejar las
situaciones en las que fallan. Esta biblioteca tiene una
estructura `std::io::Error` que representa todos los posibles errores de E/S.
Muchas de las funciones de `std::io` devuelven `Result<T, E>` donde la `E` es
`std::io::Error`, como estas funciones del trait `Write`:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-05-write-trait/src/lib.rs}}
```

El `Result<..., Error>` se repite mucho. Por ello, `std::io` tiene esta
declaración de alias de tipo:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-06-result-alias/src/lib.rs:here}}
```

Como esta declaración está en el módulo `std::io`, podemos usar el alias
totalmente cualificado `std::io::Result<T>`; es decir, un `Result<T, E>` con la
`E` rellenada con `std::io::Error`. Las firmas de las funciones del trait
`Write` acaban pareciéndose a esto:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-06-result-alias/src/lib.rs:there}}
```

El alias de tipo ayuda de dos formas: hace que el código sea más fácil de
escribir _y_ nos da una interfaz coherente en todo `std::io`. Como es un alias,
no es más que otro `Result<T, E>`, lo que significa que podemos usar con él
cualquier método que funcione con `Result<T, E>`, además de sintaxis especial
como el operador `?`.

### El tipo never, que nunca retorna {#the-never-type-that-never-returns}

Rust tiene un tipo especial llamado `!` que en la jerga de la teoría de tipos se
conoce como el _tipo vacío_ porque no tiene valores. Preferimos llamarlo _tipo
never_ porque ocupa el lugar del tipo de retorno cuando una función nunca
retorna. Aquí tienes un ejemplo:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-07-never-type/src/lib.rs:here}}
```

Este código se lee como «la función `bar` retorna el tipo never». Las
funciones que retornan el tipo never se llaman _funciones divergentes_. No
podemos crear valores de tipo `!`, así que `bar` nunca podrá retornar.

Pero ¿de qué sirve un tipo para el que nunca puedes crear valores? Recuerda el
código del listado 2-5, que forma parte del juego de adivinanzas; hemos
reproducido un fragmento aquí en el listado 20-27.

<Listing number="20-27" caption="Un `match` con una rama que termina en `continue`">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:ch19}}
```

</Listing>

En su momento, pasamos por alto algunos detalles de este código. En la sección
[«La construcción de control de flujo `match`»][the-match-control-flow-construct]<!-- ignore -->
del capítulo 6, comentamos que todas las ramas de `match` deben devolver el
mismo tipo. Así, por ejemplo, el siguiente código no funciona:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-08-match-arms-different-types/src/main.rs:here}}
```

El tipo de `guess` en este código tendría que ser un entero _y_ una cadena, y
Rust requiere que `guess` tenga un solo tipo. Entonces, ¿qué devuelve
`continue`? ¿Cómo se nos permitió devolver un `u32` desde una rama y tener otra
rama que termina en `continue` en el listado 20-27?

Como habrás adivinado, `continue` tiene un valor `!`. Es decir, cuando Rust
calcula el tipo de `guess`, mira ambas ramas, la primera con un valor
de tipo `u32` y la segunda con un valor `!`. Como `!` nunca puede tener un
valor, Rust decide que el tipo de `guess` es `u32`.

La forma formal de describir este comportamiento es que las expresiones de
tipo `!` pueden convertirse mediante coerción en cualquier otro tipo. Podemos terminar
esta rama de `match` con `continue` porque `continue` no devuelve un valor; en
cambio, devuelve el control a la parte superior del bucle, así que en el caso
`Err` nunca asignamos un valor a `guess`.

El tipo never también es útil con la macro `panic!`. Recuerda la función
`unwrap` que llamamos sobre valores `Option<T>` para producir un valor o un
panic, con esta definición:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-09-unwrap-definition/src/lib.rs:here}}
```

En este código ocurre lo mismo que en el `match` del listado 20-27: Rust ve que
`val` tiene el tipo `T` y que `panic!` tiene el tipo `!`, así que el resultado de
la expresión `match` completa es `T`. Este código funciona porque `panic!` no
produce un valor; termina el programa. En el caso `None`, no devolveremos un
valor desde `unwrap`, así que este código es válido.

Una última expresión que tiene el tipo `!` es un bucle:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-10-loop-returns-never/src/main.rs:here}}
```

Aquí, el bucle nunca termina, así que `!` es el tipo de la expresión. Sin
embargo, esto no sería cierto si incluyéramos un `break`, porque el bucle
terminaría cuando llegara al `break`.

### Tipos de tamaño dinámico y el trait `Sized` {#dynamically-sized-types-and-the-sized-trait}

Rust necesita conocer ciertos detalles sobre sus tipos, como cuánto espacio
asignar para un valor de un tipo concreto. Esto deja una parte de su sistema de
tipos un poco confusa al principio: el concepto de _tipos de tamaño dinámico_.
A veces se les llama _DST_ o tipos sin tamaño conocido; estos tipos nos permiten
escribir código con valores cuyo tamaño solo podemos conocer en tiempo de
ejecución.

Analicemos en detalle un tipo de tamaño dinámico llamado `str`, que hemos estado
usando a lo largo del libro. Así es: no `&str`, sino `str` por sí mismo, es un
DST. En muchos casos, como al almacenar texto introducido por un usuario, no
podemos saber cuánto mide la cadena hasta el momento de la ejecución. Eso significa
que no podemos crear una variable de tipo `str`, ni podemos aceptar un argumento
de tipo `str`. Considera el siguiente código, que no funciona:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-11-cant-create-str/src/main.rs:here}}
```

Rust necesita saber cuánta memoria asignar para cualquier valor de un tipo
concreto, y todos los valores de un tipo deben usar la misma cantidad de
memoria. Si Rust nos permitiera escribir este código, estos dos valores `str`
tendrían que ocupar la misma cantidad de espacio. Pero tienen longitudes
distintas: `s1` necesita 12 bytes de almacenamiento y `s2` necesita 15. Por eso
no es posible crear una variable que contenga un tipo de tamaño dinámico.

Entonces, ¿qué hacemos? En este caso, ya sabes la respuesta: hacemos que el
tipo de `s1` y `s2` sea un slice de cadena (`&str`) en lugar de `str`. Recuerda
que, en la sección [«Slices de cadena»][string-slices]<!-- ignore --> del capítulo 4,
la estructura de datos slice solo almacena la posición inicial y la longitud
del slice. Así, aunque `&T` es un único valor que almacena la dirección de
memoria donde se encuentra el `T`, un slice de cadena consta de _dos_ valores: la
dirección del `str` y su longitud. Por lo tanto, podemos conocer el tamaño de un
valor de slice de cadena en tiempo de compilación: es el doble del tamaño de
un `usize`. Es decir, siempre conocemos el tamaño de un slice de cadena, sin
importar cuánto mida la cadena a la que hace referencia. En general, esta es la
forma en que se usan los tipos de tamaño dinámico en Rust: tienen un fragmento
adicional de metadatos que almacena el tamaño de la información dinámica. La
regla de oro de los tipos de tamaño dinámico es que siempre debemos poner los
valores de tipos de tamaño dinámico detrás de algún tipo de puntero.

Podemos combinar `str` con todo tipo de punteros: por ejemplo, `Box<str>` o
`Rc<str>`. De hecho, ya has visto esto antes, pero con un tipo de tamaño
dinámico diferente: los objetos trait. Cada trait da lugar a un tipo de tamaño
dinámico al que podemos referirnos usando el nombre del trait. En la sección
[«Usar objetos trait para abstraer comportamiento
compartido»][using-trait-objects-to-abstract-over-shared-behavior]<!--
ignore --> del capítulo 18, mencionamos que para usar traits como objetos trait,
debemos ponerlos detrás de un puntero, como `&dyn Trait` o `Box<dyn Trait>`
(`Rc<dyn Trait>` también funcionaría).

Para trabajar con DST, Rust proporciona el trait `Sized` para determinar si el
tamaño de un tipo se conoce o no en tiempo de compilación. Este trait se
implementa automáticamente para todo aquello cuyo tamaño se conoce en tiempo de
compilación. Además, Rust añade implícitamente una restricción de trait sobre
`Sized` a todas las funciones genéricas. Es decir, una definición de función
genérica como esta:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-12-generic-fn-definition/src/lib.rs}}
```

en realidad se trata como si hubiéramos escrito esto:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-13-generic-implicit-sized-bound/src/lib.rs}}
```

De forma predeterminada, las funciones genéricas solo funcionarán con tipos que
tengan un tamaño conocido en tiempo de compilación. Sin embargo, puedes usar la
siguiente sintaxis especial para relajar esta restricción:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-14-generic-maybe-sized/src/lib.rs}}
```

Una restricción de trait sobre `?Sized` significa «`T` puede o no ser
`Sized`», y esta notación anula la regla predeterminada de que los
tipos genéricos deben tener un tamaño conocido en tiempo de compilación. La
sintaxis `?Trait` con este significado solo está disponible para `Sized`, no
para ningún otro trait.

Ten en cuenta también que cambiamos el tipo del parámetro `t` de `T` a `&T`.
Como puede que el tipo no sea `Sized`, necesitamos usarlo detrás de algún tipo
de puntero. En este caso, hemos elegido una referencia.

A continuación, ¡hablaremos de funciones y clausuras!

[encapsulation-that-hides-implementation-details]: ch18-01-what-is-oo.html#encapsulation-that-hides-implementation-details
[string-slices]: ch04-03-slices.html#string-slices
[the-match-control-flow-construct]: ch06-02-match.html#the-match-control-flow-construct
[using-trait-objects-to-abstract-over-shared-behavior]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
