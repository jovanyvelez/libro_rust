## Definir e instanciar estructuras {#defining-and-instantiating-structs}

Las estructuras son similares a las tuplas, que vimos en la sección [«El tipo de
tupla»][tuples]<!-- ignore -->, ya que ambas contienen varios valores
relacionados. Al igual que las tuplas, las partes de una estructura pueden ser de
tipos distintos. A diferencia de las tuplas, en una estructura nombras cada
pieza de datos para que quede claro qué significan los valores. Añadir estos
nombres hace que las estructuras sean más flexibles que las tuplas: no tienes
que depender del orden de los datos para especificar o acceder a los valores de
una instancia.

Para definir una estructura, escribimos la palabra clave `struct` y le damos un
nombre al conjunto. El nombre de una estructura debe describir el significado de
las piezas de datos que se agrupan. Después, entre llaves, definimos los nombres
y tipos de las piezas de datos, a las que llamamos _campos_. Por ejemplo, el
listado 5-1 muestra una estructura que almacena información sobre la cuenta de
una persona usuaria.

<Listing number="5-1" file-name="src/main.rs" caption="Definición de una estructura `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-01/src/main.rs:here}}
```

</Listing>

Para usar una estructura después de definirla, creamos una _instancia_ de esa
estructura especificando valores concretos para cada campo. Creamos una
instancia indicando el nombre de la estructura y añadiendo entre llaves pares
_`key: value`_, donde las claves son los nombres de los campos y los valores
son los datos que queremos almacenar en ellos. No es necesario especificar los
campos en el mismo orden en que los declaramos en la estructura. En otras
palabras, la definición de la estructura es como una plantilla general del tipo,
y las instancias rellenan esa plantilla con datos concretos para crear valores
del tipo. Por ejemplo, podemos declarar un usuario concreto como se muestra en
el listado 5-2.

<Listing number="5-2" file-name="src/main.rs" caption="Crear una instancia de la estructura `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-02/src/main.rs:here}}
```

</Listing>

Para obtener un valor concreto de una estructura, usamos la notación de punto.
Por ejemplo, para acceder a la dirección de correo electrónico de este usuario,
usamos `user1.email`. Si la instancia es mutable, podemos cambiar un valor usando
la notación de punto y asignando al campo correspondiente. El listado 5-3
muestra cómo cambiar el valor del campo `email` de una instancia mutable de
`User`.

<Listing number="5-3" file-name="src/main.rs" caption="Cambiar el valor del campo `email` de una instancia de `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-03/src/main.rs:here}}
```

</Listing>

Ten en cuenta que la instancia completa debe ser mutable; Rust no permite marcar
como mutables solo algunos campos. Como ocurre con cualquier expresión, podemos
construir una instancia nueva de la estructura como última expresión del cuerpo
de la función para devolverla implícitamente.

El listado 5-4 muestra una función `build_user` que devuelve una instancia de
`User` con el correo electrónico y el nombre de usuario proporcionados. El campo
`active` recibe el valor `true`, y `sign_in_count` recibe el valor `1`.

<Listing number="5-4" file-name="src/main.rs" caption="Una función `build_user` que recibe un correo electrónico y un nombre de usuario y devuelve una instancia de `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-04/src/main.rs:here}}
```

</Listing>

Tiene sentido dar a los parámetros de la función los mismos nombres que los
campos de la estructura, pero tener que repetir los nombres de los campos y las
variables `email` y `username` resulta algo tedioso. Si la estructura tuviera
más campos, repetir cada nombre sería aún más molesto. ¡Por suerte, existe una
abreviatura muy cómoda!

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-field-init-shorthand-when-variables-and-fields-have-the-same-name"></a>

### Uso de la sintaxis abreviada de inicialización de campos {#using-the-field-init-shorthand}

Como los nombres de los parámetros y los nombres de los campos de la estructura
son exactamente iguales en el listado 5-4, podemos usar la sintaxis abreviada de
inicialización de campos (*field init shorthand*) para reescribir `build_user` de
modo que se comporte exactamente igual pero sin repetir `username` y `email`,
como se muestra en el listado 5-5.

<Listing number="5-5" file-name="src/main.rs" caption="Una función `build_user` que usa la sintaxis abreviada de inicialización de campos porque los parámetros `username` y `email` tienen el mismo nombre que los campos de la estructura">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-05/src/main.rs:here}}
```

</Listing>

