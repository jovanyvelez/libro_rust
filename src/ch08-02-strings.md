## Almacenar texto codificado en UTF-8 con cadenas de texto {#storing-utf-8-encoded-text-with-strings}

Hablamos de las cadenas de texto en el capítulo 4, pero ahora las veremos con
más profundidad. A los nuevos Rustaceans les suele resultar difícil entender las
cadenas de texto por la combinación de tres razones: la propensión de Rust a
exponer posibles errores, el hecho de que las cadenas de texto son una
estructura de datos más complicada de lo que muchos programadores reconocen y
UTF-8. Estos factores se combinan de una forma que puede parecer difícil cuando
vienes de otros lenguajes de programación.

Analizamos las cadenas de texto en el contexto de las colecciones porque se
implementan como una colección de bytes, más algunos métodos que proporcionan
funcionalidad útil cuando esos bytes se interpretan como texto. En esta sección,
hablaremos de las operaciones sobre `String` que tiene cualquier tipo de
colección, como crear, actualizar y leer. También analizaremos en qué se
diferencia `String` de las demás colecciones; en concreto, cómo la indexación de
un `String` se complica por las diferencias entre cómo las personas y las
computadoras interpretan los datos de un `String`.

<!-- Old headings. Do not remove or links may break. -->

<a id="what-is-a-string"></a>

### Definir cadenas de texto {#defining-strings}

Primero definiremos qué entendemos por el término _cadena de texto_. Rust solo
tiene un tipo de cadena de texto en el núcleo del lenguaje: el slice de cadena
`str`, que normalmente se ve en su forma prestada, `&str`. En el capítulo
4 hablamos de los slices de cadena, que son referencias a datos de cadena
codificados en UTF-8 almacenados en otro lugar. Los literales de cadena, por
ejemplo, se almacenan en el binario del programa y, por lo tanto, son slices de
cadena.

El tipo `String`, que proporciona la biblioteca estándar de Rust en lugar de
estar codificado en el núcleo del lenguaje, es un tipo de cadena de texto
codificado en UTF-8, mutable, con propiedad y que puede crecer. Cuando los
Rustaceans se refieren a las «cadenas de texto» en Rust, pueden estar
refiriéndose al tipo `String` o al tipo slice de cadena `&str`, no solo a uno de
ellos. Aunque esta sección trata en gran medida de `String`, ambos tipos se usan
mucho en la biblioteca estándar de Rust, y tanto `String` como los slices de
cadena están codificados en UTF-8.

### Crear una nueva cadena de texto {#creating-a-new-string}

Muchas de las operaciones disponibles con `Vec<T>` también lo están con
`String`, porque `String` se implementa en realidad como un envoltorio alrededor
de un vector de bytes con algunas garantías, restricciones y capacidades
adicionales. Un ejemplo de función que funciona igual con `Vec<T>`
y `String` es la función `new` para crear una instancia, que se muestra en el
listado 8-11.

<Listing number="8-11" caption="Crear un `String` nuevo y vacío">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-11/src/main.rs:here}}
```

</Listing>

Esta línea crea una cadena de texto nueva y vacía llamada `s`, en la que luego
podemos cargar datos. A menudo tendremos algunos datos iniciales con los que
queremos empezar la cadena. Para eso usamos el método `to_string`, que está
disponible en cualquier tipo que implemente el trait `Display`, como ocurre con
los literales de cadena. El listado 8-12 muestra dos ejemplos.

<Listing number="8-12" caption="Usar el método `to_string` para crear un `String` a partir de un literal de cadena">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-12/src/main.rs:here}}
```

</Listing>

Este código crea una cadena de texto que contiene `initial contents`.

También podemos usar la función `String::from` para crear un `String` a partir
de un literal de cadena. El código del listado 8-13 es equivalente al del
listado 8-12, que usa `to_string`.

<Listing number="8-13" caption="Usar la función `String::from` para crear un `String` a partir de un literal de cadena">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-13/src/main.rs:here}}
```

</Listing>

Como las cadenas de texto se usan para tantas cosas, podemos usar muchas API
genéricas diferentes para ellas, lo que nos ofrece muchas opciones. Algunas
pueden parecer redundantes, ¡pero todas tienen su lugar! En este caso,
`String::from` y `to_string` hacen lo mismo, así que cuál elijas es una cuestión
de estilo y legibilidad.

Recuerda que las cadenas de texto están codificadas en UTF-8, así que podemos
incluir en ellas cualquier dato codificado correctamente, como se muestra en el
listado 8-14.

<Listing number="8-14" caption="Almacenar saludos en distintos idiomas en cadenas de texto">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:here}}
```

</Listing>

Todas estas son valores `String` válidos.

