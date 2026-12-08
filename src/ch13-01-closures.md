<!-- Old headings. Do not remove or links may break. -->

<a id="closures-anonymous-functions-that-can-capture-their-environment"></a>
<a id="closures-anonymous-functions-that-capture-their-environment"></a>

## Clausuras {#closures}

Las clausuras (*closure*) de Rust son funciones anónimas que puedes guardar en
una variable o pasar como argumentos a otras funciones. Puedes crear la clausura
en un lugar y luego llamarla en otro para evaluarla en un contexto diferente. A
diferencia de las funciones, las clausuras pueden capturar valores del ámbito en
el que se definen. Vamos a mostrar cómo estas características de las clausuras
permiten reutilizar código y personalizar el comportamiento.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-an-abstraction-of-behavior-with-closures"></a>
<a id="refactoring-using-functions"></a>
<a id="refactoring-with-closures-to-store-code"></a>
<a id="capturing-the-environment-with-closures"></a>

### Capturar el entorno {#capturing-the-environment}

Primero veremos cómo podemos usar clausuras para capturar valores del entorno en
el que se definen y usarlos más tarde. Este es el escenario: de vez en cuando,
nuestra empresa de camisetas regala, como promoción, una camiseta exclusiva de
edición limitada a alguien de nuestra lista de correo. Quienes están en la lista
pueden añadir opcionalmente su color favorito a su perfil. Si la persona elegida
para recibir una camiseta gratis tiene configurado su color favorito, recibe una
camiseta de ese color. Si la persona no ha especificado un color favorito, recibe
el color del que la empresa tenga más existencias en ese momento.

Hay muchas formas de implementar esto. Para este ejemplo, vamos a usar una
enumeración llamada `ShirtColor` que tiene las variantes `Red` y `Blue`
(limitamos el número de colores disponibles por simplicidad). Representamos el
inventario de la empresa con una estructura `Inventory` cuyo campo `shirts`
contiene un `Vec<ShirtColor>` con los colores de camiseta que hay actualmente en
existencias. El método `giveaway` definido en `Inventory` recibe la preferencia
opcional de color de camiseta de la persona ganadora de la camiseta gratis y
devuelve el color de camiseta que recibirá. Esta configuración se muestra en el
listado 13-1.

