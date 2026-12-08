## Un programa de ejemplo con estructuras {#an-example-program-using-structs}

Para entender cuándo podríamos querer usar estructuras, vamos a escribir un
programa que calcule el área de un rectángulo. Empezaremos usando variables
individuales y después refactorizaremos el programa hasta que use estructuras.

Vamos a crear un proyecto binario nuevo con Cargo llamado _rectangles_ que reciba
la anchura y la altura de un rectángulo especificadas en píxeles y calcule el
área del rectángulo. El listado 5-8 muestra un programa corto con una forma de
hacer exactamente eso en el archivo _src/main.rs_ de nuestro proyecto.

<Listing number="5-8" file-name="src/main.rs" caption="Calcular el área de un rectángulo especificado mediante variables de anchura y altura separadas">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:all}}
```

</Listing>

Ahora, ejecuta este programa con `cargo run`:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/output.txt}}
```

Este código logra calcular el área del rectángulo llamando a la función `area`
con cada dimensión, pero podemos hacer más para que el código sea claro y
legible.

El problema de este código es evidente en la firma de `area`:

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:here}}
```

Se supone que la función `area` calcula el área de un rectángulo, pero la función
que escribimos tiene dos parámetros y no queda claro en ninguna parte del
programa que esos parámetros estén relacionados. Sería más legible y más
manejable agrupar la anchura y la altura. Ya comentamos una forma de hacerlo en
la sección [«El tipo de tupla»][the-tuple-type]<!-- ignore --> del capítulo 3:
usar tuplas.

### Refactorizar con tuplas {#refactoring-with-tuples}

El listado 5-9 muestra otra versión de nuestro programa que usa tuplas.

<Listing number="5-9" file-name="src/main.rs" caption="Especificar la anchura y la altura del rectángulo con una tupla">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-09/src/main.rs}}
```

</Listing>

En cierto sentido, este programa es mejor. Las tuplas nos permiten añadir algo de
estructura y ahora pasamos un solo argumento. Pero, por otro lado, esta versión
es menos clara: las tuplas no nombran sus elementos, así que tenemos que acceder
a las partes de la tupla por índice, lo que hace que nuestro cálculo sea menos
evidente.

Confundir la anchura con la altura no importaría para calcular el área, pero si
quisiéramos dibujar el rectángulo en la pantalla, ¡sí importaría! Tendríamos que
recordar que `width` es el índice `0` de la tupla y `height` es el índice `1`.
Esto sería aún más difícil de deducir y recordar para otra persona que usara
nuestro código. Como no hemos transmitido el significado de nuestros datos en el
código, ahora es más fácil introducir errores.

<!-- Old headings. Do not remove or links may break. -->

<a id="refactoring-with-structs-adding-more-meaning"></a>

### Refactorizar con estructuras {#refactoring-with-structs}

Usamos estructuras para añadir significado etiquetando los datos. Podemos
transformar la tupla que estamos usando en una estructura con un nombre para el
conjunto y nombres para las partes, como se muestra en el listado 5-10.

<Listing number="5-10" file-name="src/main.rs" caption="Definir una estructura `Rectangle`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-10/src/main.rs}}
```

</Listing>

Aquí hemos definido una estructura y la hemos llamado `Rectangle`. Entre llaves,
definimos los campos `width` y `height`, ambos de tipo `u32`. Después, en `main`,
creamos una instancia concreta de `Rectangle` que tiene una anchura de `30` y una
altura de `50`.

Nuestra función `area` ahora se define con un solo parámetro, al que hemos llamado
`rectangle`, cuyo tipo es un préstamo inmutable de una instancia de la estructura
`Rectangle`. Como mencionamos en el capítulo 4, queremos tomar prestada la
estructura en lugar de tomar su propiedad. De este modo, `main` conserva la
propiedad y puede seguir usando `rect1`, que es la razón por la que usamos `&` en
la firma de la función y en el lugar donde la llamamos.

La función `area` accede a los campos `width` y `height` de la instancia de
`Rectangle` (ten en cuenta que acceder a los campos de una instancia prestada de
una estructura no mueve los valores de los campos, por eso es habitual ver
préstamos de estructuras). La firma de nuestra función `area` ahora expresa
exactamente lo que queremos decir: calcular el área de `Rectangle` usando sus
campos `width` y `height`. Esto indica que la anchura y la altura están
relacionadas y da nombres descriptivos a los valores en lugar de usar los índices
`0` y `1` de la tupla. Esto supone una mejora para la claridad.

<!-- Old headings. Do not remove or links may break. -->

<a id="adding-useful-functionality-with-derived-traits"></a>

### Añadir funcionalidad con traits derivados {#adding-functionality-with-derived-traits}

Sería útil poder imprimir una instancia de `Rectangle` mientras depuramos el
programa y ver los valores de todos sus campos. El listado 5-11 intenta usar la
[macro `println!`][println]<!-- ignore --> como hemos hecho en capítulos
anteriores. Sin embargo, esto no funcionará.

<Listing number="5-11" file-name="src/main.rs" caption="Intentar imprimir una instancia de `Rectangle`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/src/main.rs}}
```

</Listing>