### Actualizar una cadena de texto {#updating-a-string}

Un `String` puede aumentar de tamaño y su contenido puede cambiar, igual que el
contenido de un `Vec<T>`, si le añades más datos. Además, puedes usar
cómodamente el operador `+` o la macro `format!` para concatenar valores
`String`.

<!-- Old headings. Do not remove or links may break. -->

<a id="appending-to-a-string-with-push_str-and-push"></a>

#### Añadir con `push_str` o `push` {#appending-with-push_str-or-push}

Podemos hacer crecer un `String` usando el método `push_str` para añadir un
slice de cadena, como se muestra en el listado 8-15.

<Listing number="8-15" caption="Añadir un slice de cadena a un `String` con el método `push_str`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-15/src/main.rs:here}}
```

</Listing>

Después de estas dos líneas, `s` contendrá `foobar`. El método `push_str` toma
un slice de cadena porque no necesariamente queremos tomar la propiedad del
parámetro. Por ejemplo, en el código del listado 8-16, queremos poder usar `s2`
después de añadir su contenido a `s1`.

<Listing number="8-16" caption="Usar un slice de cadena después de añadir su contenido a un `String`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-16/src/main.rs:here}}
```

</Listing>

Si el método `push_str` tomara la propiedad de `s2`, no podríamos imprimir su
valor en la última línea. Sin embargo, ¡este código funciona como esperamos!

El método `push` toma un solo carácter como parámetro y lo añade al `String`. El
listado 8-17 añade la letra _l_ a un `String` usando el método `push`.

<Listing number="8-17" caption="Añadir un carácter a un valor `String` usando `push`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-17/src/main.rs:here}}
```

</Listing>

Como resultado, `s` contendrá `lol`.

<!-- Old headings. Do not remove or links may break. -->

<a id="concatenation-with-the--operator-or-the-format-macro"></a>

#### Concatenar con `+` o `format!` {#concatenating-with--or-format}

A menudo querrás combinar dos cadenas de texto existentes. Una forma de hacerlo
es usar el operador `+`, como se muestra en el listado 8-18.

<Listing number="8-18" caption="Usar el operador `+` para combinar dos valores `String` en un nuevo valor `String`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-18/src/main.rs:here}}
```

</Listing>

La cadena de texto `s3` contendrá `Hello, world!`. La razón por la que `s1` deja
de ser válido después de la suma, y la razón por la que usamos una referencia a
`s2`, tiene que ver con la firma del método que se llama cuando usamos el
operador `+`. El operador `+` usa el método `add`, cuya firma es parecida a
esta:

```rust,ignore
fn add(self, s: &str) -> String {
```

En la biblioteca estándar, verás que `add` está definido usando genéricos y tipos
asociados. Aquí hemos sustituido tipos concretos, que es lo que ocurre cuando
llamamos a este método con valores `String`. Hablaremos de genéricos en el
capítulo 10. Esta firma nos da las pistas que necesitamos para entender los
aspectos complicados del operador `+`.

Primero, `s2` tiene un `&`, lo que significa que estamos añadiendo una
referencia de la segunda cadena a la primera. Esto se debe al parámetro `s` de
la función `add`: solo podemos añadir un slice de cadena a un `String`; no
podemos sumar dos valores `String`. Pero espera: el tipo de `&s2` es `&String`,
no `&str`, como se especifica en el segundo parámetro de `add`. Entonces, ¿por
qué compila el listado 8-18?

La razón por la que podemos usar `&s2` en la llamada a `add` es que el
compilador puede convertir el argumento `&String` en `&str` mediante una
coerción. Cuando llamamos al método `add`, Rust usa una coerción de
desreferenciación, que aquí convierte `&s2` en `&s2[..]`. Analizaremos la
coerción de desreferenciación con más profundidad en el capítulo 15. Como `add`
no toma la propiedad del parámetro `s`, `s2` seguirá siendo un `String` válido
después de esta operación.

Segundo, podemos ver en la firma que `add` toma la propiedad de `self` porque
`self` _no_ tiene un `&`. Esto significa que `s1` del listado 8-18 se moverá a
la llamada a `add` y dejará de ser válido después. Por lo tanto, aunque `let s3
= s1 + &s2;` parece que copiará ambas cadenas y creará una nueva, esta sentencia
en realidad toma la propiedad de `s1`, añade una copia del contenido de `s2` y
luego devuelve la propiedad del resultado. En otras palabras, parece que está
haciendo muchas copias, pero no es así; la implementación es más eficiente que
copiar.

