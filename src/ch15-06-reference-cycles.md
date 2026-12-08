## Los ciclos de referencias pueden provocar fugas de memoria {#reference-cycles-can-leak-memory}

Las garantías de seguridad de memoria de Rust hacen que sea difícil, pero no
imposible, crear accidentalmente memoria que nunca se libera (lo que se conoce
como _fuga de memoria_). Evitar por completo las fugas de memoria no es una de
las garantías de Rust, lo que significa que las fugas de memoria no comprometen
la seguridad de memoria en Rust. Podemos comprobar que Rust permite fugas de
memoria usando `Rc<T>` y `RefCell<T>`: es posible crear referencias en las que
los elementos se refieren unos a otros formando un ciclo. Esto crea fugas de
memoria porque el conteo de referencias de cada elemento del ciclo nunca llegará
a 0, y los valores nunca se liberarán.

### Crear un ciclo de referencias {#creating-a-reference-cycle}

Veamos cómo puede producirse un ciclo de referencias y cómo prevenirlo,
empezando por la definición de la enumeración `List` y un método `tail` en el
listado 15-25.

<Listing number="15-25" file-name="src/main.rs" caption="Una definición de lista cons que contiene un `RefCell<T>` para poder modificar a qué se refiere una variante `Cons`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-25/src/main.rs:here}}
```

</Listing>

Estamos usando otra variación de la definición de `List` del listado 15-5. El
segundo elemento de la variante `Cons` ahora es `RefCell<Rc<List>>`, lo que
significa que, en lugar de poder modificar el valor `i32` como hicimos en el
listado 15-24, queremos modificar el valor `List` al que apunta una variante
`Cons`. También añadimos un método `tail` para que sea cómodo acceder al segundo
elemento cuando tenemos una variante `Cons`.

En el listado 15-26, añadimos una función `main` que usa las definiciones del
listado 15-25. Este código crea una lista en `a` y una lista en `b` que apunta a
la lista de `a`. Después, modifica la lista de `a` para que apunte a `b`,
creando un ciclo de referencias. A lo largo del proceso hay sentencias
`println!` que muestran cuáles son los conteos de referencias en distintos
momentos.

<Listing number="15-26" file-name="src/main.rs" caption="Crear un ciclo de referencias entre dos valores `List` que se apuntan mutuamente">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-26/src/main.rs:here}}
```

</Listing>

Creamos una instancia de `Rc<List>` que contiene un valor `List` en la variable
`a`, con una lista inicial de `5, Nil`. Después creamos una instancia de
`Rc<List>` que contiene otro valor `List` en la variable `b`, que contiene el
valor `10` y apunta a la lista de `a`.

Modificamos `a` para que apunte a `b` en lugar de a `Nil`, creando un ciclo. Para
ello, usamos el método `tail` para obtener una referencia al
`RefCell<Rc<List>>` de `a`, que guardamos en la variable `link`. Después, usamos
el método `borrow_mut` sobre el `RefCell<Rc<List>>` para cambiar el valor
interno de un `Rc<List>` que contiene un valor `Nil` al `Rc<List>` de `b`.