Aquí estamos creando una instancia nueva de la estructura `User`, que tiene un
campo llamado `email`. Queremos asignar al campo `email` el valor del parámetro
`email` de la función `build_user`. Como el campo `email` y el parámetro `email`
tienen el mismo nombre, solo tenemos que escribir `email` en lugar de
`email: email`.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-instances-from-other-instances-with-struct-update-syntax"></a>

### Crear instancias con la sintaxis de actualización de estructuras {#creating-instances-with-struct-update-syntax}

A menudo resulta útil crear una instancia nueva de una estructura que incluya la
mayoría de los valores de otra instancia del mismo tipo, pero que cambie algunos
de ellos. Puedes hacerlo con la sintaxis de actualización de estructuras (*struct
update syntax*).

Primero, en el listado 5-6 mostramos cómo crear una instancia nueva de `User` en
`user2` de la forma habitual, sin la sintaxis de actualización. Asignamos un
valor nuevo a `email`, pero por lo demás usamos los mismos valores de `user1`
que creamos en el listado 5-2.

<Listing number="5-6" file-name="src/main.rs" caption="Crear una instancia nueva de `User` usando todos los valores de `user1` menos uno">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-06/src/main.rs:here}}
```

</Listing>

Con la sintaxis de actualización de estructuras, podemos lograr el mismo efecto
con menos código, como se muestra en el listado 5-7. La sintaxis `..` indica que
los campos restantes que no se hayan establecido explícitamente deben tener el
mismo valor que los campos de la instancia proporcionada.

<Listing number="5-7" file-name="src/main.rs" caption="Usar la sintaxis de actualización de estructuras para asignar un valor nuevo a `email` en una instancia de `User` y usar el resto de los valores de `user1`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-07/src/main.rs:here}}
```

</Listing>

El código del listado 5-7 también crea una instancia en `user2` que tiene un
valor distinto para `email`, pero los mismos valores que `user1` para los campos
`username`, `active` y `sign_in_count`. `..user1` debe ir al final para indicar
que los campos restantes deben tomar sus valores de los campos correspondientes
de `user1`; sin embargo, podemos especificar valores para tantos campos como
queramos, en cualquier orden, independientemente del orden de los campos en la
definición de la estructura.

Ten en cuenta que la sintaxis de actualización de estructuras usa `=` como una
asignación; esto se debe a que mueve los datos, justo como vimos en la sección
[«Interacción entre variables y datos: movimiento»][move]<!-- ignore -->. En este
ejemplo, ya no podemos usar `user1` después de crear `user2`, porque el `String`
del campo `username` de `user1` se movió a `user2`. Si hubiéramos dado a `user2`
valores `String` nuevos tanto para `email` como para `username`, y por lo tanto
solo hubiéramos usado los valores `active` y `sign_in_count` de `user1`,
entonces `user1` seguiría siendo válida después de crear `user2`. Tanto `active`
como `sign_in_count` son tipos que implementan el trait `Copy`, así que se
aplicaría el comportamiento que comentamos en la sección [«Datos solo en la
pila: Copy»][copy]<!-- ignore -->. En este ejemplo también podemos seguir
usando `user1.email`, porque su valor no se movió fuera de `user1`.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-tuple-structs-without-named-fields-to-create-different-types"></a>

### Crear tipos diferentes con estructuras de tupla {#creating-different-types-with-tuple-structs}

Rust también admite estructuras que se parecen a las tuplas, llamadas
_estructuras de tupla_ (*tuple structs*). Las estructuras de tupla tienen el
significado adicional que aporta el nombre de la estructura, pero no tienen
nombres asociados a sus campos; solo tienen los tipos de los campos. Las
estructuras de tupla son útiles cuando quieres dar un nombre a toda la tupla y
hacer que sea un tipo distinto de otras tuplas, y cuando nombrar cada campo como
en una estructura normal resultaría verboso o redundante.

