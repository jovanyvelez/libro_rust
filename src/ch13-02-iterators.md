## Procesar una serie de elementos con iteradores {#processing-a-series-of-items-with-iterators}

El patrón iterador te permite realizar una tarea sobre una secuencia de
elementos, uno tras otro. Un iterador se encarga de la lógica de recorrer cada
elemento y de determinar cuándo ha terminado la secuencia. Cuando usas
iteradores, no tienes que volver a implementar esa lógica.

En Rust, los iteradores son _perezosos_, lo que significa que no tienen ningún
efecto hasta que llamas a métodos que consumen el iterador para agotarlo. Por
ejemplo, el código del listado 13-10 crea un iterador sobre los elementos del
vector `v1` llamando al método `iter` definido en `Vec<T>`. Por sí solo, este
código no hace nada útil.

<Listing number="13-10" file-name="src/main.rs" caption="Crear un iterador">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-10/src/main.rs:here}}
```

</Listing>

El iterador se almacena en la variable `v1_iter`. Una vez creado un iterador,
podemos usarlo de varias formas. En el listado 3-5, iteramos sobre un array con
un bucle `for` para ejecutar código en cada uno de sus elementos. Internamente,
esto creaba implícitamente un iterador y luego lo consumía, pero hasta ahora
habíamos pasado por alto cómo funciona exactamente.

En el ejemplo del listado 13-11, separamos la creación del iterador de su uso en
el bucle `for`. Cuando el bucle `for` usa el iterador de `v1_iter`, cada elemento
del iterador se usa en una iteración del bucle, que imprime cada valor.

<Listing number="13-11" file-name="src/main.rs" caption="Usar un iterador en un bucle `for`">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-11/src/main.rs:here}}
```

</Listing>

En los lenguajes que no ofrecen iteradores en sus bibliotecas estándar,
probablemente escribirías esta misma funcionalidad inicializando una variable
en el índice 0, usando esa variable para indexar el vector y obtener un valor, e
incrementando el valor de la variable en un bucle hasta que alcanzara el número
total de elementos del vector.

Los iteradores se encargan de toda esa lógica, lo que reduce el código
repetitivo que podrías llegar a estropear. Los iteradores te dan más
flexibilidad para usar la misma lógica con muchos tipos distintos de secuencias,
no solo con estructuras de datos que puedes indexar, como los vectores. Veamos
cómo lo hacen.

### El trait `Iterator` y el método `next` {#the-iterator-trait-and-the-next-method}

Todos los iteradores implementan un trait llamado `Iterator` que está definido
en la biblioteca estándar. La definición del trait es la siguiente:

```rust
pub trait Iterator {
    type Item;

    fn next(&mut self) -> Option<Self::Item>;

    // methods with default implementations elided
}
```

Observa que esta definición usa una sintaxis nueva: `type Item` y `Self::Item`,
que definen un tipo asociado a este trait. Hablaremos de los tipos asociados
en profundidad en el capítulo 20. Por ahora, lo único que necesitas saber es que
este código indica que implementar el trait `Iterator` requiere que también
definas un tipo `Item`, y que este tipo `Item` se usa en el tipo de retorno del
método `next`. En otras palabras, el tipo `Item` será el tipo que devuelve el
iterador.

El trait `Iterator` solo requiere que quienes lo implementan definan un método:
`next`, que devuelve un elemento del iterador a la vez, envuelto en `Some`, y,
cuando la iteración termina, devuelve `None`.

Podemos llamar directamente al método `next` sobre los iteradores; el listado
13-12 muestra qué valores se devuelven al llamar repetidamente a `next` sobre el
iterador creado a partir del vector.

<Listing number="13-12" file-name="src/lib.rs" caption="Llamar al método `next` sobre un iterador">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-12/src/lib.rs:here}}
```

</Listing>

Ten en cuenta que tuvimos que hacer mutable `v1_iter`: llamar al método `next`
sobre un iterador cambia el estado interno que el iterador usa para llevar la
cuenta de dónde está en la secuencia. En otras palabras, este código _consume_,
o agota, el iterador. Cada llamada a `next` consume un elemento del iterador. No
necesitábamos hacer mutable `v1_iter` cuando usábamos un bucle `for`, porque el
bucle tomaba la propiedad de `v1_iter` y lo hacía mutable entre bastidores.

Ten en cuenta también que los valores que obtenemos de las llamadas a `next` son
referencias inmutables a los valores del vector. El método `iter` produce un
iterador sobre referencias inmutables. Si queremos crear un iterador que tome
la propiedad de `v1` y devuelva valores con propiedad, podemos llamar a `into_iter` en
lugar de `iter`. Del mismo modo, si queremos iterar sobre referencias mutables,
podemos llamar a `iter_mut` en lugar de `iter`.

### Métodos que consumen el iterador {#methods-that-consume-the-iterator}

El trait `Iterator` tiene varios métodos distintos con implementaciones
predeterminadas que proporciona la biblioteca estándar; puedes informarte sobre
estos métodos consultando la documentación de la API del trait `Iterator` en la
biblioteca estándar. Algunos de estos métodos llaman al método `next` en su
definición, y por eso se te exige implementar el método `next` cuando
implementas el trait `Iterator`.

Los métodos que llaman a `next` se denominan _adaptadores consumidores_ porque
llamarlos agota el iterador. Un ejemplo es el método `sum`, que toma la
propiedad del iterador y recorre los elementos llamando repetidamente a `next`,
consumiendo así el iterador. A medida que itera, suma cada elemento a un
total acumulado y devuelve el total cuando la iteración termina. El listado
13-13 contiene una prueba que ilustra un uso del método `sum`.

<Listing number="13-13" file-name="src/lib.rs" caption="Llamar al método `sum` para obtener el total de todos los elementos del iterador">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-13/src/lib.rs:here}}
```

