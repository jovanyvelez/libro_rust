## Usar `Box<T>` para apuntar a datos en el montículo {#using-boxt-to-point-to-data-on-the-heap}

El puntero inteligente más sencillo es una _caja_ (*box*), cuyo tipo se escribe
`Box<T>`. Las _cajas_ te permiten almacenar datos en el montículo en lugar de en
la pila. Lo que queda en la pila es el puntero a los datos del montículo.
Consulta el capítulo 4 para repasar la diferencia entre la pila y el montículo.

Las cajas no tienen sobrecoste de rendimiento, aparte de almacenar sus datos en
el montículo en lugar de en la pila. Pero tampoco tienen muchas capacidades
adicionales. Las usarás con más frecuencia en estas situaciones:

- Cuando tienes un tipo cuyo tamaño no puede conocerse en tiempo de compilación
  y quieres usar un valor de ese tipo en un contexto que requiere un tamaño
  exacto
- Cuando tienes muchos datos y quieres transferir la propiedad, pero quieres
  asegurarte de que los datos no se copien al hacerlo
- Cuando quieres poseer un valor y solo te importa que su tipo implemente un
  trait concreto, no que sea un tipo específico

Mostraremos la primera situación en [«Habilitar tipos recursivos con
cajas»](#enabling-recursive-types-with-boxes)<!-- ignore -->. En el segundo
caso, transferir la propiedad de muchos datos puede llevar mucho tiempo porque
los datos se copian de un lado a otro en la pila. Para mejorar el rendimiento en
esta situación, podemos almacenar esos datos en el montículo dentro de una caja.
Entonces, solo la pequeña cantidad de datos del puntero se copia de un lado a
otro en la pila, mientras que los datos a los que hace referencia permanecen en
un solo lugar del montículo. El tercer caso se
conoce como _objeto trait_ (*trait object*), un valor que representa un tipo que
implementa un trait; el capítulo 18 le dedica a ese tema la sección [«Usar
objetos trait para abstraer el comportamiento compartido»][trait-objects]<!--
ignore -->. Así que lo que aprendas aquí lo volverás a aplicar en esa sección.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-boxt-to-store-data-on-the-heap"></a>

### Almacenar datos en el montículo {#storing-data-on-the-heap}

Antes de analizar el caso de uso del almacenamiento en el montículo para
`Box<T>`, veremos la sintaxis y cómo interactuar con los valores almacenados
dentro de un `Box<T>`.

El listado 15-1 muestra cómo usar una caja para almacenar un valor `i32` en el
montículo.

<Listing number="15-1" file-name="src/main.rs" caption="Almacenar un valor `i32` en el montículo usando una caja">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-01/src/main.rs}}
```

</Listing>

Definimos la variable `b` con un `Box` que apunta al valor `5`, que está asignado
en el montículo. Este programa imprimirá `b = 5`; en este caso, podemos acceder a
los datos de la caja de forma similar a como lo haríamos si estos datos
estuvieran en la pila. Al igual que cualquier valor con propietario, cuando una
caja sale del ámbito, como hace `b` al final de `main`, se liberará. La
liberación ocurre tanto para la caja (almacenada en la pila) como para los datos
a los que apunta (almacenados en el montículo).

Poner un solo valor en el montículo no es muy útil, así que no usarás las cajas
por sí solas de esta forma muy a menudo. Tener valores como un solo `i32` en la
pila, donde se almacenan de forma predeterminada, es más apropiado en la mayoría
de las situaciones. Veamos un caso en el que las cajas nos permiten definir
tipos que no podríamos definir si no las tuviéramos.

### Habilitar tipos recursivos con cajas {#enabling-recursive-types-with-boxes}

Un valor de un _tipo recursivo_ (*recursive type*) puede tener otro valor del
mismo tipo como parte de sí mismo. Los tipos recursivos plantean un problema
porque Rust necesita saber en tiempo de compilación cuánto espacio ocupa un
tipo. Sin embargo, el anidamiento de valores de tipos recursivos podría
continuar teóricamente de forma infinita, así que Rust no puede saber cuánto
espacio necesita el valor. Como las cajas tienen un tamaño conocido, podemos
habilitar los tipos recursivos insertando una caja en la definición del tipo
recursivo.

Como ejemplo de un tipo recursivo, exploremos la lista cons. Este es un tipo de
datos que se encuentra comúnmente en lenguajes de programación funcional. El
tipo de lista cons que definiremos es sencillo excepto por la recursión; por lo
tanto, los conceptos del ejemplo con el que trabajaremos te resultarán útiles
siempre que te enfrentes a situaciones más complejas que involucren tipos
recursivos.

<!-- Old headings. Do not remove or links may break. -->

<a id="more-information-about-the-cons-list"></a>

#### Entender la lista cons {#understanding-the-cons-list}

Una _lista cons_ (*cons list*) es una estructura de datos que proviene del
lenguaje de programación Lisp y sus dialectos; está formada por pares anidados y
es la versión de Lisp de una lista enlazada. Su nombre proviene de la función
`cons` (abreviatura de _construct function_, «función de construcción») en Lisp,
que construye un nuevo par a partir de sus dos argumentos. Al llamar a `cons`
sobre un par formado por un valor y otro par, podemos construir listas cons
compuestas por pares recursivos.

Por ejemplo, aquí tienes una representación en pseudocódigo de una lista cons
que contiene la lista `1, 2, 3`, con cada par entre paréntesis:

```text
(1, (2, (3, Nil)))
```

Cada elemento de una lista cons contiene dos elementos: el valor del elemento
actual y el del siguiente. El último elemento de la lista contiene solo un valor
llamado `Nil`, sin un elemento siguiente. Una lista cons se produce llamando
recursivamente a la función `cons`. El nombre canónico para denotar el caso base
de la recursión es `Nil`. Ten en cuenta que esto no es lo mismo que el concepto
de «null» o «nil» analizado en el capítulo 6, que es un valor inválido o
ausente.

La lista cons no es una estructura de datos que se use comúnmente en Rust. La
mayoría de las veces que tienes una lista de elementos en Rust, `Vec<T>` es una
mejor opción. Otros tipos de datos recursivos más complejos _sí_ son útiles en
diversas situaciones, pero al comenzar con la lista cons en este capítulo
podemos explorar cómo las cajas nos permiten definir un tipo de datos recursivo
sin muchas distracciones.

El listado 15-2 contiene una definición de enumeración para una lista cons. Ten
en cuenta que este código aún no compilará, porque el tipo `List` no tiene un
tamaño conocido, como demostraremos.

<Listing number="15-2" file-name="src/main.rs" caption="El primer intento de definir una enumeración para representar una estructura de datos de lista cons de valores `i32`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-02/src/main.rs:here}}
```

