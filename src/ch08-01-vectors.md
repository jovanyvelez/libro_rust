## Almacenar listas de valores con vectores {#storing-lists-of-values-with-vectors}

El primer tipo de colección que veremos es `Vec<T>`, también conocido como
vector. Los vectores permiten almacenar más de un valor en una sola estructura
de datos que coloca todos los valores uno junto a otro en memoria. Los vectores
solo pueden almacenar valores del mismo tipo. Son útiles cuando tienes una lista
de elementos, como las líneas de texto de un archivo o los precios de los
artículos de un carrito de compras.

### Crear un nuevo vector {#creating-a-new-vector}

Para crear un nuevo vector vacío, llamamos a la función `Vec::new`, como se
muestra en el listado 8-1.

<Listing number="8-1" caption="Crear un nuevo vector vacío para almacenar valores de tipo `i32`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-01/src/main.rs:here}}
```

</Listing>

Ten en cuenta que aquí hemos añadido una anotación de tipo. Como no insertamos
ningún valor en este vector, Rust no sabe qué clase de elementos pretendemos
almacenar. Este es un punto importante. Los vectores se implementan usando
genéricos; en el capítulo 10 veremos cómo usar genéricos con tus propios tipos.
Por ahora, basta con saber que el tipo `Vec<T>` que proporciona la biblioteca
estándar puede contener cualquier tipo. Cuando creamos un vector para contener
un tipo concreto, podemos especificar el tipo entre paréntesis angulares. En el
listado 8-1, le hemos dicho a Rust que el `Vec<T>` de `v` contendrá elementos
del tipo `i32`.

Con más frecuencia, crearás un `Vec<T>` con valores iniciales, y Rust inferirá
el tipo de valor que quieres almacenar, así que rara vez necesitarás esta
anotación de tipo. Rust ofrece la práctica macro `vec!`, que crea un nuevo
vector con los valores que le das. El listado 8-2 crea un nuevo
`Vec<i32>` que contiene los valores `1`, `2` y `3`. El tipo entero es `i32`
porque es el tipo entero predeterminado, como vimos en la sección [«Tipos de
datos»][data-types]<!-- ignore --> del capítulo 3.

<Listing number="8-2" caption="Crear un nuevo vector que contiene valores">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-02/src/main.rs:here}}
```

</Listing>

Como hemos dado valores iniciales de tipo `i32`, Rust puede inferir que el tipo
de `v` es `Vec<i32>`, y la anotación de tipo no es necesaria. A continuación,
veremos cómo modificar un vector.

### Actualizar un vector {#updating-a-vector}

Para crear un vector y luego añadirle elementos, podemos usar el método `push`,
como se muestra en el listado 8-3.

<Listing number="8-3" caption="Usar el método `push` para añadir valores a un vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-03/src/main.rs:here}}
```

</Listing>

Como con cualquier variable, si queremos poder cambiar su valor, tenemos que
hacerla mutable con la palabra clave `mut`, como vimos en el capítulo 3. Los
números que colocamos dentro son todos de tipo `i32`, y Rust lo infiere a partir
de los datos, así que no necesitamos la anotación `Vec<i32>`.

### Leer los elementos de un vector {#reading-elements-of-vectors}

Hay dos formas de referenciar un valor almacenado en un vector: mediante
indexación o usando el método `get`. En los siguientes ejemplos, hemos anotado
los tipos de los valores que devuelven estas funciones para mayor claridad.

El listado 8-4 muestra ambas formas de acceder a un valor de un vector, con la
sintaxis de indexación y el método `get`.

<Listing number="8-4" caption="Usar la sintaxis de indexación y el método `get` para acceder a un elemento de un vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-04/src/main.rs:here}}
```

</Listing>

Ten en cuenta algunos detalles. Usamos el valor de índice `2` para obtener el
tercer elemento porque los vectores se indexan por número, empezando por cero.
Usar `&` y `[]` nos da una referencia al elemento situado en el valor de índice.
Cuando usamos el método `get` con el índice pasado como argumento, obtenemos un
`Option<&T>` que podemos usar con `match`.