</Listing>

No se nos permite usar `v1_iter` después de la llamada a `sum`, porque `sum`
toma la propiedad del iterador sobre el que lo llamamos.

### Métodos que producen otros iteradores {#methods-that-produce-other-iterators}

Los _adaptadores de iterador_ son métodos definidos en el trait `Iterator` que
no consumen el iterador. En su lugar, producen iteradores distintos cambiando
algún aspecto del iterador original.

El listado 13-14 muestra un ejemplo de llamada al método `map`, un adaptador de
iterador que toma una clausura para llamarla sobre cada elemento a medida que se
itera. El método `map` devuelve un nuevo iterador que produce los elementos
modificados. La clausura de este ejemplo crea un nuevo iterador en el que cada
elemento del vector se incrementará en 1.

<Listing number="13-14" file-name="src/main.rs" caption="Llamar al adaptador de iterador `map` para crear un nuevo iterador">

```rust,not_desired_behavior
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-14/src/main.rs:here}}
```

</Listing>

Sin embargo, este código produce una advertencia:

```console
{{#include ../listings/ch13-functional-features/listing-13-14/output.txt}}
```

El código del listado 13-14 no hace nada; la clausura que hemos especificado
nunca se llama. La advertencia nos recuerda por qué: los adaptadores de iterador
son perezosos y aquí tenemos que consumir el iterador.

Para corregir esta advertencia y consumir el iterador, usaremos el método
`collect`, que utilizamos con `env::args` en el listado 12-1. Este método consume
el iterador y recoge los valores resultantes en un tipo de colección.

En el listado 13-15, recogemos en un vector los resultados de iterar sobre el
iterador que devuelve la llamada a `map`. Este vector acabará conteniendo cada
elemento del vector original, incrementado en 1.

<Listing number="13-15" file-name="src/main.rs" caption="Llamar al método `map` para crear un nuevo iterador y después llamar al método `collect` para consumir el nuevo iterador y crear un vector">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-15/src/main.rs:here}}
```

</Listing>

Como `map` toma una clausura, podemos especificar cualquier operación que
queramos realizar sobre cada elemento. Este es un gran ejemplo de cómo las
clausuras te permiten personalizar cierto comportamiento mientras reutilizas el
comportamiento de iteración que proporciona el trait `Iterator`.

Puedes encadenar varias llamadas a adaptadores de iterador para realizar
acciones complejas de forma legible. Pero, como todos los iteradores son
perezosos, tienes que llamar a uno de los métodos adaptadores consumidores para
obtener resultados de las llamadas a los adaptadores de iterador.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-closures-that-capture-their-environment"></a>

### Clausuras que capturan su entorno {#closures-that-capture-their-environment}

Muchos adaptadores de iterador toman clausuras como argumentos, y normalmente
las clausuras que especificaremos como argumentos de los adaptadores de iterador
serán clausuras que capturan su entorno.

Para este ejemplo, usaremos el método `filter`, que toma una clausura. La
clausura recibe un elemento del iterador y devuelve un `bool`. Si la clausura
devuelve `true`, el valor se incluirá en el iterador producido por `filter`. Si
la clausura devuelve `false`, el valor no se incluirá.

En el listado 13-16, usamos `filter` con una clausura que captura la variable
`shoe_size` de su entorno para iterar sobre una colección de instancias de la
estructura `Shoe`. Solo devolverá los zapatos que sean de la talla especificada.

<Listing number="13-16" file-name="src/lib.rs" caption="Usar el método `filter` con una clausura que captura `shoe_size`">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-16/src/lib.rs}}
```

</Listing>

La función `shoes_in_size` recibe como parámetros un vector de zapatos, del que
toma la propiedad, y un talla de zapato. Devuelve un vector que contiene solo
los zapatos de la talla especificada.

En el cuerpo de `shoes_in_size`, llamamos a `into_iter` para crear un iterador
que toma la propiedad del vector. Después, llamamos a `filter` para adaptar ese
iterador a un nuevo iterador que solo contiene los elementos para los que la
clausura devuelve `true`.

La clausura captura el parámetro `shoe_size` del entorno y compara el valor con
la talla de cada zapato, conservando solo los zapatos de la talla especificada.
Por último, la llamada a `collect` reúne los valores devueltos por el iterador
adaptado en un vector que la función devuelve.

La prueba muestra que, cuando llamamos a `shoes_in_size`, solo recuperamos los
zapatos que tienen la misma talla que el valor que especificamos.
