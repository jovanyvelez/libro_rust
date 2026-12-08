<!-- Old headings. Do not remove or links may break. -->

<a id="treating-smart-pointers-like-regular-references-with-the-deref-trait"></a>
<a id="treating-smart-pointers-like-regular-references-with-deref"></a>

## Tratar los punteros inteligentes como referencias normales {#treating-smart-pointers-like-regular-references}

Implementar el trait `Deref` te permite personalizar el comportamiento del
_operador de desreferenciación_ (*dereference operator*) `*` (que no debe
confundirse con el operador de multiplicación o el operador glob). Al implementar
`Deref` de modo que un puntero inteligente pueda tratarse como una referencia
normal, puedes escribir código que opere con referencias y usar ese mismo código
también con punteros inteligentes.

Primero veamos cómo funciona el operador de desreferenciación con referencias
normales. Después, intentaremos definir un tipo personalizado que se comporte
como `Box<T>` y veremos por qué el operador de desreferenciación no funciona en
nuestro tipo recién definido como lo hace con una referencia. Exploraremos cómo
la implementación del trait `Deref` permite que los punteros inteligentes
funcionen de forma similar a las referencias. Luego, veremos la característica
de coerción de desreferencia de Rust y cómo nos permite trabajar tanto con
referencias como con punteros inteligentes.

<!-- Old headings. Do not remove or links may break. -->

<a id="following-the-pointer-to-the-value-with-the-dereference-operator"></a>
<a id="following-the-pointer-to-the-value"></a>

### Seguir la referencia hasta el valor {#following-the-reference-to-the-value}

Una referencia normal es un tipo de puntero, y una forma de concebir un puntero
es como una flecha hacia un valor almacenado en otro lugar. En el listado 15-6,
creamos una referencia a un valor `i32` y luego usamos el operador de
desreferenciación para seguir la referencia hasta el valor.