Rust proporciona estas dos formas de referenciar un elemento para que puedas
elegir cómo se comporta el programa cuando intentas usar un valor de índice
fuera del rango de los elementos existentes. Como ejemplo, veamos qué ocurre
cuando tenemos un vector de cinco elementos y luego intentamos acceder a un
elemento en el índice 100 con cada técnica, como se muestra en el listado 8-5.

<Listing number="8-5" caption="Intentar acceder al elemento del índice 100 en un vector que contiene cinco elementos">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-05/src/main.rs:here}}
```

</Listing>

Cuando ejecutamos este código, el primer método `[]` hará que el programa entre
en panic porque hace referencia a un elemento que no existe. Conviene usar este
método cuando quieres que tu programa falle si se intenta acceder a un elemento
más allá del final del vector.

Cuando se pasa al método `get` un índice que está fuera del vector, devuelve
`None` sin entrar en panic. Usarías este método si acceder a un elemento más
allá del rango del vector puede ocurrir ocasionalmente en circunstancias
normales. Entonces tu código tendrá lógica para manejar tanto `Some(&element)`
como `None`, como vimos en el capítulo 6. Por ejemplo, el índice podría provenir
de una persona que introduce un número. Si por accidente introduce un número
demasiado grande y el programa obtiene un valor `None`, podrías indicar a la
persona cuántos elementos hay en el vector actual y darle otra oportunidad de
introducir un valor válido. ¡Eso sería más fácil de usar que hacer que el
programa falle por un error tipográfico!

Cuando el programa tiene una referencia válida, el *borrow checker* aplica las
reglas de propiedad y préstamo (tratadas en el capítulo 4) para garantizar que
esta referencia y cualquier otra referencia al contenido del vector sigan siendo
válidas. Recuerda la regla que dice que no puedes tener referencias mutables e
inmutables en el mismo ámbito. Esa regla se aplica en el listado 8-6, donde
mantenemos una referencia inmutable al primer elemento de un vector e intentamos
añadir un elemento al final. Este programa no funcionará si además intentamos
hacer referencia a ese elemento más adelante en la función.

<Listing number="8-6" caption="Intentar añadir un elemento a un vector mientras se mantiene una referencia a un elemento">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-06/src/main.rs:here}}
```

</Listing>

Compilar este código dará como resultado este error:

```console
{{#include ../listings/ch08-common-collections/listing-08-06/output.txt}}
```

El código del listado 8-6 podría parecer que debería funcionar: ¿por qué debería
importarle a una referencia al primer elemento que se produzcan cambios al final
del vector? Este error se debe a la forma en que funcionan los vectores: como
los vectores colocan los valores uno junto a otro en memoria, añadir un nuevo
elemento al final del vector puede requerir asignar nueva memoria y copiar los
elementos antiguos al nuevo espacio si no hay suficiente sitio para colocar
todos los elementos uno junto a otro donde se almacena actualmente el vector. En
ese caso, la referencia al primer elemento estaría apuntando a memoria ya
liberada. Las reglas de préstamo impiden que los programas acaben en esa
situación.

> Nota: Para obtener más detalles sobre la implementación del tipo `Vec<T>`,
> consulta [«The Rustonomicon»][nomicon].

### Iterar sobre los valores de un vector {#iterating-over-the-values-in-a-vector}

Para acceder a cada elemento de un vector por turnos, iteraríamos sobre todos
los elementos en lugar de usar índices para acceder a uno cada vez. El listado 8-7
muestra cómo usar un bucle `for` para obtener referencias inmutables a cada
elemento de un vector de valores `i32` e imprimirlos.

<Listing number="8-7" caption="Imprimir cada elemento de un vector iterando sobre los elementos con un bucle `for`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-07/src/main.rs:here}}
```

</Listing>

También podemos iterar sobre referencias mutables a cada elemento de un vector
mutable para modificar todos los elementos. El bucle `for` del listado 8-8
sumará `50` a cada elemento.

<Listing number="8-8" caption="Iterar sobre referencias mutables a los elementos de un vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-08/src/main.rs:here}}
```

