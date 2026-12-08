## Traer rutas al ámbito con la palabra clave `use` {#bringing-paths-into-scope-with-the-use-keyword}

Tener que escribir las rutas completas para llamar a las funciones puede
resultar incómodo y repetitivo. En el listado 7-7, tanto si elegíamos la ruta
absoluta como la relativa a la función `add_to_waitlist`, cada vez que queríamos
llamar a `add_to_waitlist` teníamos que especificar también `front_of_house` y
`hosting`. Por suerte, hay una forma de simplificar este proceso: podemos crear
un atajo a una ruta con la palabra clave `use` una vez y luego usar el nombre
más corto en el resto del ámbito.

En el listado 7-11 traemos el módulo `crate::front_of_house::hosting` al ámbito
de la función `eat_at_restaurant` para que solo tengamos que especificar
`hosting::add_to_waitlist` para llamar a la función `add_to_waitlist` en
`eat_at_restaurant`.

<Listing number="7-11" file-name="src/lib.rs" caption="Traer un módulo al ámbito con `use`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-11/src/lib.rs}}
```

</Listing>

Añadir `use` y una ruta en un ámbito es similar a crear un enlace simbólico en
el sistema de archivos. Al añadir `use crate::front_of_house::hosting` en la
raíz del crate, `hosting` pasa a ser un nombre válido en ese ámbito, como si el
módulo `hosting` se hubiera definido en la raíz del crate. Las rutas traídas al
ámbito con `use` también comprueban la privacidad, como cualquier otra ruta.

Ten en cuenta que `use` solo crea el atajo para el ámbito concreto en el que
aparece el `use`. En el listado 7-12 se traslada la función
`eat_at_restaurant` a un nuevo módulo hijo llamado `customer`, que es un ámbito
distinto del de la sentencia `use`, así que el cuerpo de la función no compilará.

<Listing number="7-12" file-name="src/lib.rs" caption="Una sentencia `use` solo se aplica en el ámbito en el que se encuentra.">

```rust,noplayground,test_harness,does_not_compile,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-12/src/lib.rs}}
```

</Listing>

El error del compilador muestra que el atajo ya no se aplica dentro del módulo
`customer`:

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-12/output.txt}}
```

¡Observa que también hay una advertencia de que `use` ya no se usa en su
ámbito! Para solucionar este problema, traslada también el `use` dentro del
módulo `customer`, o referencia el atajo del módulo padre con `super::hosting`
dentro del módulo hijo `customer`.

### Crear rutas `use` idiomáticas {#creating-idiomatic-use-paths}

En el listado 7-11, quizá te hayas preguntado por qué especificamos `use
crate::front_of_house::hosting` y luego llamamos a `hosting::add_to_waitlist`
en `eat_at_restaurant`, en lugar de especificar la ruta `use` hasta la propia
función `add_to_waitlist` para lograr el mismo resultado, como en el listado
7-13.

<Listing number="7-13" file-name="src/lib.rs" caption="Traer la función `add_to_waitlist` al ámbito con `use`, lo cual no es idiomático">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-13/src/lib.rs}}
```

</Listing>

Aunque los listados 7-11 y 7-13 logran la misma tarea, el listado 7-11 es la
forma idiomática de traer una función al ámbito con `use`. Traer el módulo
padre de la función al ámbito con `use` significa que tenemos que especificar
el módulo padre al llamar a la función. Especificar el módulo padre al llamar a
la función deja claro que la función no está definida localmente y, al mismo
tiempo, minimiza la repetición de la ruta completa. En el código del listado
7-13 no queda claro dónde está definida `add_to_waitlist`.

Por otro lado, cuando se traen estructuras, enumeraciones y otros elementos con
`use`, lo idiomático es especificar la ruta completa. El listado 7-14 muestra la
forma idiomática de traer la estructura `HashMap` de la biblioteca estándar al
ámbito de un crate binario.

<Listing number="7-14" file-name="src/main.rs" caption="Traer `HashMap` al ámbito de forma idiomática">

```rust
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-14/src/main.rs}}
```

</Listing>

No hay una razón de peso detrás de esta práctica: es simplemente la convención
que ha surgido, y la gente se ha acostumbrado a leer y escribir código Rust de
este modo.

La excepción a esta práctica es cuando traemos dos elementos con el mismo nombre
al ámbito con sentencias `use`, porque Rust no lo permite. El listado 7-15
muestra cómo traer al ámbito dos tipos `Result` que tienen el mismo nombre pero
módulos padre distintos, y cómo referirse a ellos.

<Listing number="7-15" file-name="src/lib.rs" caption="Traer dos tipos con el mismo nombre al mismo ámbito requiere usar sus módulos padre.">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-15/src/lib.rs:here}}
```