<Listing number="13-1" file-name="src/main.rs" caption="Situación de la promoción de camisetas de la empresa">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-01/src/main.rs}}
```

</Listing>

Al `store` definido en `main` le quedan dos camisetas azules y una roja por
distribuir en esta promoción de edición limitada. Llamamos al método
`giveaway` para un usuario con preferencia por una camiseta roja y para un
usuario sin ninguna preferencia.

De nuevo, este código podría implementarse de muchas maneras, y aquí, para
centrarnos en las clausuras, nos hemos ceñido a conceptos que ya has aprendido,
salvo por el cuerpo del método `giveaway`, que usa una clausura. En el método
`giveaway`, obtenemos la preferencia del usuario como un parámetro de tipo
`Option<ShirtColor>` y llamamos al método `unwrap_or_else` sobre
`user_preference`. El [método `unwrap_or_else` de `Option<T>`][unwrap-or-else]<!-- ignore -->
está definido en la biblioteca estándar. Recibe un argumento: una clausura sin
argumentos que devuelve un valor `T` (el mismo tipo que se almacena en la
variante `Some` de `Option<T>`, en este caso `ShirtColor`). Si el `Option<T>` es
la variante `Some`, `unwrap_or_else` devuelve el valor que contiene el `Some`. Si
el `Option<T>` es la variante `None`, `unwrap_or_else` llama a la clausura y
devuelve el valor que devuelve la clausura.

Especificamos la expresión de clausura `|| self.most_stocked()` como argumento
de `unwrap_or_else`. Se trata de una clausura que no recibe parámetros (si la
clausura tuviera parámetros, aparecerían entre las dos barras verticales). El
cuerpo de la clausura llama a `self.most_stocked()`. Aquí estamos definiendo la
clausura, y la implementación de `unwrap_or_else` evaluará la clausura más tarde
si el resultado es necesario.

Al ejecutar este código se imprime lo siguiente:

```console
{{#include ../listings/ch13-functional-features/listing-13-01/output.txt}}
```

Un aspecto interesante es que hemos pasado una clausura que llama a
`self.most_stocked()` sobre la instancia actual de `Inventory`. La biblioteca
estándar no necesitaba saber nada sobre los tipos `Inventory` o `ShirtColor` que
hemos definido, ni sobre la lógica que queremos usar en este escenario. La
clausura captura una referencia inmutable a la instancia de `Inventory` de
`self` y la pasa, junto con el código que especificamos, al método
`unwrap_or_else`. Las funciones, en cambio, no pueden capturar su entorno de
esta manera.

<!-- Old headings. Do not remove or links may break. -->

<a id="closure-type-inference-and-annotation"></a>

### Inferir y anotar los tipos de las clausuras {#inferring-and-annotating-closure-types}

Hay más diferencias entre funciones y clausuras. Por lo general, las clausuras
no requieren que anotes los tipos de los parámetros ni del valor de retorno como
hacen las funciones `fn`. Las anotaciones de tipo son obligatorias en las
funciones porque los tipos forman parte de una interfaz explícita que se expone
a quienes las usan. Definir esta interfaz de forma rígida es importante para
garantizar que todo el mundo coincida en qué tipos de valores usa y devuelve una
función. Las clausuras, en cambio, no se usan en una interfaz expuesta de este
modo: se almacenan en variables y se usan sin darles un nombre ni exponerlas a
quienes usan nuestra biblioteca.

Las clausuras suelen ser breves y solo son relevantes dentro de un contexto
estrecho, no en cualquier escenario arbitrario. Dentro de estos contextos
limitados, el compilador puede inferir los tipos de los parámetros y el tipo de
retorno, de forma similar a como puede inferir los tipos de la mayoría de las
variables (hay casos poco frecuentes en los que el compilador también necesita
anotaciones de tipo para las clausuras).

Como ocurre con las variables, podemos añadir anotaciones de tipo si queremos
ser más explícitos y claros a costa de ser más verbosos de lo estrictamente
necesario. Anotar los tipos de una clausura daría lugar a una definición como la
que se muestra en el listado 13-2. En este ejemplo, definimos una clausura y la
almacenamos en una variable en lugar de definirla en el lugar donde la pasamos
como argumento, como hicimos en el listado 13-1.

<Listing number="13-2" file-name="src/main.rs" caption="Añadir anotaciones de tipo opcionales para los tipos de los parámetros y del valor de retorno en la clausura">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-02/src/main.rs:here}}
```

</Listing>

Con las anotaciones de tipo añadidas, la sintaxis de las clausuras se parece más
a la de las funciones. Aquí definimos, para compararlas, una función que suma 1
a su parámetro y una clausura que tiene el mismo comportamiento. Hemos añadido
algunos espacios para alinear las partes relevantes. Esto ilustra cómo la
sintaxis de las clausuras es similar a la sintaxis de las funciones, salvo por
el uso de las barras verticales y por la cantidad de sintaxis opcional:

```rust,ignore
fn  add_one_v1   (x: u32) -> u32 { x + 1 }
let add_one_v2 = |x: u32| -> u32 { x + 1 };
let add_one_v3 = |x|             { x + 1 };
let add_one_v4 = |x|               x + 1  ;
```

La primera línea muestra una definición de función, y la segunda, una definición
de clausura totalmente anotada. En la tercera línea, quitamos las anotaciones de
tipo de la definición de la clausura. En la cuarta línea, quitamos las llaves,
que son opcionales porque el cuerpo de la clausura tiene una sola expresión.
Todas son definiciones válidas que producirán el mismo comportamiento cuando se
llamen. Las líneas `add_one_v3` y `add_one_v4` requieren que se evalúen las
clausuras para poder compilar, porque los tipos se inferirán a partir de su uso.
Esto es similar a que `let v = Vec::new();` necesite anotaciones de tipo, o a
que se inserten valores de algún tipo en el `Vec`, para que Rust pueda inferir
el tipo.

En las definiciones de clausuras, el compilador inferirá un tipo concreto para
cada uno de sus parámetros y para su valor de retorno. Por ejemplo, el listado
13-3 muestra la definición de una clausura breve que solo devuelve el valor que
recibe como parámetro. Esta clausura no es muy útil salvo para este ejemplo. Ten
en cuenta que no hemos añadido ninguna anotación de tipo a la definición. Como
no hay anotaciones de tipo, podemos llamar a la clausura con cualquier tipo, lo
que hemos hecho aquí con `String` la primera vez. Si después intentamos llamar a
`example_closure` con un entero, obtendremos un error.

<Listing number="13-3" file-name="src/main.rs" caption="Intentar llamar a una clausura cuyos tipos se infieren con dos tipos diferentes">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-03/src/main.rs:here}}
```

</Listing>

El compilador nos da este error:

```console
{{#include ../listings/ch13-functional-features/listing-13-03/output.txt}}
```

La primera vez que llamamos a `example_closure` con el valor `String`, el
compilador infiere que el tipo de `x` y el tipo de retorno de la clausura son
`String`. Esos tipos quedan entonces fijados en la clausura guardada en
`example_closure`, y obtenemos un error de tipo cuando intentamos usar después
un tipo diferente con la misma clausura.

### Capturar referencias o mover la propiedad {#capturing-references-or-moving-ownership}

Las clausuras pueden capturar valores de su entorno de tres maneras, que se
corresponden directamente con las tres formas en que una función puede recibir
un parámetro: tomar prestado de forma inmutable, tomar prestado de forma mutable
y tomar la propiedad. La clausura decidirá cuál de ellas usar según lo que el
cuerpo de la clausura haga con los valores capturados.

En el listado 13-4, definimos una clausura que captura una referencia inmutable
al vector llamado `list` porque solo necesita una referencia inmutable para
imprimir el valor.

<Listing number="13-4" file-name="src/main.rs" caption="Definir y llamar a una clausura que captura una referencia inmutable">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-04/src/main.rs}}
```

</Listing>

Este ejemplo también ilustra que una variable puede enlazarse con la definición
de una clausura, y que después podemos llamar a la clausura usando el nombre de
la variable y paréntesis, como si el nombre de la variable fuera el de una
función.

Como podemos tener varias referencias inmutables a `list` al mismo tiempo,
`list` sigue siendo accesible desde el código anterior a la definición de la
clausura, el posterior a la definición pero anterior a la llamada, y el posterior
a la llamada. Este código compila, se ejecuta e imprime:

```console
{{#include ../listings/ch13-functional-features/listing-13-04/output.txt}}
```

A continuación, en el listado 13-5, cambiamos el cuerpo de la clausura para que
añada un elemento al vector `list`. Ahora la clausura captura una referencia
mutable.

<Listing number="13-5" file-name="src/main.rs" caption="Definir y llamar a una clausura que captura una referencia mutable">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-05/src/main.rs}}
```

</Listing>

Este código compila, se ejecuta e imprime:

```console
{{#include ../listings/ch13-functional-features/listing-13-05/output.txt}}
```

Ten en cuenta que ya no hay un `println!` entre la definición y la llamada a la
clausura `borrows_mutably`: cuando se define `borrows_mutably`, esta captura una
referencia mutable a `list`. No volvemos a usar la clausura después de llamarla,
así que el préstamo mutable termina. Entre la definición de la clausura y la
llamada a la clausura no se permite un préstamo inmutable para imprimir, porque
no se permite ningún otro préstamo mientras existe un préstamo mutable.
¡Intenta añadir un `println!` ahí para ver qué mensaje de error obtienes!

Si quieres forzar a la clausura a tomar la propiedad de los valores que usa del
entorno, aunque el cuerpo de la clausura no necesite estrictamente la propiedad,
puedes usar la palabra clave `move` antes de la lista de parámetros.

Esta técnica resulta útil sobre todo al pasar una clausura a un hilo nuevo para
mover los datos de modo que el nuevo hilo sea su propietario. Hablaremos en
detalle de los hilos y de por qué querrías usarlos en el capítulo 16, cuando
hablemos de concurrencia, pero por ahora exploremos brevemente cómo lanzar un
hilo nuevo usando una clausura que necesita la palabra clave `move`. El listado
13-6 muestra el listado 13-4 modificado para imprimir el vector en un hilo nuevo
en lugar de en el hilo principal.

<Listing number="13-6" file-name="src/main.rs" caption="Usar `move` para forzar que la clausura del hilo tome la propiedad de `list`">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-06/src/main.rs}}
```

</Listing>

Lanzamos un hilo nuevo y le pasamos como argumento una clausura que ejecutar.
El cuerpo de la clausura imprime el vector. En el listado 13-4, la clausura solo
capturaba `list` mediante una referencia inmutable porque es el mínimo acceso a
`list` necesario para imprimirlo. En este ejemplo, aunque el
cuerpo de la clausura sigue necesitando solo una referencia inmutable, debemos
especificar que `list` se mueva a la clausura colocando la palabra clave `move`
al principio de la definición de la clausura. Si el hilo principal realizara más
operaciones antes de llamar a `join` en el hilo nuevo, el hilo nuevo podría
terminar antes que el resto del hilo principal, o el hilo principal podría
terminar primero. Si el hilo principal mantuviera la propiedad de `list` pero
terminara antes que el hilo nuevo y liberara `list`, la referencia inmutable del
hilo dejaría de ser válida. Por lo tanto, el compilador exige que `list` se mueva
a la clausura que se pasa al hilo nuevo para que la referencia sea válida.
¡Intenta quitar la palabra clave `move` o usar `list` en el hilo principal
después de definir la clausura para ver qué errores del compilador obtienes!

<!-- Old headings. Do not remove or links may break. -->

<a id="storing-closures-using-generic-parameters-and-the-fn-traits"></a>
<a id="limitations-of-the-cacher-implementation"></a>
<a id="moving-captured-values-out-of-the-closure-and-the-fn-traits"></a>
<a id="moving-captured-values-out-of-closures-and-the-fn-traits"></a>

### Mover valores capturados fuera de las clausuras {#moving-captured-values-out-of-closures}

Una vez que una clausura ha capturado una referencia o ha tomado la propiedad de
un valor del entorno en el que se define (lo que afecta a qué se mueve _dentro_
de la clausura, si es que se mueve algo), el código del cuerpo de la clausura
define qué ocurre con las referencias o los valores cuando la clausura se evalúa
más tarde (lo que afecta a qué se mueve _fuera_ de la clausura, si es que se
mueve algo).

El cuerpo de una clausura puede hacer cualquiera de estas cosas: mover un valor
capturado fuera de la clausura, mutar el valor capturado, no mover ni mutar el
valor, o no capturar nada del entorno desde el principio.

La forma en que una clausura captura y maneja los valores del entorno afecta a
qué traits implementa, y los traits son la manera en que las funciones y las
estructuras pueden especificar qué tipos de clausuras pueden usar. Las clausuras
implementarán automáticamente uno, dos o los tres traits `Fn`, de forma aditiva,
según cómo maneje los valores el cuerpo de la clausura:

* `FnOnce` se aplica a las clausuras que se pueden llamar una vez. Todas las
  clausuras implementan al menos este trait porque todas las clausuras se pueden
  llamar. Una clausura que mueva valores capturados fuera de su cuerpo solo
  implementará `FnOnce` y ninguno de los otros traits `Fn`, porque solo se puede
  llamar una vez.
* `FnMut` se aplica a las clausuras que no mueven valores capturados fuera de su
  cuerpo pero que podrían mutar los valores capturados. Estas clausuras se pueden
  llamar más de una vez.
* `Fn` se aplica a las clausuras que no mueven valores capturados fuera de su
  cuerpo y no mutan los valores capturados, así como a las clausuras que no
  capturan nada de su entorno. Estas clausuras se pueden llamar más de una vez
  sin mutar su entorno, lo cual es importante en casos como llamar a una
  clausura varias veces de forma concurrente.

Veamos la definición del método `unwrap_or_else` de `Option<T>` que usamos en el
listado 13-1:

```rust,ignore
impl<T> Option<T> {
    pub fn unwrap_or_else<F>(self, f: F) -> T
    where
        F: FnOnce() -> T
    {
        match self {
            Some(x) => x,
            None => f(),
        }
    }
}
```

Recuerda que `T` es el tipo genérico que representa el tipo del valor de la
variante `Some` de un `Option`. Ese tipo `T` es también el tipo de retorno de la
función `unwrap_or_else`: el código que llama a `unwrap_or_else` sobre un
`Option<String>`, por ejemplo, obtendrá un `String`.

A continuación, observa que la función `unwrap_or_else` tiene el parámetro de
tipo genérico adicional `F`. El tipo `F` es el tipo del parámetro llamado `f`,
que es la clausura que proporcionamos al llamar a `unwrap_or_else`.

La restricción de trait especificada para el tipo genérico `F` es
`FnOnce() -> T`, lo que significa que `F` debe poder llamarse una vez, no
recibir argumentos y devolver un `T`. Usar `FnOnce` en la restricción de trait
expresa la restricción de que `unwrap_or_else` no llamará a `f` más de una vez.
En el cuerpo de `unwrap_or_else`, podemos ver que si el `Option` es `Some`, no se
llamará a `f`. Si el `Option` es `None`, se llamará a `f` una vez. Como todas las
clausuras implementan `FnOnce`, `unwrap_or_else` acepta los tres tipos de
clausuras y es tan flexible como puede serlo.

> Nota: Si lo que queremos hacer no requiere capturar un valor del entorno,
> podemos usar el nombre de una función en lugar de una clausura donde
> necesitemos algo que implemente uno de los traits `Fn`. Por ejemplo, sobre un
> valor `Option<Vec<T>>`, podríamos llamar a `unwrap_or_else(Vec::new)` para
> obtener un vector nuevo y vacío si el valor es `None`. El compilador
> implementa automáticamente el trait `Fn` que corresponda para una definición
> de función.

Ahora veamos el método `sort_by_key` de la biblioteca estándar, definido para
slices, para ver en qué se diferencia de `unwrap_or_else` y por qué `sort_by_key`
usa `FnMut` en lugar de `FnOnce` en la restricción de trait. La clausura recibe
un argumento en forma de referencia al elemento actual del slice que se está
considerando, y devuelve un valor de tipo `K` que se puede ordenar. Esta función
es útil cuando quieres ordenar un slice por una característica concreta de cada
elemento. En el listado 13-7, tenemos una lista de instancias de `Rectangle` y
usamos `sort_by_key` para ordenarlas por su campo `width`, de menor a mayor.

<Listing number="13-7" file-name="src/main.rs" caption="Usar `sort_by_key` para ordenar los rectángulos por su anchura">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-07/src/main.rs}}
```

</Listing>

Este código imprime:

```console
{{#include ../listings/ch13-functional-features/listing-13-07/output.txt}}
```

La razón por la que `sort_by_key` está definido para recibir una clausura
`FnMut` es que llama a la clausura varias veces: una por cada elemento del
slice. La clausura `|r| r.width` no captura, muta ni mueve nada de su entorno,
así que cumple los requisitos de la restricción de trait.

En cambio, el listado 13-8 muestra un ejemplo de una clausura que implementa
solo el trait `FnOnce`, porque mueve un valor fuera de la clausura. El
compilador no nos dejará usar esta clausura con `sort_by_key`.

<Listing number="13-8" file-name="src/main.rs" caption="Intentar usar una clausura `FnOnce` con `sort_by_key`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-08/src/main.rs}}
```

</Listing>

Esta es una forma artificial y enrevesada (que no funciona) de intentar contar
el número de veces que `sort_by_key` llama a la clausura al ordenar `list`. Este
código intenta llevar esa cuenta insertando `value` —un `String` del entorno de
la clausura— en el vector `sort_operations`. La clausura captura `value` y luego
mueve `value` fuera de la clausura transfiriendo la propiedad de `value` al
vector `sort_operations`. Esta clausura se puede llamar una vez; intentar
llamarla una segunda vez no funcionaría, porque `value` ya no estaría en el
entorno para volver a insertarlo en `sort_operations`. Por lo tanto, esta
clausura solo implementa `FnOnce`. Cuando intentamos compilar este código,
obtenemos este error que indica que `value` no se puede mover fuera de la
clausura porque la clausura debe implementar `FnMut`:

```console
{{#include ../listings/ch13-functional-features/listing-13-08/output.txt}}
```

El error señala la línea del cuerpo de la clausura que mueve `value` fuera de
ella. Para solucionarlo, debemos cambiar el cuerpo para que no mueva valores
fuera de la clausura. Mantener un contador en el entorno e incrementar su valor
en el cuerpo de la clausura es una forma más directa de contar el número de
veces que se llama a la clausura. La clausura del listado 13-9 funciona con
`sort_by_key` porque solo captura una referencia mutable al contador
`num_sort_operations` y, por lo tanto, se puede llamar más de una vez.

<Listing number="13-9" file-name="src/main.rs" caption="Se permite usar una clausura `FnMut` con `sort_by_key`">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-09/src/main.rs}}
```

</Listing>

Los traits `Fn` son importantes al definir o usar funciones o tipos que hacen
uso de clausuras. En la siguiente sección hablaremos de los iteradores. Muchos
métodos de iteradores reciben argumentos de clausura, así que, a medida que
avanzamos, ¡ten en cuenta estos detalles de las clausuras!

[unwrap-or-else]: ../std/option/enum.Option.html#method.unwrap_or_else
