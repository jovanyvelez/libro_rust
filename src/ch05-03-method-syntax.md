## Métodos {#methods}

Los métodos son similares a las funciones: los declaramos con la palabra clave
`fn` y un nombre, pueden tener parámetros y un valor de retorno, y contienen
código que se ejecuta cuando se llama al método desde algún otro lugar. A
diferencia de las funciones, los métodos se definen en el contexto de una
estructura (o de una enumeración o un objeto trait, que veremos en el [capítulo
6][enums]<!-- ignore --> y el [capítulo 18][trait-objects]<!-- ignore -->,
respectivamente), y su primer parámetro siempre es `self`, que representa la
instancia de la estructura sobre la que se llama al método.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-methods"></a>

### Sintaxis de métodos {#method-syntax}

Cambiemos la función `area`, que tiene una instancia de `Rectangle` como
parámetro, y en su lugar creemos un método `area` definido en la estructura
`Rectangle`, como se muestra en el listado 5-13.

<Listing number="5-13" file-name="src/main.rs" caption="Definir un método `area` en la estructura `Rectangle`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-13/src/main.rs}}
```

</Listing>

Para definir la función en el contexto de `Rectangle`, iniciamos un bloque `impl`
(implementación) para `Rectangle`. Todo lo que hay dentro de este bloque `impl`
estará asociado al tipo `Rectangle`. Después, movemos la función `area` dentro de
las llaves del `impl` y cambiamos el primer parámetro (y, en este caso, el único)
por `self` en la firma y en todo el cuerpo. En `main`, donde llamábamos a la
función `area` y pasábamos `rect1` como argumento, podemos usar en su lugar la
_sintaxis de métodos_ (*method syntax*) para llamar al método `area` en nuestra
instancia de `Rectangle`. La sintaxis de métodos va después de una instancia:
añadimos un punto seguido del nombre del método, paréntesis y los argumentos que
correspondan.

En la firma de `area`, usamos `&self` en lugar de `rectangle: &Rectangle`. En
realidad, `&self` es una forma abreviada de `self: &Self`. Dentro de un bloque
`impl`, el tipo `Self` es un alias del tipo al que corresponde el bloque `impl`.
Los métodos deben tener como primer parámetro un parámetro llamado `self` de tipo
`Self`, así que Rust te permite abreviarlo escribiendo solo el nombre `self` en
la posición del primer parámetro. Ten en cuenta que aún necesitamos usar `&`
delante de la abreviatura `self` para indicar que este método toma prestada la
instancia `Self`, igual que hicimos en `rectangle: &Rectangle`. Los métodos pueden
tomar la propiedad de `self`, tomar prestado `self` de forma inmutable, como hemos
hecho aquí, o tomar prestado `self` de forma mutable, igual que pueden hacer con
cualquier otro parámetro.

Elegimos `&self` aquí por la misma razón por la que usamos `&Rectangle` en la
versión con función: no queremos tomar la propiedad y solo queremos leer los
datos de la estructura, no escribir en ellos. Si quisiéramos cambiar la instancia
sobre la que hemos llamado al método como parte de lo que hace el método,
usaríamos `&mut self` como primer parámetro. Es poco frecuente tener un método
que tome la propiedad de la instancia usando solo `self` como primer parámetro;
esta técnica se suele usar cuando el método transforma `self` en otra cosa y
quieres impedir que quien llama use la instancia original después de la
transformación.

La razón principal para usar métodos en lugar de funciones, además de proporcionar
la sintaxis de métodos y no tener que repetir el tipo de `self` en la firma de cada
método, es la organización. Hemos reunido todo lo que podemos hacer con una
instancia de un tipo en un solo bloque `impl`, en lugar de obligar a quienes usen
nuestro código en el futuro a buscar las capacidades de `Rectangle` en distintos
lugares de la biblioteca que proporcionamos.

Ten en cuenta que podemos dar a un método el mismo nombre que uno de los campos de
la estructura. Por ejemplo, podemos definir un método en `Rectangle` que también
se llame `width`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-06-method-field-interaction/src/main.rs:here}}
```

</Listing>