<Listing number="15-6" file-name="src/main.rs" caption="Usar el operador de desreferenciación para seguir una referencia a un valor `i32`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-06/src/main.rs}}
```

</Listing>

La variable `x` contiene un valor `i32` igual a `5`. Hacemos que `y` sea una
referencia a `x`. Podemos afirmar que `x` es igual a `5`. Sin embargo, si
queremos hacer una aserción sobre el valor de `y`, tenemos que usar `*y` para
seguir la referencia hasta el valor al que apunta (de ahí, _desreferenciar_)
para que el compilador pueda comparar el valor real. Una vez que
desreferenciamos `y`, tenemos acceso al valor entero al que apunta `y`, que
podemos comparar con `5`.

Si en su lugar intentáramos escribir `assert_eq!(5, y);`, obtendríamos este
error de compilación:

```console
{{#include ../listings/ch15-smart-pointers/output-only-01-comparing-to-reference/output.txt}}
```

No se permite comparar un número con una referencia a un número porque son
tipos diferentes. Debemos usar el operador de desreferenciación para seguir la
referencia hasta el valor al que apunta.

### Usar `Box<T>` como una referencia {#using-boxt-like-a-reference}

Podemos reescribir el código del listado 15-6 para usar un `Box<T>` en lugar de
una referencia; el operador de desreferenciación usado con el `Box<T>` del
listado 15-7 funciona de la misma forma que el operador de desreferenciación
usado con la referencia del listado 15-6.

<Listing number="15-7" file-name="src/main.rs" caption="Usar el operador de desreferenciación en un `Box<i32>`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-07/src/main.rs}}
```

</Listing>

La principal diferencia entre el listado 15-7 y el listado 15-6 es que aquí
hacemos que `y` sea una instancia de una caja que apunta a una copia del valor de
`x`, en lugar de una referencia que apunta al valor de `x`. En la última
aserción, podemos usar el operador de desreferenciación para seguir el puntero
de la caja de la misma forma que lo hicimos cuando `y` era una referencia. A
continuación, definiremos nuestro propio tipo de caja para explorar qué tiene de
especial `Box<T>` que nos permite usar el operador de desreferenciación.

### Definir nuestro propio puntero inteligente {#defining-our-own-smart-pointer}

Vamos a construir un tipo envoltorio (*wrapper type*) similar al tipo `Box<T>`
que proporciona la biblioteca estándar para comprobar cómo, de forma
predeterminada, los punteros inteligentes se comportan de manera distinta a las
referencias. Después, veremos cómo añadir la capacidad de usar el operador de
desreferenciación.

> Nota: Hay una gran diferencia entre el tipo `MyBox<T>` que vamos a construir y
> el `Box<T>` real: nuestra versión no almacenará sus datos en el montículo.
> Centramos este ejemplo en `Deref`, así que el lugar donde se almacenan
> realmente los datos es menos importante que el comportamiento similar al de
> un puntero.

El tipo `Box<T>` se define en última instancia como una estructura de tupla con
un elemento, así que el listado 15-8 define un tipo `MyBox<T>` de la misma
forma. También definiremos una función `new` que coincida con la función `new`
definida en `Box<T>`.

<Listing number="15-8" file-name="src/main.rs" caption="Definir un tipo `MyBox<T>`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-08/src/main.rs:here}}
```

</Listing>

Definimos una estructura llamada `MyBox` y declaramos un parámetro genérico `T`
porque queremos que nuestro tipo contenga valores de cualquier tipo. El tipo
`MyBox` es una estructura de tupla con un elemento de tipo `T`. La función
`MyBox::new` toma un parámetro de tipo `T` y devuelve una instancia de `MyBox`
que contiene el valor recibido.

Intentemos añadir la función `main` del listado 15-7 al listado 15-8 y cambiarla
para que use el tipo `MyBox<T>` que hemos definido en lugar de `Box<T>`. El
código del listado 15-9 no compilará, porque Rust no sabe cómo desreferenciar
`MyBox`.

<Listing number="15-9" file-name="src/main.rs" caption="Intentar usar `MyBox<T>` de la misma forma en que usamos referencias y `Box<T>`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-09/src/main.rs:here}}
```

</Listing>

Este es el error de compilación resultante:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-09/output.txt}}
```

Nuestro tipo `MyBox<T>` no se puede desreferenciar porque no hemos implementado
esa capacidad en nuestro tipo. Para habilitar la desreferenciación con el
operador `*`, implementamos el trait `Deref`.

<!-- Old headings. Do not remove or links may break. -->

<a id="treating-a-type-like-a-reference-by-implementing-the-deref-trait"></a>

### Implementar el trait `Deref` {#implementing-the-deref-trait}

Como se explicó en [«Implementar un trait en un tipo»][impl-trait]<!-- ignore -->
en el capítulo 10, para implementar un trait debemos proporcionar
implementaciones de los métodos requeridos por el trait. El trait `Deref`,
proporcionado por la biblioteca estándar, requiere que implementemos un método
llamado `deref` que toma prestado `self` y devuelve una referencia a los datos
internos. El listado 15-10 contiene una implementación de `Deref` que podemos
añadir a la definición de `MyBox<T>`.

<Listing number="15-10" file-name="src/main.rs" caption="Implementar `Deref` en `MyBox<T>`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-10/src/main.rs:here}}
```

</Listing>

La sintaxis `type Target = T;` define un tipo asociado que el trait `Deref`
utilizará. Los tipos asociados son una forma ligeramente distinta de declarar un
parámetro genérico, pero no tienes que preocuparte por ellos por ahora; los
veremos con más detalle en el capítulo 20.

Rellenamos el cuerpo del método `deref` con `&self.0` para que `deref` devuelva
una referencia al valor al que queremos acceder con el operador `*`; recuerda
que, en [«Crear tipos diferentes con estructuras de tupla»][tuple-structs]<!--
ignore --> del capítulo 5, `.0` accede al primer valor de una estructura de
tupla. La función `main` del listado 15-9, que aplica `*` al valor `MyBox<T>`,
ahora compila, ¡y las aserciones se cumplen!

