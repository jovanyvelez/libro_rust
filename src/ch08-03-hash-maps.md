## Almacenar claves con valores asociados en mapas hash {#storing-keys-with-associated-values-in-hash-maps}

La última de nuestras colecciones comunes es el mapa hash. El tipo
`HashMap<K, V>` almacena una asignación de claves de tipo `K` a valores de tipo
`V` usando una _función de hash_, que determina cómo coloca estas claves y
valores en memoria. Muchos lenguajes de programación admiten este tipo de
estructura de datos, pero a menudo usan un nombre diferente, como _hash_,
_mapa_, _objeto_, _tabla hash_, _diccionario_ o _array asociativo_, por nombrar
solo algunos.

Los mapas hash son útiles cuando quieres buscar datos no mediante un índice,
como puedes hacer con los vectores, sino mediante una clave que puede ser de
cualquier tipo. Por ejemplo, en un juego podrías llevar la puntuación de cada
equipo en un mapa hash en el que cada clave sea el nombre de un equipo y los
valores sean las puntuaciones de cada equipo. Dado un nombre de equipo, puedes
recuperar su puntuación.

Analizaremos la API básica de los mapas hash en esta sección, pero muchas más
sorpresas se esconden en las funciones que la biblioteca estándar define en
`HashMap<K, V>`. Como siempre, consulta la documentación de la biblioteca
estándar para obtener más información.

### Crear un nuevo mapa hash {#creating-a-new-hash-map}

Una forma de crear un mapa hash vacío es usar `new` y añadir elementos con
`insert`. En el listado 8-20, llevamos la cuenta de las puntuaciones de dos
equipos cuyos nombres son _Blue_ y _Yellow_. El equipo Blue empieza con 10
puntos y el equipo Yellow empieza con 50.

<Listing number="8-20" caption="Crear un nuevo mapa hash e insertar algunas claves y valores">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-20/src/main.rs:here}}
```

</Listing>

Ten en cuenta que primero debemos usar `use` para importar `HashMap` de la
sección de colecciones de la biblioteca estándar. De nuestras tres colecciones
comunes, esta es la que menos se usa, así que no está incluida en los elementos
que se traen al ámbito automáticamente en el *prelude*. Los mapas hash también
tienen menos soporte de la biblioteca estándar; por ejemplo, no hay una macro
integrada para construirlos.

Igual que los vectores, los mapas hash almacenan sus datos en el montículo. Este
`HashMap` tiene claves de tipo `String` y valores de tipo `i32`. Al igual que
los vectores, los mapas hash son homogéneos: todas las claves deben tener el
mismo tipo y todos los valores deben tener el mismo tipo.

### Acceder a los valores de un mapa hash {#accessing-values-in-a-hash-map}

Podemos obtener un valor del mapa hash proporcionando su clave al método `get`,
como se muestra en el listado 8-21.

<Listing number="8-21" caption="Acceder a la puntuación del equipo Blue almacenada en el mapa hash">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-21/src/main.rs:here}}
```

</Listing>

Aquí, `score` tendrá el valor asociado al equipo Blue, y el resultado será `10`.
El método `get` devuelve un `Option<&V>`; si no hay ningún valor para esa clave
en el mapa hash, `get` devolverá `None`. Este programa maneja el `Option`
llamando a `copied` para obtener un `Option<i32>` en lugar de un `Option<&i32>`,
y luego llamando a `unwrap_or` para establecer `score` en cero si `scores` no
tiene una entrada para la clave.

Podemos iterar sobre cada par clave-valor de un mapa hash de forma similar a
como lo hacemos con los vectores, usando un bucle `for`:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-03-iterate-over-hashmap/src/main.rs:here}}
```

Este código imprimirá cada par en un orden arbitrario:

```text
Yellow: 50
Blue: 10
```

<!-- Old headings. Do not remove or links may break. -->

<a id="hash-maps-and-ownership"></a>

### Gestionar la propiedad en los mapas hash {#managing-ownership-in-hash-maps}

Para los tipos que implementan el trait `Copy`, como `i32`, los valores se
copian en el mapa hash. Para los valores con propiedad, como `String`, los
valores se moverán y el mapa hash será el propietario de esos valores, como se
demuestra en el listado 8-22.

<Listing number="8-22" caption="Mostrar que el mapa hash es propietario de las claves y los valores una vez insertados">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-22/src/main.rs:here}}
```

