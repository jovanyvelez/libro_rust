## Traits avanzados {#advanced-traits}

Vimos los traits por primera vez en la sección [«Definir comportamiento
compartido con traits»][traits]<!-- ignore --> del capítulo 10, pero no
analizamos los detalles más avanzados. Ahora que sabes más sobre Rust, podemos
entrar en materia.

<!-- Old headings. Do not remove or links may break. -->

<a id="specifying-placeholder-types-in-trait-definitions-with-associated-types"></a>
<a id="associated-types"></a>

### Definir traits con tipos asociados {#defining-traits-with-associated-types}

_Los tipos asociados_ conectan un marcador de posición de tipo con un trait, de
modo que las definiciones de los métodos del trait pueden usar esos tipos de
marcador de posición en sus firmas. El implementador de un trait especificará
el tipo concreto que se usará en lugar del tipo de marcador de posición para esa
implementación en particular. Así, podemos definir un trait que use algunos
tipos sin necesidad de saber exactamente cuáles son hasta que se implemente el
trait.

Hemos descrito la mayoría de las características avanzadas de este capítulo
como de uso poco frecuente. Los tipos asociados están en un punto intermedio:
se usan con menos frecuencia que las características explicadas en el resto del
libro, pero más a menudo que muchas de las otras características analizadas en
este capítulo.

Un ejemplo de trait con un tipo asociado es el trait `Iterator` que proporciona
la biblioteca estándar. El tipo asociado se llama `Item` y representa el tipo de
los valores sobre los que itera el tipo que implementa el trait `Iterator`. La
definición del trait `Iterator` es como se muestra en el listado 20-13.

<Listing number="20-13" caption="La definición del trait `Iterator`, que tiene un tipo asociado `Item`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-13/src/lib.rs}}
```

</Listing>

El tipo `Item` es un marcador de posición, y la definición del método `next`
muestra que devolverá valores de tipo `Option<Self::Item>`. Los implementadores
del trait `Iterator` especificarán el tipo concreto para `Item`, y el método
`next` devolverá un `Option` que contiene un valor de ese tipo concreto.

Los tipos asociados podrían parecer un concepto similar a los genéricos, ya que
estos últimos nos permiten definir una función sin especificar qué tipos puede
manejar. Para examinar la diferencia entre ambos conceptos, veremos una
implementación del trait `Iterator` en un tipo llamado `Counter` que especifica
que el tipo `Item` es `u32`:

<Listing file-name="src/lib.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-22-iterator-on-counter/src/lib.rs:ch19}}
```

</Listing>

Esta sintaxis parece comparable a la de los genéricos. Entonces, ¿por qué no
definir simplemente el trait `Iterator` con genéricos, como se muestra en el
listado 20-14?

<Listing number="20-14" caption="Una definición hipotética del trait `Iterator` usando genéricos">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-14/src/lib.rs}}
```

</Listing>

La diferencia es que, al usar genéricos, como en el listado 20-14, debemos
anotar los tipos en cada implementación; como también podemos implementar
`Iterator<String> for Counter` o cualquier otro tipo, podríamos tener varias
implementaciones de `Iterator` para `Counter`. En otras palabras, cuando un
trait tiene un parámetro genérico, se puede implementar para un tipo varias
veces, cambiando los tipos concretos de los parámetros de tipo genéricos cada
vez. Si usáramos el método `next` en `Counter`, tendríamos que proporcionar
anotaciones de tipo para indicar qué implementación de `Iterator` queremos usar.

Con los tipos asociados, no necesitamos anotar los tipos, porque no podemos
implementar un trait en un tipo varias veces. En el listado 20-13, con la
definición que usa tipos asociados, podemos elegir cuál será el tipo de `Item`
solo una vez, porque solo puede haber un `impl Iterator for Counter`. No tenemos
que especificar que queremos un iterador de valores `u32` en cada lugar donde
llamemos a `next` sobre `Counter`.

Los tipos asociados también pasan a formar parte del contrato del trait: los
implementadores del trait deben proporcionar un tipo que ocupe el lugar del
marcador de posición del tipo asociado. A menudo, los tipos asociados tienen un
nombre que describe cómo se usará el tipo, y documentar el tipo asociado en la
documentación de la API es una buena práctica.

<!-- Old headings. Do not remove or links may break. -->

<a id="default-generic-type-parameters-and-operator-overloading"></a>

### Usar parámetros de tipo predeterminados y sobrecarga de operadores {#using-default-generic-parameters-and-operator-overloading}

Cuando usamos parámetros de tipo genéricos, podemos especificar un tipo concreto
predeterminado para el tipo genérico. Esto elimina la necesidad de que los
implementadores del trait especifiquen un tipo concreto si el tipo
predeterminado sirve. Especificas un tipo predeterminado al declarar un tipo
genérico con la sintaxis `<PlaceholderType=ConcreteType>`.

Un gran ejemplo de una situación en la que esta técnica resulta útil es la
_sobrecarga de operadores_, en la que personalizas el comportamiento de un
operador (como `+`) en situaciones particulares.

Rust no te permite crear tus propios operadores ni sobrecargar operadores
arbitrarios. Pero puedes sobrecargar las operaciones y los traits
correspondientes que se enumeran en `std::ops` implementando los traits
asociados al operador. Por ejemplo, en el listado 20-15, sobrecargamos el
operador `+` para sumar dos instancias de `Point`. Lo hacemos implementando el
trait `Add` en una estructura `Point`.

<Listing number="20-15" file-name="src/main.rs" caption="Implementar el trait `Add` para sobrecargar el operador `+` en instancias de `Point`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-15/src/main.rs}}
```