Si necesitamos concatenar varias cadenas de texto, el comportamiento del
operador `+` se vuelve difícil de manejar:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-01-concat-multiple-strings/src/main.rs:here}}
```

En este punto, `s` será `tic-tac-toe`. Con todos los caracteres `+` y `"`, es
difícil ver qué está pasando. Para combinar cadenas de texto de formas más
complicadas, podemos usar la macro `format!`:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-02-format/src/main.rs:here}}
```

Este código también asigna `tic-tac-toe` a `s`. La macro `format!` funciona como
`println!`, pero en lugar de imprimir la salida en la pantalla, devuelve un
`String` con el contenido. La versión del código que usa `format!` es mucho más
fácil de leer, y el código generado por la macro `format!` usa referencias, de
modo que esta llamada no toma la propiedad de ninguno de sus parámetros.

### Indexar cadenas de texto {#indexing-into-strings}

En muchos otros lenguajes de programación, acceder a caracteres individuales de
una cadena de texto mediante su índice es una operación válida y común. Sin
embargo, si intentas acceder a partes de un `String` usando la sintaxis de
indexación en Rust, obtendrás un error. Considera el código no válido del
listado 8-19.

<Listing number="8-19" caption="Intentar usar la sintaxis de indexación con un `String`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-19/src/main.rs:here}}
```

</Listing>

Este código dará como resultado el siguiente error:

```console
{{#include ../listings/ch08-common-collections/listing-08-19/output.txt}}
```

El error lo dice todo: las cadenas de texto de Rust no admiten indexación. Pero
¿por qué no? Para responder a esa pregunta, tenemos que hablar de cómo almacena
Rust las cadenas de texto en memoria.

#### Representación interna {#internal-representation}

Un `String` es un envoltorio sobre un `Vec<u8>`. Veamos algunas de nuestras
cadenas de texto de ejemplo codificadas correctamente en UTF-8 del listado 8-14.
Primero, esta:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:spanish}}
```

En este caso, `len` será `4`, lo que significa que el vector que almacena la
cadena `"Hola"` tiene 4 bytes de longitud. Cada una de estas letras ocupa 1 byte
cuando se codifica en UTF-8. Sin embargo, la siguiente línea puede sorprenderte
(ten en cuenta que esta cadena empieza con la letra cirílica mayúscula _Ze_, no
con el número 3):

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:russian}}
```

Si te preguntaran cuánto mide la cadena, podrías decir 12. De hecho, la
respuesta de Rust es 24: ese es el número de bytes que se necesitan para
codificar «Здравствуйте» en UTF-8, porque cada valor escalar Unicode de esa
cadena ocupa 2 bytes de almacenamiento. Por lo tanto, un índice en los bytes de
la cadena no siempre se corresponderá con un valor escalar Unicode válido. Para
demostrarlo, considera este código Rust no válido:

```rust,ignore,does_not_compile
let hello = "Здравствуйте";
let answer = &hello[0];
```

Ya sabes que `answer` no será `З`, la primera letra. Cuando se codifica en
UTF-8, el primer byte de `З` es `208` y el segundo es `151`, así que parecería
que `answer` debería ser de hecho `208`, pero `208` no es un carácter válido por
sí solo. Devolver `208` probablemente no es lo que querría un usuario si pidiera
la primera letra de esta cadena; sin embargo, esos son los únicos datos que Rust
tiene en el índice de byte 0. Por lo general, los usuarios no quieren que se
devuelva el valor del byte, incluso si la cadena solo contiene letras latinas:
si `&"hi"[0]` fuera código válido que devolviera el valor del byte, devolvería
`104`, no `h`.

La respuesta, entonces, es que para evitar devolver un valor inesperado y
provocar errores que quizá no se descubran de inmediato, Rust no compila este
código en absoluto y previene malentendidos desde el principio del proceso de
desarrollo.

<!-- Old headings. Do not remove or links may break. -->

<a id="bytes-and-scalar-values-and-grapheme-clusters-oh-my"></a>

#### Bytes, valores escalares y grupos de grafemas {#bytes-scalar-values-and-grapheme-clusters}

Otro punto sobre UTF-8 es que, en realidad, hay tres formas relevantes de
considerar las cadenas de texto desde la perspectiva de Rust: como bytes, como
valores escalares y como grupos de grafemas (lo más parecido a lo que
llamaríamos _letras_).

Si observamos la palabra hindi «नमस्ते» escrita en devanagari, se almacena como
un vector de valores `u8` con este aspecto:

```text
[224, 164, 168, 224, 164, 174, 224, 164, 184, 224, 165, 141, 224, 164, 164,
224, 165, 135]
```

Son 18 bytes y así es como las computadoras almacenan en última instancia estos
datos. Si los consideramos valores escalares Unicode, que es lo que representa
el tipo `char` de Rust, esos bytes tienen este aspecto:

```text
['न', 'म', 'स', '्', 'त', 'े']
```