</Listing>

No podemos usar las variables `field_name` y `field_value` después de que se
hayan movido al mapa hash con la llamada a `insert`.

Si insertamos referencias a valores en el mapa hash, los valores no se moverán
al mapa hash. Los valores a los que apuntan las referencias deben ser válidos al
menos mientras el mapa hash sea válido. Hablaremos más de estos temas en
[«Validar referencias con tiempos de
vida»][validating-references-with-lifetimes]<!-- ignore --> del capítulo 10.

### Actualizar un mapa hash {#updating-a-hash-map}

Aunque el número de pares clave-valor puede crecer, cada clave única solo puede
tener un valor asociado a la vez (pero no al revés: por ejemplo, tanto el equipo
Blue como el equipo Yellow podrían tener el valor `10` almacenado en el mapa
hash `scores`).

Cuando quieres cambiar los datos de un mapa hash, tienes que decidir cómo
manejar el caso en que una clave ya tiene un valor asignado. Puedes reemplazar
el valor antiguo por el nuevo, ignorando por completo el valor antiguo. Puedes
conservar el valor antiguo e ignorar el nuevo, añadiendo el nuevo valor solo si
la clave _no_ tiene ya un valor. O puedes combinar el valor antiguo y el nuevo.
¡Veamos cómo hacer cada una de estas cosas!

#### Sobrescribir un valor {#overwriting-a-value}

Si insertamos una clave y un valor en un mapa hash y luego insertamos la misma
clave con un valor diferente, se reemplazará el valor asociado a esa clave.
Aunque el código del listado 8-23 llama a `insert` dos veces, el mapa hash solo
contendrá un par clave-valor porque estamos insertando el valor de la clave del
equipo Blue ambas veces.

<Listing number="8-23" caption="Reemplazar un valor almacenado con una clave determinada">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-23/src/main.rs:here}}
```

</Listing>

Este código imprimirá `{"Blue": 25}`. El valor original de `10` se ha
sobrescrito.

<!-- Old headings. Do not remove or links may break. -->

<a id="only-inserting-a-value-if-the-key-has-no-value"></a>

#### Añadir una clave y un valor solo si la clave no está presente {#adding-a-key-and-value-only-if-a-key-isnt-present}

Es común comprobar si una clave determinada ya existe en el mapa hash con un
valor y luego realizar las siguientes acciones: si la clave existe en el mapa
hash, el valor existente debe permanecer como está; si la clave no existe,
insertarla junto con un valor para ella.

Los mapas hash tienen una API especial para esto llamada `entry` que toma como
parámetro la clave que quieres comprobar. El valor de retorno del método `entry`
es una enumeración llamada `Entry` que representa un valor que puede existir o
no. Supongamos que queremos comprobar si la clave del equipo Yellow tiene un
valor asociado. Si no lo tiene, queremos insertar el valor `50`, y lo mismo para
el equipo Blue. Usando la API `entry`, el código se parece al listado 8-24.

<Listing number="8-24" caption="Usar el método `entry` para insertar solo si la clave no tiene ya un valor">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-24/src/main.rs:here}}
```

</Listing>

El método `or_insert` de `Entry` está definido para devolver una referencia
mutable al valor correspondiente a esa clave en el `Entry` si la clave existe y,
si no, inserta el parámetro como nuevo valor para esta clave y devuelve una
referencia mutable al nuevo valor. Esta técnica es mucho más limpia que escribir
la lógica nosotros mismos y, además, se lleva mejor con el *borrow checker*.

Ejecutar el código del listado 8-24 imprimirá `{"Yellow": 50, "Blue": 10}`. La
primera llamada a `entry` insertará la clave del equipo Yellow con el valor `50`
porque el equipo Yellow no tiene ya un valor. La segunda llamada a `entry` no
cambiará el mapa hash, porque el equipo Blue ya tiene el valor `10`.

#### Actualizar un valor basándose en el valor antiguo {#updating-a-value-based-on-the-old-value}

Otro caso de uso común para los mapas hash es buscar el valor de una clave y
luego actualizarlo basándose en el valor antiguo. Por ejemplo, el listado 8-25
muestra código que cuenta cuántas veces aparece cada palabra en un texto.
Usamos un mapa hash con las palabras como claves e incrementamos el valor para
llevar la cuenta de cuántas veces hemos visto esa palabra. Si es la primera vez
que vemos una palabra, primero insertamos el valor `0`.