</Listing>

El método `add` suma los valores `x` de dos instancias de `Point` y los valores
`y` de dos instancias de `Point` para crear un nuevo `Point`. El trait `Add`
tiene un tipo asociado llamado `Output` que determina el tipo que devuelve el
método `add`.

El tipo genérico predeterminado de este código está dentro del trait `Add`.
Esta es su definición:

```rust
trait Add<Rhs=Self> {
    type Output;

    fn add(self, rhs: Rhs) -> Self::Output;
}
```

Este código debería resultarte en general familiar: un trait con un método y un
tipo asociado. La parte nueva es `Rhs=Self`: esta sintaxis se denomina
_parámetros de tipo predeterminados_. El parámetro de tipo genérico `Rhs`
(abreviatura de «right-hand side», lado derecho) define el tipo del parámetro
`rhs` en el método `add`. Si no especificamos un tipo concreto para `Rhs`
cuando implementamos el trait `Add`, el tipo de `Rhs` será `Self` de forma
predeterminada, que será el tipo sobre el que estamos implementando `Add`.

Cuando implementamos `Add` para `Point`, usamos el valor predeterminado de `Rhs`
porque queríamos sumar dos instancias de `Point`. Veamos un ejemplo de
implementación del trait `Add` en el que queremos personalizar el tipo `Rhs` en
lugar de usar el predeterminado.

Tenemos dos estructuras, `Millimeters` y `Meters`, que contienen valores en
unidades diferentes. Esta envoltura fina de un tipo existente en otra estructura
se conoce como el _patrón newtype_, que describimos con más detalle en la
sección [«Implementar traits externos con el patrón
newtype»][newtype]<!-- ignore -->. Queremos sumar valores en milímetros a
valores en metros y que la implementación de `Add` haga la conversión
correctamente. Podemos implementar `Add` para `Millimeters` con `Meters` como
`Rhs`, como se muestra en el listado 20-16.

<Listing number="20-16" file-name="src/lib.rs" caption="Implementar el trait `Add` en `Millimeters` para sumar `Millimeters` y `Meters`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-16/src/lib.rs}}
```

</Listing>

Para sumar `Millimeters` y `Meters`, especificamos `impl Add<Meters>` para
establecer el valor del parámetro de tipo `Rhs` en lugar de usar el valor
predeterminado `Self`.

Usarás los parámetros de tipo predeterminados de dos formas principales:

1. Para extender un tipo sin romper el código existente
2. Para permitir la personalización en casos específicos que la mayoría de los
   usuarios no necesitarán

El trait `Add` de la biblioteca estándar es un ejemplo del segundo propósito:
normalmente, sumarás dos tipos similares, pero el trait `Add` ofrece la
posibilidad de personalizar más allá de eso. Usar un parámetro de tipo
predeterminado en la definición del trait `Add` significa que no tienes que
especificar el parámetro adicional la mayoría de las veces. En otras palabras,
no hace falta escribir código repetitivo de implementación, lo que facilita el
uso del trait.

El primer propósito es similar al segundo, pero a la inversa: si quieres añadir
un parámetro de tipo a un trait existente, puedes darle un valor predeterminado
para permitir la extensión de la funcionalidad del trait sin romper el código de
implementación existente.

<!-- Old headings. Do not remove or links may break. -->

<a id="fully-qualified-syntax-for-disambiguation-calling-methods-with-the-same-name"></a>
<a id="disambiguating-between-methods-with-the-same-name"></a>

### Desambiguar entre métodos con el mismo nombre {#disambiguating-between-identically-named-methods}

Nada en Rust impide que un trait tenga un método con el mismo nombre que el
método de otro trait, ni tampoco impide que implementes ambos traits en un mismo
tipo. También es posible implementar directamente en el tipo un método con el
mismo nombre que los métodos de los traits.

Al llamar a métodos con el mismo nombre, tendrás que decirle a Rust cuál quieres
usar. Considera el código del listado 20-17, donde hemos definido dos traits,
`Pilot` y `Wizard`, que tienen un método llamado `fly`. Después implementamos
ambos traits en un tipo `Human` que ya tiene un método llamado `fly` implementado
directamente. Cada método `fly` hace algo diferente.

<Listing number="20-17" file-name="src/main.rs" caption="Se definen dos traits con un método `fly` y se implementan en el tipo `Human`, y además se implementa un método `fly` directamente en `Human`.">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-17/src/main.rs:here}}
```