Cuando ejecutamos este código, manteniendo por ahora comentada la última
sentencia `println!`, obtenemos esta salida:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-26/output.txt}}
```

El conteo de referencias de las instancias de `Rc<List>` tanto en `a` como en
`b` es de 2 después de cambiar la lista de `a` para que apunte a `b`. Al final de
`main`, Rust libera la variable `b`, lo que reduce el conteo de referencias de
la instancia de `Rc<List>` de `b` de 2 a 1. La memoria que `Rc<List>` tiene en
el montículo no se liberará en este punto porque su conteo de referencias es 1,
no 0. Después, Rust libera `a`, lo que también reduce el conteo de referencias
de la instancia de `Rc<List>` de `a` de 2 a 1. Tampoco se puede liberar la
memoria de esta instancia, porque la otra instancia de `Rc<List>` todavía se
refiere a ella. La memoria asignada a la lista nunca se recuperará. Para
visualizar este ciclo de referencias, hemos creado el diagrama de la figura 15-4.

<img alt="Un rectángulo etiquetado como «a» que apunta a un rectángulo que contiene el entero 5. Un rectángulo etiquetado como «b» que apunta a un rectángulo que contiene el entero 10. El rectángulo que contiene 5 apunta al rectángulo que contiene 10, y el rectángulo que contiene 10 apunta de vuelta al rectángulo que contiene 5, creando un ciclo." src="img/trpl15-04.svg" class="center" />

<span class="caption">Figura 15-4: Un ciclo de referencias entre las listas `a`
y `b`, que se apuntan mutuamente</span>

Si descomentas la última sentencia `println!` y ejecutas el programa, Rust
intentará imprimir este ciclo con `a` apuntando a `b`, que a su vez apunta a
`a`, y así sucesivamente hasta que se desborde la pila.

En comparación con un programa del mundo real, las consecuencias de crear un
ciclo de referencias en este ejemplo no son muy graves: justo después de crear
el ciclo de referencias, el programa termina. Sin embargo, si un programa más
complejo asignara mucha memoria formando un ciclo y la retuviera durante mucho
tiempo, usaría más memoria de la necesaria y podría saturar el sistema hasta
dejarlo sin memoria disponible.

Crear ciclos de referencias no es fácil, pero tampoco es imposible. Si tienes
valores `RefCell<T>` que contienen valores `Rc<T>` u otras combinaciones
anidadas similares de tipos con mutabilidad interior y conteo de referencias,
debes asegurarte de no crear ciclos; no puedes confiar en que Rust los detecte.
Crear un ciclo de referencias sería un error de lógica en tu programa que
deberías minimizar con pruebas automatizadas, revisiones de código y otras
prácticas de desarrollo de software.

Otra solución para evitar ciclos de referencias es reorganizar las estructuras de
datos de modo que algunas referencias expresen propiedad y otras no. Como
resultado, puedes tener ciclos formados por algunas relaciones de propiedad y
algunas relaciones sin propiedad, y solo las relaciones de propiedad influyen en
si un valor se puede liberar o no. En el listado 15-25, siempre queremos que las
variantes `Cons` sean propietarias de su lista, así que reorganizar la estructura
de datos no es posible. Veamos un ejemplo con grafos formados por nodos padre e
hijos para ver cuándo las relaciones sin propiedad son una forma adecuada de
evitar ciclos de referencias.

<!-- Old headings. Do not remove or links may break. -->

<a id="preventing-reference-cycles-turning-an-rct-into-a-weakt"></a>

### Prevenir ciclos de referencias usando `Weak<T>` {#preventing-reference-cycles-using-weakt}

Hasta ahora, hemos demostrado que llamar a `Rc::clone` incrementa el
`strong_count` de una instancia de `Rc<T>`, y que una instancia de `Rc<T>` solo
se libera si su `strong_count` es 0. También puedes crear una referencia débil
al valor que hay dentro de una instancia de `Rc<T>` llamando a `Rc::downgrade` y
pasando una referencia al `Rc<T>`. Las *referencias fuertes* son la forma de
compartir la propiedad de una instancia de `Rc<T>`. Las *referencias débiles* no
expresan una relación de propiedad, y su conteo no afecta a cuándo se libera una
instancia de `Rc<T>`. No provocan ciclos de referencias, porque cualquier ciclo
que incluya referencias débiles se rompe en cuanto el conteo de referencias
fuertes de los valores implicados llega a 0.

Cuando llamas a `Rc::downgrade`, obtienes un puntero inteligente de tipo
`Weak<T>`. En lugar de incrementar en 1 el `strong_count` de la instancia de
`Rc<T>`, llamar a `Rc::downgrade` incrementa en 1 el `weak_count`. El tipo
`Rc<T>` usa `weak_count` para llevar la cuenta de cuántas referencias `Weak<T>`
existen, de forma similar a `strong_count`. La diferencia es que `weak_count` no
tiene que ser 0 para que se libere la instancia de `Rc<T>`.

Como el valor al que hace referencia `Weak<T>` puede haberse liberado, para
hacer cualquier cosa con el valor al que apunta un `Weak<T>` debes asegurarte de
que el valor siga existiendo. Para ello, llama al método `upgrade` en una
instancia de `Weak<T>`, que devolverá un `Option<Rc<T>>`. Obtendrás un resultado
`Some` si el valor `Rc<T>` aún no se ha liberado, y un resultado `None` si el
valor `Rc<T>` se ha liberado. Como `upgrade` devuelve un `Option<Rc<T>>`, Rust
garantizará que se manejen el caso `Some` y el caso `None`, y no habrá ningún
puntero no válido.

Como ejemplo, en lugar de usar una lista cuyos elementos solo conocen al
siguiente elemento, crearemos un árbol cuyos elementos conocen a sus elementos
hijos _y_ a sus elementos padre.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-a-tree-data-structure-a-node-with-child-nodes"></a>

#### Crear una estructura de datos de árbol {#creating-a-tree-data-structure}

Para empezar, construiremos un árbol con nodos que conocen a sus nodos hijos.
Crearemos una estructura llamada `Node` que contiene su propio valor `i32`,
además de referencias a sus valores `Node` hijos:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-27/src/main.rs:here}}
```