Aquí hay seis valores `char`, pero el cuarto y el sexto no son letras: son
diacríticos que no tienen sentido por sí solos. Por último, si los consideramos
grupos de grafemas, obtendríamos lo que una persona llamaría las cuatro letras
que componen la palabra hindi:

```text
["न", "म", "स्", "ते"]
```

Rust proporciona distintas formas de interpretar los datos de cadena sin
procesar que almacenan las computadoras, de modo que cada programa pueda elegir
la interpretación que necesita, sea cual sea el idioma humano de los datos.

Una última razón por la que Rust no nos permite indexar un `String` para obtener
un carácter es que se espera que las operaciones de indexación siempre tarden un
tiempo constante (O(1)). Pero no es posible garantizar ese rendimiento con un
`String`, porque Rust tendría que recorrer el contenido desde el principio hasta
el índice para determinar cuántos caracteres válidos había.

### Obtener slices de cadenas de texto {#slicing-strings}

A menudo, indexar una cadena de texto es una mala idea porque no está claro cuál
debería ser el tipo de retorno de la operación de indexación: un valor de byte,
un carácter, un grupo de grafemas o un slice de cadena. Por lo tanto, si de
verdad necesitas usar índices para crear slices de cadena, Rust te pide que seas
más específico.

En lugar de indexar usando `[]` con un solo número, puedes usar `[]` con un
rango para crear un slice de cadena que contenga determinados bytes:

```rust
let hello = "Здравствуйте";

let s = &hello[0..4];
```

Aquí, `s` será un `&str` que contiene los primeros 4 bytes de la cadena.
Antes mencionamos que cada uno de estos caracteres ocupaba 2 bytes, lo que
significa que `s` será `Зд`.

Si intentáramos obtener un slice solo de parte de los bytes de un carácter con
algo como `&hello[0..1]`, Rust entraría en panic en tiempo de ejecución igual
que si se accediera a un índice no válido en un vector:

```console
{{#include ../listings/ch08-common-collections/output-only-01-not-char-boundary/output.txt}}
```

Deberías tener cuidado al crear slices de cadena con rangos, porque puede hacer
que tu programa falle.

<!-- Old headings. Do not remove or links may break. -->

<a id="methods-for-iterating-over-strings"></a>

### Iterar sobre cadenas de texto {#iterating-over-strings}

La mejor forma de operar sobre partes de cadenas de texto es ser explícito sobre
si quieres caracteres o bytes. Para valores escalares Unicode individuales, usa
el método `chars`. Llamar a `chars` sobre «Зд» separa y devuelve dos valores de
tipo `char`, y puedes iterar sobre el resultado para acceder a cada elemento:

```rust
for c in "Зд".chars() {
    println!("{c}");
}
```

Este código imprimirá lo siguiente:

```text
З
д
```

Como alternativa, el método `bytes` devuelve cada byte sin procesar, lo que
podría ser adecuado para tu dominio:

```rust
for b in "Зд".bytes() {
    println!("{b}");
}
```

Este código imprimirá los 4 bytes que componen esta cadena:

```text
208
151
208
180
```

Pero asegúrate de recordar que los valores escalares Unicode válidos pueden
estar formados por más de 1 byte.

Obtener grupos de grafemas de cadenas de texto, como ocurre con la escritura
devanagari, es complejo, así que la biblioteca estándar no proporciona esta
funcionalidad. Hay crates disponibles en [crates.io](https://crates.io/)<!--
ignore --> si es la funcionalidad que necesitas.

<!-- Old headings. Do not remove or links may break. -->

<a id="strings-are-not-so-simple"></a>

### Manejar las complejidades de las cadenas de texto {#handling-the-complexities-of-strings}

En resumen, las cadenas de texto son complicadas. Los distintos lenguajes de
programación toman decisiones diferentes sobre cómo presentar esta complejidad a
quien programa. Rust ha elegido que el manejo correcto de los datos de `String`
sea el comportamiento predeterminado para todos los programas Rust, lo que
significa que quienes programan tienen que pensar más en el manejo de datos
UTF-8 desde el principio. Este compromiso expone más complejidad de las cadenas
de texto de la que resulta evidente en otros lenguajes de programación, pero te
evita tener que manejar errores relacionados con caracteres que no son ASCII más
adelante en tu ciclo de desarrollo.

La buena noticia es que la biblioteca estándar ofrece mucha funcionalidad
construida sobre los tipos `String` y `&str` para ayudarte a manejar
correctamente estas situaciones complejas. Asegúrate de consultar la
documentación de métodos útiles como `contains` para buscar en una cadena de
texto y `replace` para sustituir partes de una cadena de texto por otra.

Pasemos a algo un poco menos complejo: ¡los mapas hash!