</Listing>

Cuando llamamos a `fly` en una instancia de `Human`, el compilador opta por
llamar al método implementado directamente en el tipo, como se muestra en el
listado 20-18.

<Listing number="20-18" file-name="src/main.rs" caption="Llamar a `fly` en una instancia de `Human`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-18/src/main.rs:here}}
```

</Listing>

Ejecutar este código imprimirá `*waving arms furiously*`, lo que muestra que
Rust llamó al método `fly` implementado directamente en `Human`.

Para llamar a los métodos `fly` del trait `Pilot` o del trait `Wizard`,
necesitamos usar una sintaxis más explícita para especificar a qué método `fly`
nos referimos. El listado 20-19 demuestra esta sintaxis.

<Listing number="20-19" file-name="src/main.rs" caption="Especificar qué método `fly` del trait queremos llamar">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-19/src/main.rs:here}}
```

</Listing>

Especificar el nombre del trait antes del nombre del método aclara a Rust qué
implementación de `fly` queremos llamar. También podríamos escribir
`Human::fly(&person)`, que es equivalente a `person.fly()` que usamos en el
listado 20-19, pero es un poco más largo de escribir si no necesitamos
desambiguar.

Ejecutar este código imprime lo siguiente:

```console
{{#include ../listings/ch20-advanced-features/listing-20-19/output.txt}}
```

Debido a que el método `fly` toma un parámetro `self`, si tuviéramos dos _tipos_
que implementan un mismo _trait_, Rust podría averiguar qué implementación del
trait usar según el tipo de `self`.

Sin embargo, las funciones asociadas que no son métodos no tienen un parámetro
`self`. Cuando hay varios tipos o traits que definen funciones que no son
métodos con el mismo nombre, Rust no siempre sabe a qué tipo te refieres a menos
que uses la sintaxis totalmente cualificada. Por ejemplo, en el listado 20-20,
creamos un trait para un refugio de animales que quiere ponerle a todos los
cachorros el nombre Spot. Creamos un trait `Animal` con una función asociada que
no es método, `baby_name`. El trait `Animal` se implementa para la estructura
`Dog`, en la que también proporcionamos directamente una función asociada que no
es método, `baby_name`.