Queremos que un `Node` sea propietario de sus hijos y queremos compartir esa
propiedad con variables para poder acceder directamente a cada `Node` del árbol.
Para ello, hacemos que los elementos del `Vec<T>` sean valores de tipo
`Rc<Node>`. También queremos modificar qué nodos son hijos de otro nodo, así que
tenemos un `RefCell<T>` en `children` envolviendo el `Vec<Rc<Node>>`.

A continuación, usamos la definición de nuestra estructura para crear una
instancia de `Node` llamada `leaf` con el valor `3` y sin hijos, y otra instancia
llamada `branch` con el valor `5` y `leaf` como uno de sus hijos, como se muestra
en el listado 15-27.

<Listing number="15-27" file-name="src/main.rs" caption="Crear un nodo `leaf` sin hijos y un nodo `branch` con `leaf` como uno de sus hijos">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-27/src/main.rs:there}}
```

</Listing>

Clonamos el `Rc<Node>` de `leaf` y lo almacenamos en `branch`, lo que significa
que el `Node` de `leaf` ahora tiene dos propietarios: `leaf` y `branch`. Podemos
llegar de `branch` a `leaf` a través de `branch.children`, pero no hay forma de
llegar de `leaf` a `branch`. La razón es que `leaf` no tiene ninguna referencia
a `branch` y no sabe que están relacionados. Queremos que `leaf` sepa que
`branch` es su padre. Lo haremos a continuación.

#### Añadir una referencia de un hijo a su padre {#adding-a-reference-from-a-child-to-its-parent}

Para que el nodo hijo conozca a su padre, tenemos que añadir un campo `parent` a
la definición de la estructura `Node`. El problema es decidir cuál debe ser el
tipo de `parent`. Sabemos que no puede contener un `Rc<T>`, porque eso crearía un
ciclo de referencias con `leaf.parent` apuntando a `branch` y `branch.children`
apuntando a `leaf`, lo que haría que sus valores `strong_count` nunca fueran 0.

Si pensamos en las relaciones de otra forma, un nodo padre debería ser
propietario de sus hijos: si se libera un nodo padre, sus nodos hijos también
deberían liberarse. Sin embargo, un hijo no debería ser propietario de su padre:
si liberamos un nodo hijo, el padre debería seguir existiendo. ¡Este es un caso
para las referencias débiles!

Así que, en lugar de `Rc<T>`, haremos que el tipo de `parent` use `Weak<T>`,
concretamente un `RefCell<Weak<Node>>`. Ahora la definición de nuestra estructura
`Node` tiene este aspecto:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-28/src/main.rs:here}}
```

Un nodo podrá referirse a su nodo padre, pero no será propietario de él. En el
listado 15-28, actualizamos `main` para usar esta nueva definición, de modo que
el nodo `leaf` tenga una forma de referirse a su padre, `branch`.