</Listing>

Como puedes ver, usar los módulos padre distingue los dos tipos `Result`. Si en
cambio especificáramos `use std::fmt::Result` y `use std::io::Result`,
tendríamos dos tipos `Result` en el mismo ámbito, y Rust no sabría a cuál nos
referimos cuando usáramos `Result`.

### Proporcionar nombres nuevos con la palabra clave `as` {#providing-new-names-with-the-as-keyword}

Hay otra solución al problema de traer dos tipos con el mismo nombre al mismo
ámbito con `use`: después de la ruta, podemos especificar `as` y un nuevo
nombre local, o _alias_, para el tipo. El listado 7-16 muestra otra forma de
escribir el código del listado 7-15 renombrando uno de los dos tipos `Result`
con `as`.

<Listing number="7-16" file-name="src/lib.rs" caption="Renombrar un tipo cuando se trae al ámbito con la palabra clave `as`">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-16/src/lib.rs:here}}
```

</Listing>

En la segunda sentencia `use`, elegimos el nuevo nombre `IoResult` para el tipo
`std::io::Result`, que no entrará en conflicto con el `Result` de `std::fmt`
que también hemos traído al ámbito. Los listados 7-15 y 7-16 se consideran
idiomáticos, ¡así que la elección es tuya!

### Reexportar nombres con `pub use` {#re-exporting-names-with-pub-use}

Cuando traemos un nombre al ámbito con la palabra clave `use`, el nombre es
privado en el ámbito en el que lo importamos. Para permitir que el código fuera
de ese ámbito se refiera a ese nombre como si se hubiera definido allí, podemos
combinar `pub` y `use`. Esta técnica se llama _reexportación_ porque traemos un
elemento al ámbito, pero también lo hacemos disponible para que otros lo traigan
al suyo.

El listado 7-17 muestra el código del listado 7-11 con el `use` del módulo raíz
cambiado a `pub use`.

<Listing number="7-17" file-name="src/lib.rs" caption="Hacer que cualquier código pueda usar un nombre desde un nuevo ámbito con `pub use`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-17/src/lib.rs}}
```

</Listing>

Antes de este cambio, el código externo tendría que llamar a la función
`add_to_waitlist` usando la ruta
`restaurant::front_of_house::hosting::add_to_waitlist()`, lo que además habría
requerido que el módulo `front_of_house` estuviera marcado como `pub`. Ahora que
este `pub use` ha reexportado el módulo `hosting` desde el módulo raíz, el
código externo puede usar en su lugar la ruta
`restaurant::hosting::add_to_waitlist()`.

La reexportación resulta útil cuando la estructura interna de tu código difiere
de cómo quienes llaman a tu código pensarían en el dominio. Por ejemplo, en esta
metáfora del restaurante, quienes dirigen el restaurante piensan en la «zona de
atención al público» y la «zona interna». Pero es probable que los clientes que
visitan un restaurante no piensen en las partes del restaurante en esos
términos. Con `pub use`, podemos escribir nuestro código con una estructura pero
exponer otra distinta. Esto hace que nuestra biblioteca esté bien organizada
tanto para quienes trabajan en ella como para quienes la llaman. Veremos otro
ejemplo de `pub use` y cómo afecta a la documentación de tu crate en
[«Exportar una API pública cómoda»][ch14-pub-use]<!-- ignore --> del capítulo
14.

### Usar paquetes externos {#using-external-packages}

En el capítulo 2 programamos un proyecto de juego de adivinanzas que usaba un
paquete externo llamado `rand` para obtener números aleatorios. Para usar `rand`
en nuestro proyecto, añadimos esta línea a _Cargo.toml_:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch02-00-guessing-game-tutorial.md
* ch14-03-cargo-workspaces.md
-->

<Listing file-name="Cargo.toml">

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:9:}}
```

</Listing>

Añadir `rand` como dependencia en _Cargo.toml_ indica a Cargo que descargue el
paquete `rand` y sus dependencias de [crates.io](https://crates.io/) y que haga
que `rand` esté disponible para nuestro proyecto.

Después, para traer las definiciones de `rand` al ámbito de nuestro paquete,
añadimos una línea `use` que comenzaba con el nombre del crate, `rand`, y
enumeramos los elementos que queríamos traer al ámbito. Recuerda que en
[«Generar un número aleatorio»][rand]<!-- ignore --> del capítulo 2 trajimos al
ámbito elementos del módulo `rand::prelude` y llamamos a la función `rand::rng`:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:ch07-04}}
```