</Listing>

> Nota: A los efectos de este ejemplo, implementamos una lista cons que solo
> contiene valores `i32`. Podríamos haberla implementado usando genéricos, como
> vimos en el capítulo 10, para definir un tipo de lista cons que pudiera
> almacenar valores de cualquier tipo.

Usar el tipo `List` para almacenar la lista `1, 2, 3` se vería como el código
del listado 15-3.

<Listing number="15-3" file-name="src/main.rs" caption="Usar la enumeración `List` para almacenar la lista `1, 2, 3`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-03/src/main.rs:here}}
```

</Listing>

El primer valor `Cons` contiene `1` y otro valor `List`. Este valor `List` es
otro valor `Cons` que contiene `2` y otro valor `List`. Este valor `List` es un
valor `Cons` más que contiene `3` y un valor `List`, que finalmente es `Nil`, la
variante no recursiva que señala el final de la lista.

Si intentamos compilar el código del listado 15-3, obtenemos el error que se
muestra en el listado 15-4.

<Listing number="15-4" caption="El error que obtenemos al intentar definir una enumeración recursiva">

```console
{{#include ../listings/ch15-smart-pointers/listing-15-03/output.txt}}
```

</Listing>

El error indica que este tipo «tiene un tamaño infinito». La razón es que hemos
definido `List` con una variante que es recursiva: contiene directamente otro
valor de sí mismo. Como resultado, Rust no puede determinar cuánto espacio
necesita para almacenar un valor `List`. Desglosemos por qué obtenemos este
error. Primero, veremos cómo decide Rust cuánto espacio necesita para almacenar
un valor de un tipo no recursivo.

#### Calcular el tamaño de un tipo no recursivo {#computing-the-size-of-a-non-recursive-type}

Recuerda la enumeración `Message` que definimos en el listado 6-2 cuando
analizamos las definiciones de enumeraciones en el capítulo 6:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-02/src/main.rs:here}}
```

Para determinar cuánto espacio asignar a un valor `Message`, Rust recorre cada
una de las variantes para ver cuál necesita más espacio. Rust ve que
`Message::Quit` no necesita espacio, que `Message::Move` necesita espacio
suficiente para almacenar dos valores `i32`, y así sucesivamente. Como solo se
usará una variante, el máximo espacio que necesitará un valor `Message` es el
espacio que ocuparía almacenar la más grande de sus variantes.

Compara esto con lo que sucede cuando Rust intenta determinar cuánto espacio
necesita un tipo recursivo como la enumeración `List` del listado 15-2. El
compilador empieza examinando la variante `Cons`, que contiene un valor de tipo
`i32` y un valor de tipo `List`. Por lo tanto, `Cons` necesita una cantidad de
espacio igual al tamaño de un `i32` más el tamaño de un `List`. Para calcular
cuánta memoria necesita el tipo `List`, el compilador examina las variantes,
empezando por la variante `Cons`. La variante `Cons` contiene un valor de tipo
`i32` y un valor de tipo `List`, y este proceso continúa de forma infinita, como
se muestra en la figura 15-1.

<img alt="Una lista Cons infinita: un rectángulo etiquetado «Cons» dividido en
dos rectángulos más pequeños. El primer rectángulo pequeño contiene la etiqueta
«i32», y el segundo contiene la etiqueta «Cons» y una versión más pequeña del
rectángulo «Cons» exterior. Los rectángulos «Cons» siguen conteniendo versiones
cada vez más pequeñas de sí mismos hasta que el rectángulo más pequeño que aún
tiene espacio suficiente contiene un símbolo de infinito, lo que indica que esta
repetición continúa para siempre." src="img/trpl15-01.svg" class="center" style="width: 50%;" />

<span class="caption">Figura 15-1: Una `List` infinita compuesta por infinitas
variantes `Cons`</span>

<!-- Old headings. Do not remove or links may break. -->

<a id="using-boxt-to-get-a-recursive-type-with-a-known-size"></a>

#### Obtener un tipo recursivo con un tamaño conocido {#getting-a-recursive-type-with-a-known-size}

Como Rust no puede determinar cuánto espacio asignar a los tipos definidos
recursivamente, el compilador emite un error con esta útil sugerencia:

<!-- manual-regeneration
after doing automatic regeneration, look at listings/ch15-smart-pointers/listing-15-03/output.txt and copy the relevant line
-->

```text
help: insert some indirection (e.g., a `Box`, `Rc`, or `&`) to break the cycle
  |
2 |     Cons(i32, Box<List>),
  |               ++++    +
```

En esta sugerencia, la _indirección_ (*indirection*) significa que, en lugar de
almacenar un valor directamente, deberíamos cambiar la estructura de datos para
almacenar el valor de forma indirecta, guardando en su lugar un puntero al
valor.

Como `Box<T>` es un puntero, Rust siempre sabe cuánto espacio necesita un
`Box<T>`: el tamaño de un puntero no cambia según la cantidad de datos a los que
apunta. Esto significa que podemos poner un `Box<T>` dentro de la variante
`Cons` en lugar de poner directamente otro valor `List`. El `Box<T>` apuntará
al siguiente valor `List`, que estará en el montículo en lugar de dentro de la
variante `Cons`. Conceptualmente, seguimos teniendo una lista, creada con listas
que contienen otras listas, pero esta implementación se parece ahora más a
colocar los elementos uno al lado del otro que uno dentro de otro.

Podemos cambiar la definición de la enumeración `List` del listado 15-2 y el uso
de `List` del listado 15-3 por el código del listado 15-5, que sí compilará.

<Listing number="15-5" file-name="src/main.rs" caption="La definición de `List` que usa `Box<T>` para tener un tamaño conocido">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-05/src/main.rs}}
```

</Listing>

La variante `Cons` necesita el tamaño de un `i32` más el espacio para almacenar
los datos del puntero de la caja. La variante `Nil` no almacena valores, así que
necesita menos espacio en la pila que la variante `Cons`. Ahora sabemos que
cualquier valor `List` ocupará el tamaño de un `i32` más el tamaño de los datos
del puntero de una caja. Al usar una caja, hemos roto la cadena recursiva
infinita, de modo que el compilador puede determinar el tamaño que necesita para
almacenar un valor `List`. La figura 15-2 muestra el aspecto actual de la
variante `Cons`.

<img alt="Un rectángulo etiquetado «Cons» dividido en dos rectángulos más
pequeños. El primer rectángulo pequeño contiene la etiqueta «i32», y el segundo
contiene la etiqueta «Box» con un rectángulo interior que contiene la etiqueta
«usize», que representa el tamaño finito del puntero de la caja."
src="img/trpl15-02.svg" class="center" />

<span class="caption">Figura 15-2: Una `List` que no tiene tamaño infinito,
porque `Cons` contiene un `Box`</span>

Las cajas solo proporcionan la indirección y la asignación de memoria en el
montículo; no tienen ninguna otra capacidad especial, como las que veremos con
los demás tipos de punteros inteligentes. Tampoco tienen el sobrecoste de
rendimiento que implican esas capacidades especiales, así que pueden ser útiles
en casos como la lista cons, donde la indirección es la única característica que
necesitamos. Veremos más casos de uso de las cajas en el capítulo 18.

El tipo `Box<T>` es un puntero inteligente porque implementa el trait `Deref`,
que permite tratar los valores `Box<T>` como referencias. Cuando un valor
`Box<T>` sale del ámbito, los datos del montículo a los que apunta la caja
también se limpian gracias a la implementación del trait `Drop`. Estos dos
traits serán aún más importantes para la funcionalidad que proporcionan los
otros tipos de punteros inteligentes que analizaremos en el resto de este
capítulo. Exploremos estos dos traits con más detalle.

[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