Aquí hemos decidido hacer que el método `width` devuelva `true` si el valor del
campo `width` de la instancia es mayor que `0`, y `false` si el valor es `0`:
podemos usar un campo dentro de un método con el mismo nombre para cualquier
propósito. En `main`, cuando escribimos paréntesis después de `rect1.width`, Rust
sabe que nos referimos al método `width`. Cuando no usamos paréntesis, Rust sabe
que nos referimos al campo `width`.

A menudo, aunque no siempre, cuando damos a un método el mismo nombre que un campo
queremos que solo devuelva el valor del campo y no haga nada más. Estos métodos se
llaman _getters_ (métodos de acceso), y Rust no los implementa automáticamente para
los campos de las estructuras como hacen otros lenguajes. Los _getters_ son útiles
porque puedes hacer que el campo sea privado pero el método público, y así
habilitar el acceso de solo lectura a ese campo como parte de la API pública del
tipo. Hablaremos de qué son lo público y lo privado, y de cómo designar un campo o
método como público o privado, en el [capítulo 7][public]<!-- ignore -->.

> ### ¿Dónde está el operador `->`? {#wheres-the---operator}
>
> En C y C++, se usan dos operadores distintos para llamar a métodos: usas `.` si
> llamas a un método directamente sobre el objeto, y `->` si llamas al método
> sobre un puntero al objeto y necesitas desreferenciar el puntero primero. En
> otras palabras, si `object` es un puntero, `object->something()` es similar a
> `(*object).something()`.
>
> Rust no tiene un equivalente al operador `->`; en su lugar, tiene una
> característica llamada _referenciación y desreferenciación automáticas_
> (*automatic referencing and dereferencing*). Llamar a métodos es uno de los
> pocos lugares de Rust con este comportamiento.
>
> Funciona así: cuando llamas a un método con `object.something()`, Rust añade
> automáticamente `&`, `&mut` o `*` para que `object` coincida con la firma del
> método. En otras palabras, lo siguiente es equivalente:
>
> <!-- CAN'T EXTRACT SEE BUG https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust
> # #[derive(Debug,Copy,Clone)]
> # struct Point {
> #     x: f64,
> #     y: f64,
> # }
> #
> # impl Point {
> #    fn distance(&self, other: &Point) -> f64 {
> #        let x_squared = f64::powi(other.x - self.x, 2);
> #        let y_squared = f64::powi(other.y - self.y, 2);
> #
> #        f64::sqrt(x_squared + y_squared)
> #    }
> # }
> # let p1 = Point { x: 0.0, y: 0.0 };
> # let p2 = Point { x: 5.0, y: 6.5 };
> p1.distance(&p2);
> (&p1).distance(&p2);
> ```
>
> La primera opción se ve mucho más limpia. Este comportamiento de referenciación
> automática funciona porque los métodos tienen un receptor claro: el tipo de
> `self`. Dado el receptor y el nombre de un método, Rust puede determinar sin
> ambigüedad si el método está leyendo (`&self`), mutando (`&mut self`) o
> consumiendo (`self`). Que Rust haga implícito el préstamo para los receptores de
> métodos contribuye en gran medida a que la propiedad resulte ergonómica en la
> práctica.

### Métodos con más parámetros {#methods-with-more-parameters}

Practiquemos el uso de métodos implementando un segundo método en la estructura
`Rectangle`. Esta vez queremos que una instancia de `Rectangle` reciba otra
instancia de `Rectangle` y devuelva `true` si el segundo `Rectangle` cabe
completamente dentro de `self` (el primer `Rectangle`); en caso contrario, debe
devolver `false`. Es decir, una vez definido el método `can_hold`, queremos poder
escribir el programa que se muestra en el listado 5-14.

<Listing number="5-14" file-name="src/main.rs" caption="Usar el método `can_hold`, que aún no está escrito">

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-14/src/main.rs}}
```

</Listing>

La salida esperada sería la siguiente, porque ambas dimensiones de `rect2` son
menores que las dimensiones de `rect1`, pero `rect3` es más ancho que `rect1`:

```text
Can rect1 hold rect2? true
Can rect1 hold rect3? false
```

