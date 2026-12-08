## Funciones y clausuras avanzadas {#advanced-functions-and-closures}

Esta sección explora algunas características avanzadas relacionadas con las
funciones y las clausuras, incluidos los punteros a función y cómo devolver
clausuras.

### Punteros a función {#function-pointers}

Hemos hablado de cómo pasar clausuras a funciones; ¡también puedes pasar
funciones normales a funciones! Esta técnica es útil cuando quieres pasar una
función que ya has definido en lugar de definir una nueva clausura. Las
funciones se convierten por coerción al tipo `fn` (con _f_ minúscula), que no
debe confundirse con el trait de clausura `Fn`. El tipo `fn` se llama _puntero
a función_. Pasar funciones mediante punteros a función te permite usar
funciones como argumentos de otras funciones.

La sintaxis para indicar que un parámetro es un puntero a función es similar a
la de las clausuras, como se muestra en el listado 20-28, donde hemos definido
una función `add_one` que suma 1 a su parámetro. La función `do_twice` toma dos
parámetros: un puntero a función que puede apuntar a cualquier función que tome
un parámetro `i32` y devuelva un `i32`, y un valor `i32`. La función `do_twice` llama dos
veces a la función `f`, pasándole el valor `arg`, y luego suma los dos
resultados de las llamadas. La función `main` llama a `do_twice` con los
argumentos `add_one` y `5`.

<Listing number="20-28" file-name="src/main.rs" caption="Uso del tipo `fn` para aceptar un puntero a función como argumento">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-28/src/main.rs}}
```

</Listing>

Este código imprime `The answer is: 12`. Especificamos que el parámetro `f` de
`do_twice` es un `fn` que toma un parámetro de tipo `i32` y devuelve un `i32`.
Después podemos llamar a `f` en el cuerpo de `do_twice`. En `main`, podemos
pasar el nombre de la función `add_one` como primer argumento a `do_twice`.

A diferencia de las clausuras, `fn` es un tipo en lugar de un trait, así que
especificamos `fn` directamente como tipo del parámetro en lugar de declarar un
parámetro de tipo genérico con uno de los traits `Fn` como restricción de
trait.

Los punteros a función implementan los tres traits de clausura (`Fn`, `FnMut` y
`FnOnce`), lo que significa que siempre puedes pasar un puntero a función como
argumento de una función que espera una clausura. Es mejor escribir funciones
usando un tipo genérico y uno de los traits de clausura, de modo que tus
funciones puedan aceptar tanto funciones como clausuras.

Dicho esto, un ejemplo de cuándo querrías aceptar solo `fn` y no clausuras es
al interactuar con código externo que no tiene clausuras: las funciones de C
pueden aceptar funciones como argumentos, pero C no tiene clausuras.

Como ejemplo de cuándo podrías usar una clausura definida en línea o una
función con nombre, veamos un uso del método `map` que proporciona el trait
`Iterator` de la biblioteca estándar. Para usar el método `map` y convertir un
vector de números en un vector de cadenas, podríamos usar una clausura, como en
el listado 20-29.

<Listing number="20-29" caption="Uso de una clausura con el método `map` para convertir números en cadenas">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-29/src/main.rs:here}}
```

</Listing>

O podríamos nombrar una función como argumento de `map` en lugar de la
clausura. El listado 20-30 muestra cómo sería.

<Listing number="20-30" caption="Uso de la función `String::to_string` con el método `map` para convertir números en cadenas">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-30/src/main.rs:here}}
```

</Listing>

Ten en cuenta que debemos usar la sintaxis totalmente cualificada de la que
hablamos en la sección [«Traits avanzados»][advanced-traits]<!-- ignore -->
porque hay varias funciones disponibles llamadas `to_string`.

Aquí usamos la función `to_string` definida en el trait `ToString`, que la
biblioteca estándar ha implementado para cualquier tipo que implemente
`Display`.

Como vimos en la sección [«Valores de enumeración»][enum-values]<!-- ignore -->
del capítulo 6, el nombre de cada variante de enumeración que definimos
también se convierte en una función inicializadora. Podemos usar estas
funciones inicializadoras como punteros a función que implementan los traits de
clausura, lo que significa que podemos especificar las funciones inicializadoras
como argumentos de métodos que toman clausuras, como se ve en el listado 20-31.

<Listing number="20-31" caption="Uso de un inicializador de enumeración con el método `map` para crear una instancia de `Status` a partir de números">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-31/src/main.rs:here}}
```