<Listing number="15-28" file-name="src/main.rs" caption="Un nodo `leaf` con una referencia débil a su nodo padre, `branch`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-28/src/main.rs:there}}
```

</Listing>

La creación del nodo `leaf` es similar a la del listado 15-27, salvo por el
campo `parent`: `leaf` empieza sin padre, así que creamos una nueva instancia de
referencia `Weak<Node>` vacía.

En este punto, cuando intentamos obtener una referencia al padre de `leaf`
usando el método `upgrade`, obtenemos un valor `None`. Lo vemos en la salida de
la primera sentencia `println!`:

```text
leaf parent = None
```

Cuando creamos el nodo `branch`, también tendrá una nueva referencia `Weak<Node>`
en el campo `parent`, porque `branch` no tiene un nodo padre. Seguimos teniendo
`leaf` como uno de los hijos de `branch`. Una vez que tenemos la instancia de
`Node` en `branch`, podemos modificar `leaf` para darle una referencia
`Weak<Node>` a su padre. Usamos el método `borrow_mut` sobre el
`RefCell<Weak<Node>>` del campo `parent` de `leaf`, y después usamos la función
`Rc::downgrade` para crear una referencia `Weak<Node>` a `branch` a partir del
`Rc<Node>` de `branch`.

Cuando imprimimos de nuevo el padre de `leaf`, esta vez obtenemos una variante
`Some` que contiene `branch`: ¡ahora `leaf` puede acceder a su padre! Cuando
imprimimos `leaf`, también evitamos el ciclo que acabó provocando un
desbordamiento de la pila como el que teníamos en el listado 15-26; las
referencias `Weak<Node>` se imprimen como `(Weak)`:

```text
leaf parent = Some(Node { value: 5, parent: RefCell { value: (Weak) },
children: RefCell { value: [Node { value: 3, parent: RefCell { value: (Weak) },
children: RefCell { value: [] } }] } })
```

La ausencia de una salida infinita indica que este código no creó un ciclo de
referencias. También podemos saberlo observando los valores que obtenemos al
llamar a `Rc::strong_count` y `Rc::weak_count`.

#### Visualizar los cambios en `strong_count` y `weak_count` {#visualizing-changes-to-strong_count-and-weak_count}

Veamos cómo cambian los valores `strong_count` y `weak_count` de las instancias
de `Rc<Node>` creando un nuevo ámbito interno y moviendo la creación de `branch`
a ese ámbito. Así podemos ver qué ocurre cuando se crea `branch` y después se
libera al salir del ámbito. Las modificaciones se muestran en el listado 15-29.

<Listing number="15-29" file-name="src/main.rs" caption="Crear `branch` en un ámbito interno y examinar los conteos de referencias fuertes y débiles">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-29/src/main.rs:here}}
```

</Listing>

Después de crear `leaf`, su `Rc<Node>` tiene un conteo fuerte de 1 y un conteo
débil de 0. En el ámbito interno, creamos `branch` y lo asociamos con `leaf`; en
ese momento, cuando imprimimos los conteos, el `Rc<Node>` de `branch` tendrá un
conteo fuerte de 1 y un conteo débil de 1 (porque `leaf.parent` apunta a `branch`
con un `Weak<Node>`). Cuando imprimimos los conteos de `leaf`, veremos que tendrá
un conteo fuerte de 2 porque `branch` ahora tiene un clon del `Rc<Node>` de
`leaf` almacenado en `branch.children`, pero seguirá teniendo un conteo débil
de 0.

Cuando termina el ámbito interno, `branch` sale del ámbito y el conteo fuerte
del `Rc<Node>` disminuye a 0, así que su `Node` se libera. El conteo débil de 1
de `leaf.parent` no influye en que el `Node` se libere o no, ¡así que no tenemos
ninguna fuga de memoria!

Si intentamos acceder al padre de `leaf` después del final del ámbito, volveremos
a obtener `None`. Al final del programa, el `Rc<Node>` de `leaf` tiene un conteo
fuerte de 1 y un conteo débil de 0, porque la variable `leaf` vuelve a ser la
única referencia al `Rc<Node>`.

Toda la lógica que gestiona los conteos y la liberación de valores está
integrada en `Rc<T>` y `Weak<T>`, y en sus implementaciones del trait `Drop`. Al
especificar en la definición de `Node` que la relación de un hijo con su padre
debe ser una referencia `Weak<T>`, puedes hacer que los nodos padre apunten a los
nodos hijos y viceversa sin crear un ciclo de referencias ni fugas de memoria.

## Resumen {#summary}

En este capítulo hemos visto cómo usar punteros inteligentes para ofrecer
garantías y compromisos distintos de los que Rust aplica de forma predeterminada
con las referencias normales. El tipo `Box<T>` tiene un tamaño conocido y apunta
a datos asignados en el montículo. El tipo `Rc<T>` lleva la cuenta del número de
referencias a datos en el montículo para que esos datos puedan tener varios
propietarios. El tipo `RefCell<T>`, con su mutabilidad interior, nos proporciona
un tipo que podemos usar cuando necesitamos un tipo inmutable pero tenemos que
cambiar un valor interno de ese tipo; además, aplica las reglas de préstamo en
tiempo de ejecución en lugar de en tiempo de compilación.

También hemos hablado de los traits `Deref` y `Drop`, que permiten gran parte de
la funcionalidad de los punteros inteligentes. Hemos explorado los ciclos de
referencias que pueden provocar fugas de memoria y cómo evitarlos con `Weak<T>`.

Si este capítulo ha despertado tu interés y quieres implementar tus propios
punteros inteligentes, consulta [«The Rustonomicon»][nomicon] para obtener más
información útil.

A continuación, hablaremos de la concurrencia en Rust. Incluso aprenderás sobre
algunos punteros inteligentes nuevos.

[nomicon]: ../nomicon/index.html