Sabemos que queremos definir un método, así que estará dentro del bloque
`impl Rectangle`. El nombre del método será `can_hold` y recibirá como parámetro un
préstamo inmutable de otro `Rectangle`. Podemos deducir cuál será el tipo del
parámetro mirando el código que llama al método: `rect1.can_hold(&rect2)` pasa
`&rect2`, que es un préstamo inmutable de `rect2`, una instancia de `Rectangle`.
Esto tiene sentido porque solo necesitamos leer `rect2` (no escribir, lo que
requeriría un préstamo mutable), y queremos que `main` conserve la propiedad de
`rect2` para poder usarla de nuevo después de llamar al método `can_hold`. El
valor de retorno de `can_hold` será un booleano, y la implementación comprobará
si la anchura y la altura de `self` son mayores, respectivamente, que la anchura y
la altura del otro `Rectangle`. Añadamos el nuevo método `can_hold` al bloque
`impl` del listado 5-13, como se muestra en el listado 5-15.

<Listing number="5-15" file-name="src/main.rs" caption="Implementar el método `can_hold` en `Rectangle`, que recibe otra instancia de `Rectangle` como parámetro">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-15/src/main.rs:here}}
```

</Listing>

Cuando ejecutemos este código con la función `main` del listado 5-14,
obtendremos la salida deseada. Los métodos pueden recibir varios parámetros, que
añadimos a la firma después del parámetro `self`, y esos parámetros funcionan
igual que los parámetros de las funciones.

### Funciones asociadas {#associated-functions}

Todas las funciones definidas dentro de un bloque `impl` se llaman _funciones
asociadas_ porque están asociadas al tipo que aparece después de `impl`. Podemos
definir funciones asociadas que no tengan `self` como primer parámetro (y que,
por tanto, no sean métodos) porque no necesitan una instancia del tipo para
funcionar. Ya hemos usado una función de este tipo: la función `String::from`,
definida en el tipo `String`.

Las funciones asociadas que no son métodos se usan a menudo como constructores
que devuelven una instancia nueva de la estructura. Suelen llamarse `new`, pero
`new` no es un nombre especial ni está integrado en el lenguaje. Por ejemplo,
podríamos proporcionar una función asociada llamada `square` que tuviera un
parámetro de dimensión y lo usara tanto como anchura como altura, lo que
facilitaría crear un `Rectangle` cuadrado en lugar de tener que especificar el
mismo valor dos veces:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-03-associated-functions/src/main.rs:here}}
```

Las palabras clave `Self` del tipo de retorno y del cuerpo de la función son alias
del tipo que aparece después de la palabra clave `impl`, que en este caso es
`Rectangle`.

Para llamar a esta función asociada, usamos la sintaxis `::` con el nombre de la
estructura; `let sq = Rectangle::square(3);` es un ejemplo. Esta función está en
el espacio de nombres de la estructura: la sintaxis `::` se usa tanto para las
funciones asociadas como para los espacios de nombres creados por módulos.
Hablaremos de los módulos en el [capítulo 7][modules]<!-- ignore -->.

### Varios bloques `impl` {#multiple-impl-blocks}

Cada estructura puede tener varios bloques `impl`. Por ejemplo, el listado 5-15 es
equivalente al código que se muestra en el listado 5-16, que tiene cada método en
su propio bloque `impl`.

<Listing number="5-16" caption="Reescribir el listado 5-15 usando varios bloques `impl`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-16/src/main.rs:here}}
```

</Listing>

Aquí no hay motivo para separar estos métodos en varios bloques `impl`, pero es
una sintaxis válida. Veremos un caso en el que varios bloques `impl` resultan
útiles en el capítulo 10, donde hablamos de tipos genéricos y traits.

## Resumen {#summary}

Las estructuras te permiten crear tipos personalizados que tienen sentido para tu
dominio. Al usar estructuras, puedes mantener conectadas entre sí las piezas de
datos relacionadas y nombrar cada pieza para que tu código sea claro. En los
bloques `impl`, puedes definir funciones asociadas a tu tipo, y los métodos son un
tipo de función asociada que te permite especificar el comportamiento de las
instancias de tus estructuras.

Pero las estructuras no son la única forma de crear tipos personalizados:
pasemos a la característica de enumeraciones de Rust para añadir otra herramienta
a tu caja de herramientas.

[enums]: ch06-00-enums.html
[trait-objects]: ch18-02-trait-objects.md
[public]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#exposing-paths-with-the-pub-keyword
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