Para definir una estructura de tupla, empieza con la palabra clave `struct` y el
nombre de la estructura, seguidos de los tipos de la tupla. Por ejemplo, aquí
definimos y usamos dos estructuras de tupla llamadas `Color` y `Point`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-01-tuple-structs/src/main.rs}}
```

</Listing>

Ten en cuenta que los valores `black` y `origin` son de tipos distintos porque
son instancias de estructuras de tupla diferentes. Cada estructura que defines
es un tipo propio, aunque los campos de la estructura tengan los mismos tipos.
Por ejemplo, una función que recibe un parámetro de tipo `Color` no puede recibir
un `Point` como argumento, aunque ambos tipos estén formados por tres valores
`i32`. Por lo demás, las instancias de estructuras de tupla son similares a las
tuplas: puedes desestructurarlas en sus partes individuales y puedes usar un `.`
seguido del índice para acceder a un valor concreto. A diferencia de las tuplas,
las estructuras de tupla requieren que nombres el tipo de la estructura al
desestructurarlas. Por ejemplo, escribiríamos `let Point(x, y, z) = origin;`
para desestructurar los valores del punto `origin` en variables llamadas `x`,
`y` y `z`.

<!-- Old headings. Do not remove or links may break. -->

<a id="unit-like-structs-without-any-fields"></a>

### Definir estructuras unitarias {#defining-unit-like-structs}

¡También puedes definir estructuras que no tienen ningún campo! Se llaman
_estructuras unitarias_ (*unit-like structs*) porque se comportan de forma
similar a `()`, el tipo unitario que mencionamos en la sección [«El tipo de
tupla»][tuples]<!-- ignore -->. Las estructuras unitarias pueden ser útiles
cuando necesitas implementar un trait en algún tipo pero no tienes datos que
quieras almacenar en el propio tipo. Hablaremos de los traits en el capítulo 10.
Aquí tienes un ejemplo de declaración e instanciación de una estructura unitaria
llamada `AlwaysEqual`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-04-unit-like-structs/src/main.rs}}
```

</Listing>

Para definir `AlwaysEqual`, usamos la palabra clave `struct`, el nombre que
queramos y después un punto y coma. ¡No hacen falta llaves ni paréntesis!
Después, podemos obtener una instancia de `AlwaysEqual` en la variable `subject`
de forma similar: usando el nombre que definimos, sin llaves ni paréntesis.
Imagina que más adelante implementamos un comportamiento para este tipo de modo
que toda instancia de `AlwaysEqual` sea siempre igual a cualquier instancia de
cualquier otro tipo, quizá para tener un resultado conocido con fines de prueba.
¡No necesitaríamos ningún dato para implementar ese comportamiento! En el
capítulo 10 verás cómo definir traits e implementarlos en cualquier tipo,
incluidas las estructuras unitarias.

> ### Propiedad de los datos de una estructura {#ownership-of-struct-data}
>
> En la definición de la estructura `User` del listado 5-1, usamos el tipo
> `String` con propiedad en lugar del tipo slice de cadena `&str`. Esta es una
> decisión deliberada, porque queremos que cada instancia de esta estructura sea
> propietaria de todos sus datos y que esos datos sean válidos mientras la
> estructura completa sea válida.
>
> También es posible que las estructuras almacenen referencias a datos que son
> propiedad de otra cosa, pero para hacerlo se necesitan _tiempos de vida_
> (*lifetimes*), una característica de Rust que veremos en el capítulo 10. Los
> tiempos de vida garantizan que los datos a los que hace referencia una
> estructura sean válidos mientras la estructura sea válida. Supongamos que
> intentas almacenar una referencia en una estructura sin especificar tiempos de
> vida, como en el siguiente ejemplo de *src/main.rs*; esto no funcionará:
>
> <Listing file-name="src/main.rs">
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore,does_not_compile
> struct User {
>     active: bool,
>     username: &str,
>     email: &str,
>     sign_in_count: u64,
> }
>
> fn main() {
>     let user1 = User {
>         active: true,
>         username: "someusername123",
>         email: "someone@example.com",
>         sign_in_count: 1,
>     };
> }
> ```
>
> </Listing>
>
> El compilador se quejará de que necesita especificadores de tiempo de vida:
>
> ```console
> $ cargo run
>    Compiling structs v0.1.0 (file:///projects/structs)
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:3:15
>   |
> 3 |     username: &str,
>   |               ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 ~     username: &'a str,
>   |
>
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:4:12
>   |
> 4 |     email: &str,
>   |            ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 |     username: &str,
> 4 ~     email: &'a str,
>   |
>
> For more information about this error, try `rustc --explain E0106`.
> error: could not compile `structs` (bin "structs") due to 2 previous errors
> ```
>
> En el capítulo 10 veremos cómo corregir estos errores para que puedas
> almacenar referencias en estructuras, pero por ahora corregiremos errores como
> estos usando tipos con propiedad, como `String`, en lugar de referencias como
> `&str`.

<!-- manual-regeneration
for the error above
after running update-rustc.sh:
pbcopy < listings/ch05-using-structs-to-structure-related-data/no-listing-02-reference-in-struct/output.txt
paste above
add `> ` before every line -->

[tuples]: ch03-02-data-types.html#the-tuple-type
[move]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move
[copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