</Listing>

Para cambiar el valor al que se refiere la referencia mutable, tenemos que usar
el operador de desreferenciación `*` para llegar al valor de `i` antes de poder
usar el operador `+=`. Hablaremos más del operador de desreferenciación en la
sección [«Seguir la referencia hasta el valor»][deref]<!-- ignore --> del
capítulo 15.

Iterar sobre un vector, ya sea de forma inmutable o mutable, es seguro gracias a
las reglas del *borrow checker*. Si intentáramos insertar o eliminar elementos
en los cuerpos de los bucles `for` de los listados 8-7 y 8-8, obtendríamos un
error del compilador similar al que obtuvimos con el código del listado 8-6. La
referencia al vector que mantiene el bucle `for` impide modificar todo el
vector al mismo tiempo.

### Usar una enumeración para almacenar varios tipos {#using-an-enum-to-store-multiple-types}

Los vectores solo pueden almacenar valores del mismo tipo. Esto puede resultar
incómodo; sin duda hay casos de uso en los que necesitas almacenar una lista de
elementos de distintos tipos. Por suerte, las variantes de una enumeración se
definen bajo el mismo tipo de enumeración, así que cuando necesitamos un tipo
que represente elementos de distintos tipos, ¡podemos definir y usar una
enumeración!

Por ejemplo, supongamos que queremos obtener valores de una fila de una hoja de
cálculo en la que algunas columnas contienen enteros, otras números de coma
flotante y otras cadenas de texto. Podemos definir una enumeración cuyas
variantes contengan los distintos tipos de valores, y todas las variantes de la
enumeración se considerarán del mismo tipo: el de la enumeración. Después,
podemos crear un vector que contenga esa enumeración y, por tanto, que en última
instancia contenga distintos tipos. Lo hemos demostrado en el listado 8-9.

<Listing number="8-9" caption="Definir una enumeración para almacenar valores de distintos tipos en un solo vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-09/src/main.rs:here}}
```

</Listing>

Rust necesita saber qué tipos habrá en el vector en tiempo de compilación para
saber exactamente cuánta memoria del montículo se necesitará para almacenar cada
elemento. También debemos ser explícitos sobre qué tipos se permiten en este
vector. Si Rust permitiera que un vector contuviera cualquier tipo, habría la
posibilidad de que uno o más de los tipos causaran errores con las operaciones
realizadas sobre los elementos del vector. Usar una enumeración junto con una
expresión `match` significa que Rust garantizará en tiempo de compilación que se
manejen todos los casos posibles, como vimos en el capítulo 6.

Si no conoces el conjunto exhaustivo de tipos que un programa obtendrá en
tiempo de ejecución para almacenar en un vector, la técnica de la enumeración no
funcionará. En su lugar, puedes usar un objeto trait, que veremos en el
capítulo 18.

Ahora que hemos analizado algunas de las formas más comunes de usar vectores,
asegúrate de revisar [la documentación de la API][vec-api]<!-- ignore --> para
conocer los numerosos métodos útiles que la biblioteca estándar define en
`Vec<T>`. Por ejemplo, además de `push`, el método `pop` elimina y devuelve el
último elemento.

### Liberar un vector libera sus elementos {#dropping-a-vector-drops-its-elements}

Como cualquier otra `struct`, un vector se libera cuando sale del ámbito, como
se anota en el listado 8-10.

<Listing number="8-10" caption="Mostrar dónde se liberan el vector y sus elementos">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-10/src/main.rs:here}}
```

</Listing>

Cuando se libera el vector, también se libera todo su contenido, lo que
significa que los enteros que contiene se limpiarán. El *borrow checker*
garantiza que cualquier referencia al contenido de un vector solo se use
mientras el propio vector sea válido.

Pasemos al siguiente tipo de colección: ¡`String`!

[data-types]: ch03-02-data-types.html#data-types
[nomicon]: ../nomicon/vec/vec.html
[vec-api]: ../std/vec/struct.Vec.html
[deref]: ch15-02-deref.html#following-the-pointer-to-the-value-with-the-dereference-operator