La comunidad de Rust ha puesto muchos paquetes a disposición en
[crates.io](https://crates.io/), y incorporar cualquiera de ellos a tu paquete
implica estos mismos pasos: enumerarlos en el archivo _Cargo.toml_ de tu paquete
y usar `use` para traer al ámbito elementos de sus crates.

Ten en cuenta que la biblioteca estándar `std` también es un crate externo a
nuestro paquete. Como la biblioteca estándar se distribuye con el lenguaje Rust,
no necesitamos modificar _Cargo.toml_ para incluir `std`. Pero sí necesitamos
referirnos a ella con `use` para traer elementos de allí al ámbito de nuestro
paquete. Por ejemplo, con `HashMap` usaríamos esta línea:

```rust
use std::collections::HashMap;
```

Esta es una ruta absoluta que comienza con `std`, el nombre del crate de la
biblioteca estándar.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-nested-paths-to-clean-up-large-use-lists"></a>

### Usar rutas anidadas para simplificar las listas de `use` {#using-nested-paths-to-clean-up-use-lists}

Si usamos varios elementos definidos en el mismo crate o en el mismo módulo,
enumerar cada elemento en su propia línea puede ocupar mucho espacio vertical en
nuestros archivos. Por ejemplo, estas dos sentencias `use` que teníamos en el
juego de adivinanzas del listado 2-4 traen al ámbito elementos de `std`:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-01-use-std-unnested/src/main.rs:here}}
```

</Listing>

En su lugar, podemos usar rutas anidadas para traer los mismos elementos al
ámbito en una sola línea. Para ello, especificamos la parte común de la ruta,
seguida de dos puntos dobles, y luego llaves alrededor de una lista con las
partes de las rutas que difieren, como se muestra en el listado 7-18.

<Listing number="7-18" file-name="src/main.rs" caption="Especificar una ruta anidada para traer al ámbito varios elementos con el mismo prefijo">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-18/src/main.rs:here}}
```

</Listing>

En programas más grandes, traer muchos elementos al ámbito desde el mismo crate
o módulo usando rutas anidadas puede reducir enormemente el número de
sentencias `use` separadas que se necesitan.

Podemos usar una ruta anidada en cualquier nivel de una ruta, lo que resulta
útil al combinar dos sentencias `use` que comparten una subruta. Por ejemplo,
el listado 7-19 muestra dos sentencias `use`: una que trae `std::io` al ámbito y
otra que trae `std::io::Write` al ámbito.

<Listing number="7-19" file-name="src/lib.rs" caption="Dos sentencias `use` en las que una es una subruta de la otra">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-19/src/lib.rs}}
```

</Listing>

La parte común de estas dos rutas es `std::io`, que es la primera ruta completa.
Para fusionar estas dos rutas en una sola sentencia `use`, podemos usar `self`
en la ruta anidada, como se muestra en el listado 7-20.

<Listing number="7-20" file-name="src/lib.rs" caption="Combinar las rutas del listado 7-19 en una sola sentencia `use`">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-20/src/lib.rs}}
```

</Listing>

Esta línea trae `std::io` y `std::io::Write` al ámbito.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-glob-operator"></a>

### Importar elementos con el operador glob {#importing-items-with-the-glob-operator}

Si queremos traer al ámbito _todos_ los elementos públicos definidos en una
ruta, podemos especificar esa ruta seguida del operador glob `*`:

```rust
use std::collections::*;
```

Esta sentencia `use` trae al ámbito actual todos los elementos públicos
definidos en `std::collections`. ¡Ten cuidado al usar el operador glob! El
operador glob puede dificultar saber qué nombres están en el ámbito y dónde se
definió un nombre que usas en tu programa. Además, si la dependencia cambia sus
definiciones, lo que has importado también cambia, lo que puede provocar
errores del compilador al actualizar la dependencia si, por ejemplo, esta añade
una definición con el mismo nombre que una definición tuya en el mismo ámbito.

El operador glob se usa a menudo en las pruebas para traer todo lo que se va a
probar al módulo `tests`; hablaremos de ello en [«Cómo escribir
pruebas»][writing-tests]<!-- ignore --> del capítulo 11. El operador glob
también se usa a veces como parte del patrón *prelude* (preludio): consulta [la
documentación de la biblioteca estándar](../std/prelude/index.html#other-preludes)<!-- ignore -->
para obtener más información sobre ese patrón.

[ch14-pub-use]: ch14-02-publishing-to-crates-io.html#exporting-a-convenient-public-api
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
[writing-tests]: ch11-01-writing-tests.html#how-to-write-tests