Al compilar este código, obtenemos un error con este mensaje principal:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:3}}
```

La macro `println!` puede hacer muchos tipos de formato y, de forma
predeterminada, las llaves indican a `println!` que use un formato conocido como
`Display`: una salida pensada para que la consuma directamente la persona
usuaria final. Los tipos primitivos que hemos visto hasta ahora implementan
`Display` de forma predeterminada porque solo hay una manera de mostrar un `1` o
cualquier otro tipo primitivo a una persona usuaria. Pero con las estructuras, la
forma en que `println!` debería formatear la salida está menos clara porque hay
más posibilidades de presentación: ¿quieres comas o no? ¿Quieres imprimir las
llaves? ¿Deberían mostrarse todos los campos? Debido a esta ambigüedad, Rust no
intenta adivinar lo que queremos, y las estructuras no tienen una implementación
de `Display` proporcionada para usar con `println!` y el marcador de posición
`{}`.

Si seguimos leyendo los errores, encontraremos esta nota útil:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:9:10}}
```

¡Probémoslo! La llamada a la macro `println!` ahora tendrá este aspecto:
`println!("rect1 is {rect1:?}");`. Poner el especificador `:?` dentro de las
llaves indica a `println!` que queremos usar un formato de salida llamado
`Debug`. El trait `Debug` nos permite imprimir nuestra estructura de una forma
útil para quienes desarrollan el software, de modo que podamos ver su valor
mientras depuramos el código.

Compila el código con este cambio. ¡Vaya! Seguimos obteniendo un error:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:3}}
```

Pero, de nuevo, el compilador nos da una nota útil:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:9:10}}
```

Rust _sí_ incluye funcionalidad para imprimir información de depuración, pero
tenemos que optar explícitamente por ella para que esté disponible para nuestra
estructura. Para ello, añadimos el atributo externo `#[derive(Debug)]` justo
antes de la definición de la estructura, como se muestra en el listado 5-12.

<Listing number="5-12" file-name="src/main.rs" caption="Añadir el atributo para derivar el trait `Debug` e imprimir la instancia de `Rectangle` usando el formato de depuración">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/src/main.rs}}
```

</Listing>

Ahora, cuando ejecutemos el programa, no obtendremos errores y veremos la
siguiente salida:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/output.txt}}
```

¡Bien! No es la salida más bonita, pero muestra los valores de todos los campos
de esta instancia, lo que sin duda ayudaría durante la depuración. Cuando tenemos
estructuras más grandes, resulta útil disponer de una salida un poco más fácil
de leer; en esos casos, podemos usar `{:#?}` en lugar de `{:?}` en la cadena de
`println!`. En este ejemplo, usar el estilo `{:#?}` producirá la siguiente
salida:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-02-pretty-debug/output.txt}}
```

Otra forma de imprimir un valor usando el formato `Debug` es utilizar la
[macro `dbg!`][dbg]<!-- ignore -->, que toma la propiedad de una expresión (a
diferencia de `println!`, que toma una referencia), imprime el archivo y el
número de línea donde aparece esa llamada a la macro `dbg!` en tu código junto
con el valor resultante de esa expresión, y devuelve la propiedad del valor.

> Nota: Llamar a la macro `dbg!` imprime en el flujo de error estándar de la
> consola (`stderr`), a diferencia de `println!`, que imprime en el flujo de
> salida estándar de la consola (`stdout`). Hablaremos más sobre `stderr` y
> `stdout` en la sección [«Redirigir los errores al error
> estándar» del capítulo 12][err]<!-- ignore -->.

Aquí tienes un ejemplo en el que nos interesa el valor que se asigna al campo
`width`, así como el valor de toda la estructura en `rect1`:

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/src/main.rs}}
```

Podemos poner `dbg!` alrededor de la expresión `30 * scale` y, como `dbg!`
devuelve la propiedad del valor de la expresión, el campo `width` recibirá el
mismo valor que si no tuviéramos la llamada a `dbg!` allí. No queremos que `dbg!`
tome la propiedad de `rect1`, así que usamos una referencia a `rect1` en la
siguiente llamada. La salida de este ejemplo tiene este aspecto:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/output.txt}}
```

Podemos ver que la primera parte de la salida proviene de la línea 10 de
_src/main.rs_, donde estamos depurando la expresión `30 * scale`, y su valor
resultante es `60` (el formato `Debug` implementado para los enteros consiste en
imprimir solo su valor). La llamada a `dbg!` de la línea 14 de _src/main.rs_
muestra el valor de `&rect1`, que es la estructura `Rectangle`. Esta salida usa
el formato `Debug` legible del tipo `Rectangle`. ¡La macro `dbg!` puede resultar
muy útil cuando intentas averiguar qué está haciendo tu código!

Además del trait `Debug`, Rust proporciona varios traits que podemos usar con el
atributo `derive` y que pueden añadir comportamiento útil a nuestros tipos
personalizados. Esos traits y sus comportamientos se enumeran en el [apéndice
C][app-c]<!-- ignore -->. Veremos cómo implementar estos traits con
comportamiento personalizado, así como cómo crear tus propios traits, en el
capítulo 10. También hay muchos atributos además de `derive`; para obtener más
información, consulta [la sección «Atributos» de la referencia de
Rust][attributes].

Nuestra función `area` es muy específica: solo calcula el área de rectángulos.
Sería útil vincular este comportamiento más estrechamente con nuestra estructura
`Rectangle`, porque no funcionará con ningún otro tipo. Veamos cómo podemos
seguir refactorizando este código convirtiendo la función `area` en un método
`area` definido en nuestro tipo `Rectangle`.

[the-tuple-type]: ch03-02-data-types.html#the-tuple-type
[app-c]: appendix-03-derivable-traits.md
[println]: ../std/macro.println.html
[dbg]: ../std/macro.dbg.html
[err]: ch12-06-writing-to-stderr-instead-of-stdout.html
[attributes]: ../reference/attributes.html