<Listing number="8-25" caption="Contar apariciones de palabras usando un mapa hash que almacena palabras y recuentos">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-25/src/main.rs:here}}
```

</Listing>

Este código imprimirá `{"world": 2, "hello": 1, "wonderful": 1}`. Es posible que
veas los mismos pares clave-valor impresos en un orden diferente: recuerda lo
que comentamos en [«Acceder a los valores de un mapa
hash»][access]<!-- ignore --> acerca de que iterar sobre un mapa hash ocurre en
un orden arbitrario.

El método `split_whitespace` devuelve un iterador sobre los subslices del valor
de `text` separados por espacios en blanco. El método `or_insert` devuelve una
referencia mutable (`&mut V`) al valor de la clave especificada. Aquí
almacenamos esa referencia mutable en la variable `count`, así que para asignar
a ese valor, primero debemos desreferenciar `count` usando el asterisco (`*`).
La referencia mutable sale del ámbito al final del bucle `for`, así que todos
estos cambios son seguros y están permitidos por las reglas de préstamo.

### Funciones de hash {#hashing-functions}

De forma predeterminada, `HashMap` usa una función de hash llamada _SipHash_
que puede ofrecer resistencia a ataques de denegación de servicio (DoS) que
involucran tablas hash[^siphash]<!-- ignore -->. Este no es el algoritmo de hash
más rápido disponible, pero el compromiso de una mejor seguridad que conlleva
la caída del rendimiento merece la pena. Si analizas el rendimiento de tu código
y descubres que la función de hash predeterminada es demasiado lenta para tus
propósitos, puedes cambiar a otra función especificando un hasher diferente. Un
_hasher_ es un tipo que implementa el trait `BuildHasher`. Hablaremos de los
traits y de cómo implementarlos en el [capítulo 10][traits]<!-- ignore -->. No es
necesario que implementes tu propio hasher desde cero;
[crates.io](https://crates.io/)<!-- ignore --> tiene bibliotecas compartidas
por otras personas que usan Rust que proporcionan hashers que implementan
muchos algoritmos de hash comunes.

[^siphash]: [https://en.wikipedia.org/wiki/SipHash](https://en.wikipedia.org/wiki/SipHash)

## Resumen {#summary}

Los vectores, las cadenas de texto y los mapas hash proporcionarán una gran
cantidad de funcionalidad necesaria en los programas cuando necesites
almacenar, acceder y modificar datos. Aquí tienes algunos ejercicios que ahora
deberías estar en condiciones de resolver:

1. Dada una lista de enteros, usa un vector y devuelve la mediana (cuando está
   ordenada, el valor de la posición central) y la moda (el valor que aparece
   con más frecuencia; un mapa hash será útil aquí) de la lista.
1. Convierte cadenas de texto a _pig latin_. La primera consonante de cada
   palabra se mueve al final de la palabra y se añade _ay_, así que _first_ se
   convierte en _irst-fay_. A las palabras que empiezan por vocal se les añade
   _hay_ al final en su lugar (_apple_ se convierte en _apple-hay_). ¡Ten en
   cuenta los detalles sobre la codificación UTF-8!
1. Usando un mapa hash y vectores, crea una interfaz de texto que permita a un
   usuario añadir nombres de empleados a un departamento de una empresa; por
   ejemplo, «Add Sally to Engineering» o «Add Amir to Sales». Luego, permite que
   el usuario recupere una lista de todas las personas de un departamento o de
   todas las personas de la empresa agrupadas por departamento, ordenadas
   alfabéticamente.

La documentación de la API de la biblioteca estándar describe los métodos de
vectores, cadenas de texto y mapas hash que te resultarán útiles para estos
ejercicios.

Nos estamos adentrando en programas más complejos en los que las operaciones
pueden fallar, así que es un momento perfecto para hablar del manejo de errores.
¡Lo haremos a continuación!

[validating-references-with-lifetimes]: ch10-03-lifetime-syntax.html#validating-references-with-lifetimes
[access]: #accessing-values-in-a-hash-map
[traits]: ch10-02-traits.html