<Listing number="20-20" file-name="src/main.rs" caption="Un trait con una función asociada y un tipo con una función asociada del mismo nombre que también implementa el trait">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-20/src/main.rs}}
```

</Listing>

Implementamos el código para llamar Spot a todos los cachorros en la función
asociada `baby_name` definida en `Dog`. El tipo `Dog` también implementa el trait
`Animal`, que describe características que tienen todos los animales. Las crías
de perro se llaman cachorros, y eso se expresa en la implementación del trait
`Animal` en `Dog`, en la función `baby_name` asociada al trait `Animal`.

En `main`, llamamos a la función `Dog::baby_name`, que llama directamente a la
función asociada definida en `Dog`. Este código imprime lo siguiente:

```console
{{#include ../listings/ch20-advanced-features/listing-20-20/output.txt}}
```

Esta salida no es la que queríamos. Queremos llamar a la función `baby_name` que
forma parte del trait `Animal` que implementamos en `Dog`, para que el código
imprima `A baby dog is called a puppy`. La técnica de especificar el nombre del
trait que usamos en el listado 20-19 no ayuda aquí; si cambiamos `main` al
código del listado 20-21, obtendremos un error de compilación.

<Listing number="20-21" file-name="src/main.rs" caption="Intentar llamar a la función `baby_name` del trait `Animal`, pero Rust no sabe qué implementación usar">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-21/src/main.rs:here}}
```

</Listing>

Como `Animal::baby_name` no tiene un parámetro `self`, y podría haber otros
tipos que implementen el trait `Animal`, Rust no puede averiguar qué
implementación de `Animal::baby_name` queremos. Obtendremos este error del
compilador:

```console
{{#include ../listings/ch20-advanced-features/listing-20-21/output.txt}}
```

Para desambiguar y decirle a Rust que queremos usar la implementación de
`Animal` para `Dog` en lugar de la implementación de `Animal` para algún otro
tipo, necesitamos usar la sintaxis totalmente cualificada. El listado 20-22
demuestra cómo usar la sintaxis totalmente cualificada.

<Listing number="20-22" file-name="src/main.rs" caption="Usar la sintaxis totalmente cualificada para especificar que queremos llamar a la función `baby_name` del trait `Animal` tal como está implementada en `Dog`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-22/src/main.rs:here}}
```

</Listing>

Le proporcionamos a Rust una anotación de tipo dentro de los corchetes
angulares, que indica que queremos llamar al método `baby_name` del trait
`Animal` tal como está implementado en `Dog`, diciendo que queremos tratar el
tipo `Dog` como un `Animal` para esta llamada a función. Este código ahora
imprimirá lo que queremos:

```console
{{#include ../listings/ch20-advanced-features/listing-20-22/output.txt}}
```

En general, la sintaxis totalmente cualificada se define así:

```rust,ignore
<Type as Trait>::function(receiver_if_method, next_arg, ...);
```

Para las funciones asociadas que no son métodos, no habría un `receiver`: solo
habría la lista de los otros argumentos. Podrías usar la sintaxis totalmente
cualificada en todos los lugares donde llames a funciones o métodos. Sin
embargo, se te permite omitir cualquier parte de esta sintaxis que Rust pueda
deducir a partir de otra información del programa. Solo necesitas usar esta
sintaxis más verbosa en los casos en que haya varias implementaciones con el
mismo nombre y Rust necesite ayuda para identificar qué implementación quieres
llamar.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-supertraits-to-require-one-traits-functionality-within-another-trait"></a>

### Usar supertraits {#using-supertraits}

A veces podrías escribir una definición de trait que dependa de otro trait: para
que un tipo implemente el primer trait, quieres exigir que ese tipo también
implemente el segundo trait. Harías esto para que tu definición de trait pueda
usar los elementos asociados del segundo trait. El trait del que depende tu
definición de trait se denomina _supertrait_ de tu trait.

Por ejemplo, supongamos que queremos crear un trait `OutlinePrint` con un método
`outline_print` que imprima un valor dado con un formato que lo enmarque en
asteriscos. Es decir, dada una estructura `Point` que implementa el trait
`Display` de la biblioteca estándar para dar como resultado `(x, y)`, cuando
llamamos a `outline_print` en una instancia de `Point` que tiene `1` para `x` y
`3` para `y`, debería imprimir lo siguiente:

```text
**********
*        *
* (1, 3) *
*        *
**********
```

En la implementación del método `outline_print`, queremos usar la funcionalidad
del trait `Display`. Por lo tanto, necesitamos especificar que el trait
`OutlinePrint` solo funcionará con tipos que también implementen `Display` y
proporcionen la funcionalidad que `OutlinePrint` necesita. Podemos hacerlo en la
definición del trait especificando `OutlinePrint: Display`. Esta técnica es
similar a añadir una restricción de trait al trait. El listado 20-23 muestra una
implementación del trait `OutlinePrint`.

<Listing number="20-23" file-name="src/main.rs" caption="Implementar el trait `OutlinePrint`, que requiere la funcionalidad de `Display`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-23/src/main.rs:here}}
```

</Listing>

Como hemos especificado que `OutlinePrint` requiere el trait `Display`, podemos
usar la función `to_string` que se implementa automáticamente para cualquier
tipo que implemente `Display`. Si intentáramos usar `to_string` sin añadir dos
puntos y especificar el trait `Display` después del nombre del trait,
obtendríamos un error que dice que no se encontró ningún método llamado
`to_string` para el tipo `&Self` en el ámbito actual.

Veamos qué sucede cuando intentamos implementar `OutlinePrint` en un tipo que no
implementa `Display`, como la estructura `Point`:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/src/main.rs:here}}
```

</Listing>

Obtenemos un error que dice que `Display` es obligatorio pero no está
implementado:

```console
{{#include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/output.txt}}
```

Para solucionarlo, implementamos `Display` en `Point` y satisfacemos la
restricción que requiere `OutlinePrint`, así:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-03-impl-display-for-point/src/main.rs:here}}
```

</Listing>

Entonces, implementar el trait `OutlinePrint` en `Point` compilará
correctamente, y podremos llamar a `outline_print` en una instancia de `Point`
para mostrarla dentro de un contorno de asteriscos.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-newtype-pattern-to-implement-external-traits-on-external-types"></a>
<a id="using-the-newtype-pattern-to-implement-external-traits"></a>

### Implementar traits externos con el patrón newtype {#implementing-external-traits-with-the-newtype-pattern}

En la sección [«Implementar un trait en un tipo»][implementing-a-trait-on-a-type]<!--
ignore --> del capítulo 10, mencionamos la regla del huérfano, que establece que
solo se nos permite implementar un trait en un tipo si el trait, el tipo o ambos
son locales a nuestro crate. Es posible eludir esta restricción usando el patrón
newtype, que consiste en crear un nuevo tipo en una estructura de tupla. (Vimos
las estructuras de tupla en la sección [«Crear tipos diferentes con estructuras
de tupla»][tuple-structs]<!-- ignore --> del capítulo 5.) La estructura de tupla
tendrá un campo y será una envoltura fina alrededor del tipo para el que
queremos implementar un trait. Entonces, el tipo envoltorio es local a nuestro
crate, y podemos implementar el trait en el envoltorio. _Newtype_ es un término
que proviene del lenguaje de programación Haskell. No hay penalización de
rendimiento en tiempo de ejecución por usar este patrón, y el tipo envoltorio se
elimina en tiempo de compilación.

Como ejemplo, supongamos que queremos implementar `Display` en `Vec<T>`, lo que
la regla del huérfano nos impide hacer directamente porque el trait `Display` y
el tipo `Vec<T>` están definidos fuera de nuestro crate. Podemos crear una
estructura `Wrapper` que contenga una instancia de `Vec<T>`; luego, podemos
implementar `Display` en `Wrapper` y usar el valor `Vec<T>`, como se muestra en
el listado 20-24.

<Listing number="20-24" file-name="src/main.rs" caption="Crear un tipo `Wrapper` alrededor de `Vec<String>` para implementar `Display`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-24/src/main.rs}}
```

</Listing>

La implementación de `Display` usa `self.0` para acceder al `Vec<T>` interno
porque `Wrapper` es una estructura de tupla y `Vec<T>` es el elemento en el
índice 0 de la tupla. Después, podemos usar la funcionalidad del trait `Display`
en `Wrapper`.

La desventaja de usar esta técnica es que `Wrapper` es un tipo nuevo, por lo que
no tiene los métodos del valor que contiene. Tendríamos que implementar todos
los métodos de `Vec<T>` directamente en `Wrapper` de modo que los métodos
deleguen en `self.0`, lo que nos permitiría tratar `Wrapper` exactamente como un
`Vec<T>`. Si quisiéramos que el nuevo tipo tuviera todos los métodos que tiene
el tipo interno, implementar el trait `Deref` en `Wrapper` para devolver el tipo
interno sería una solución (analizamos la implementación del trait `Deref` en la
sección [«Tratar los punteros inteligentes como referencias
normales»][smart-pointer-deref]<!-- ignore --> del capítulo 15). Si no
quisiéramos que el tipo `Wrapper` tuviera todos los métodos del tipo interno
—por ejemplo, para restringir el comportamiento del tipo `Wrapper`—, tendríamos
que implementar manualmente solo los métodos que queremos.

Este patrón newtype también es útil incluso cuando no hay traits involucrados.
Cambiemos de enfoque y veamos algunas formas avanzadas de interactuar con el
sistema de tipos de Rust.

[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
[implementing-a-trait-on-a-type]: ch10-02-traits.html#implementing-a-trait-on-a-type
[traits]: ch10-02-traits.html
[smart-pointer-deref]: ch15-02-deref.html#treating-smart-pointers-like-regular-references
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