Sin el trait `Deref`, el compilador solo puede desreferenciar referencias `&`. El
método `deref` le da al compilador la capacidad de tomar un valor de cualquier
tipo que implemente `Deref` y llamar al método `deref` para obtener una
referencia que sabe cómo desreferenciar.

Cuando escribimos `*y` en el listado 15-9, en realidad Rust ejecutó internamente
este código:

```rust,ignore
*(y.deref())
```

Rust sustituye el operador `*` por una llamada al método `deref` y después por
una desreferenciación simple, para que no tengamos que pensar si necesitamos
llamar al método `deref`. Esta característica de Rust nos permite escribir
código que funciona de forma idéntica tanto si tenemos una referencia normal
como si tenemos un tipo que implementa `Deref`.

La razón por la que el método `deref` devuelve una referencia a un valor, y por
la que la desreferenciación simple fuera de los paréntesis en `*(y.deref())`
sigue siendo necesaria, tiene que ver con el sistema de propiedad. Si el método
`deref` devolviera el valor directamente en lugar de una referencia al valor, el
valor se movería fuera de `self`. No queremos tomar la propiedad del valor
interno de `MyBox<T>` en este caso ni en la mayoría de los casos en los que
usamos el operador de desreferenciación.

Ten en cuenta que, cada vez que usamos un `*` en nuestro código, el operador `*`
se sustituye una sola vez por una llamada al método `deref` seguida de una
llamada al operador `*`. Como la sustitución del operador `*` no se repite
infinitamente, terminamos con datos de tipo `i32`, que coincide con el `5` de
`assert_eq!` en el listado 15-9.

<!-- Old headings. Do not remove or links may break. -->

<a id="implicit-deref-coercions-with-functions-and-methods"></a>
<a id="using-deref-coercions-in-functions-and-methods"></a>

### Usar la coerción de desreferencia en funciones y métodos {#using-deref-coercion-in-functions-and-methods}

La _coerción de desreferencia_ (*deref coercion*) convierte una referencia a un
tipo que implementa el trait `Deref` en una referencia a otro tipo. Por ejemplo,
la coerción de desreferencia puede convertir `&String` en `&str` porque `String`
implementa el trait `Deref` de forma que devuelve `&str`. La coerción de
desreferencia es una comodidad que Rust ofrece para los argumentos de funciones y
métodos, y solo funciona con tipos que implementan el trait `Deref`. Ocurre
automáticamente cuando pasamos como argumento una referencia al valor de un tipo
concreto a una función o método cuya definición no espera ese tipo. Una
secuencia de llamadas al método `deref` convierte el tipo que proporcionamos en
el tipo que necesita el parámetro.

La coerción de desreferencia se añadió a Rust para que quienes escriben
programas no necesiten añadir tantas referencias y desreferencias explícitas con
`&` y `*` al llamar a funciones y métodos. La característica de coerción de
desreferencia también nos permite escribir más código que funcione tanto con
referencias como con punteros inteligentes.

Para ver la coerción de desreferencia en acción, usemos el tipo `MyBox<T>` que
definimos en el listado 15-8 y la implementación de `Deref` que añadimos en el
listado 15-10. El listado 15-11 muestra la definición de una función que tiene
un parámetro de slice de cadena.

<Listing number="15-11" file-name="src/main.rs" caption="Una función `hello` que tiene el parámetro `name` de tipo `&str`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-11/src/main.rs:here}}
```

</Listing>

Podemos llamar a la función `hello` con un slice de cadena como argumento, por
ejemplo `hello("Rust");`. La coerción de desreferencia hace posible llamar a
`hello` con una referencia a un valor de tipo `MyBox<String>`, como se muestra en
el listado 15-12.

<Listing number="15-12" file-name="src/main.rs" caption="Llamar a `hello` con una referencia a un valor `MyBox<String>`, lo que funciona gracias a la coerción de desreferencia">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-12/src/main.rs:here}}
```