</Listing>

Aquí creamos instancias de `Status::Value` usando cada valor `u32` del rango
sobre el que se llama a `map`, mediante la función inicializadora de
`Status::Value`. Algunas personas prefieren este estilo y otras prefieren usar
clausuras. Ambos estilos compilan al mismo código, así que usa el que te
resulte más claro.

### Devolver clausuras {#returning-closures}

Las clausuras están representadas por traits, lo que significa que no puedes
devolver clausuras directamente. En la mayoría de los casos en los que
querrías devolver un trait, puedes usar en su lugar el tipo concreto que
implementa el trait como valor de retorno de la función. Sin embargo, por lo
general no puedes hacer eso con las clausuras, porque no tienen un tipo concreto
que se pueda devolver; por ejemplo, no se te permite usar el puntero a función
`fn` como tipo de retorno si la clausura captura valores de su ámbito.

En su lugar, normalmente usarás la sintaxis `impl Trait` que aprendimos en el
capítulo 10. Puedes devolver cualquier tipo de función usando `Fn`, `FnOnce` y
`FnMut`. Por ejemplo, el código del listado 20-32 compilará sin problemas.

<Listing number="20-32" caption="Devolver una clausura desde una función usando la sintaxis `impl Trait`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-32/src/lib.rs}}
```

</Listing>

Sin embargo, como señalamos en la sección [«Inferir y anotar los tipos de las
clausuras»][closure-types]<!-- ignore --> del capítulo 13, cada clausura
también es un tipo propio y distinto. Si necesitas trabajar con varias funciones
que tienen la misma firma pero implementaciones distintas, tendrás que usar un
objeto trait para ellas. Considera qué ocurre si escribes código como el del
listado 20-33.

<Listing file-name="src/main.rs" number="20-33" caption="Crear un `Vec<T>` de clausuras definidas por funciones que devuelven tipos `impl Fn`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-33/src/main.rs}}
```

</Listing>

Aquí tenemos dos funciones, `returns_closure` y `returns_initialized_closure`,
que devuelven ambas `impl Fn(i32) -> i32`. Observa que las clausuras que
devuelven son distintas, aunque implementan el mismo tipo. Si intentamos
compilar esto, Rust nos hace saber que no funcionará:

```text
{{#include ../listings/ch20-advanced-features/listing-20-33/output.txt}}
```

El mensaje de error nos dice que, cada vez que devolvemos un `impl Trait`, Rust
crea un _tipo opaco_ único, un tipo en el que no podemos ver los detalles de lo
que Rust construye para nosotros, ni podemos adivinar el tipo que Rust generará
para escribirlo nosotros mismos. Así, aunque estas funciones devuelven
clausuras que implementan el mismo trait, `Fn(i32) -> i32`, los tipos opacos
que Rust genera para cada una son distintos. (Esto es similar a cómo Rust
produce tipos concretos distintos para bloques asíncronos distintos, incluso
cuando tienen el mismo tipo de salida, como vimos en [«El tipo `Pin` y el trait
`Unpin`»][future-types]<!-- ignore --> del capítulo 17.) Ya hemos visto una
solución a este problema varias veces: podemos usar un objeto trait, como en el
listado 20-34.

<Listing number="20-34" caption="Crear un `Vec<T>` de clausuras definidas por funciones que devuelven `Box<dyn Fn>` para que tengan el mismo tipo">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-34/src/main.rs:here}}
```

</Listing>

Este código compilará sin problemas. Para obtener más información sobre los
objetos trait, consulta la sección [«Usar objetos trait para abstraer
comportamiento compartido»][trait-objects]<!-- ignore --> del capítulo 18.

A continuación, ¡veamos las macros!

[advanced-traits]: ch20-02-advanced-traits.html#advanced-traits
[enum-values]: ch06-01-defining-an-enum.html#enum-values
[closure-types]: ch13-01-closures.html#closure-type-inference-and-annotation
[future-types]: ch17-03-more-futures.html
[trait-objects]: ch18-02-trait-objects.html