</Listing>

Aquí llamamos a la función `hello` con el argumento `&m`, que es una referencia
a un valor `MyBox<String>`. Como implementamos el trait `Deref` en `MyBox<T>` en
el listado 15-10, Rust puede convertir `&MyBox<String>` en `&String` llamando a
`deref`. La biblioteca estándar proporciona una implementación de `Deref` en
`String` que devuelve un slice de cadena, y así consta en la documentación de la
API de `Deref`. Rust llama a `deref` de nuevo para convertir `&String` en
`&str`, que coincide con la definición de la función `hello`.

Si Rust no implementara la coerción de desreferencia, tendríamos que escribir el
código del listado 15-13 en lugar del código del listado 15-12 para llamar a
`hello` con un valor de tipo `&MyBox<String>`.

<Listing number="15-13" file-name="src/main.rs" caption="El código que tendríamos que escribir si Rust no tuviera coerción de desreferencia">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-13/src/main.rs:here}}
```

</Listing>

`(*m)` desreferencia el `MyBox<String>` y lo convierte en un `String`. Después,
`&` y `[..]` toman un slice de cadena del `String` igual a la cadena completa
para coincidir con la firma de `hello`. Este código sin coerción de
desreferencia es más difícil de leer, escribir y entender con todos estos
símbolos involucrados. La coerción de desreferencia permite que Rust gestione
estas conversiones por nosotros automáticamente.

Cuando el trait `Deref` está definido para los tipos involucrados, Rust analizará
los tipos y usará `Deref::deref` tantas veces como sea necesario para obtener una
referencia que coincida con el tipo del parámetro. El número de veces que hay
que insertar `Deref::deref` se resuelve en tiempo de compilación, ¡así que no hay
coste en tiempo de ejecución por aprovechar la coerción de desreferencia!

<!-- Old headings. Do not remove or links may break. -->

<a id="how-deref-coercion-interacts-with-mutability"></a>

### Manejar la coerción de desreferencia con referencias mutables {#handling-deref-coercion-with-mutable-references}

De forma similar a como usas el trait `Deref` para redefinir el operador `*` en
referencias inmutables, puedes usar el trait `DerefMut` para redefinir el
operador `*` en referencias mutables.

Rust aplica la coerción de desreferencia cuando encuentra tipos e
implementaciones de traits en tres casos:

1. De `&T` a `&U` cuando `T: Deref<Target=U>`
2. De `&mut T` a `&mut U` cuando `T: DerefMut<Target=U>`
3. De `&mut T` a `&U` cuando `T: Deref<Target=U>`

Los dos primeros casos son iguales, salvo que el segundo mantiene la mutabilidad.
El primer caso establece que, si tienes un `&T` y `T` implementa `Deref` hacia
algún tipo `U`, puedes obtener un `&U` de forma transparente. El segundo caso
establece que la misma coerción de desreferencia ocurre con referencias
mutables.

El tercer caso es más complicado: Rust también aplicará coerción para convertir
una referencia mutable en una inmutable. Pero lo contrario _no_ es posible: las
referencias inmutables nunca se convertirán en referencias mutables mediante
coerción. Debido a las reglas de préstamo, si tienes una referencia mutable, esa
referencia mutable debe ser la única referencia a esos datos (de lo contrario,
el programa no compilaría). Convertir una referencia mutable en una referencia
inmutable nunca infringirá las reglas de préstamo. Convertir una referencia
inmutable en una referencia mutable requeriría que la referencia inmutable
inicial fuera la única referencia inmutable a esos datos, pero las reglas de
préstamo no lo garantizan. Por lo tanto, Rust no puede asumir que sea posible
convertir una referencia inmutable en una referencia mutable.

[impl-trait]: ch10-02-traits.html#implementing-a-trait-on-a-type
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
