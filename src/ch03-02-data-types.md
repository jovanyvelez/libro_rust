## Tipos de datos {#data-types}

Cada valor en Rust es de un determinado _tipo de datos_, que le indica a Rust
qué clase de datos se está especificando para que sepa cómo trabajar con ellos.
Veremos dos subconjuntos de tipos de datos: escalares y compuestos.

Ten en cuenta que Rust es un lenguaje de _tipado estático_ (*statically
typed*), lo que significa que debe conocer los tipos de todas las variables en
tiempo de compilación. El compilador suele poder inferir qué tipo queremos usar
a partir del valor y de cómo lo usamos. En los casos en que son posibles varios
tipos, como cuando convertimos un `String` a un tipo numérico con `parse` en la
sección [«Comparación del intento con el número
secreto»][comparing-the-guess-to-the-secret-number]<!-- ignore --> del capítulo
2, debemos añadir una anotación de tipo, así:

```rust
let guess: u32 = "42".parse().expect("Not a number!");
```

Si no añadimos la anotación de tipo `: u32` que se muestra en el código
anterior, Rust mostrará el siguiente error, lo que significa que el compilador
necesita más información de nuestra parte para saber qué tipo queremos usar:

```console
{{#include ../listings/ch03-common-programming-concepts/output-only-01-no-type-annotations/output.txt}}
```

Verás anotaciones de tipo distintas para otros tipos de datos.

### Tipos escalares {#scalar-types}

Un _tipo escalar_ representa un único valor. Rust tiene cuatro tipos escalares
principales: enteros, números de coma flotante, booleanos y caracteres. Es
posible que los reconozcas de otros lenguajes de programación. Veamos cómo
funcionan en Rust.

#### Tipos de enteros {#integer-types}

Un _entero_ es un número sin parte fraccionaria. En el capítulo 2 usamos un
tipo de entero, el tipo `u32`. Esta declaración de tipo indica que el valor
asociado debe ser un entero sin signo (los tipos de enteros con signo empiezan
por `i` en lugar de `u`) que ocupa 32 bits de espacio. La tabla 3-1 muestra los
tipos de enteros integrados en Rust. Podemos usar cualquiera de estas variantes
para declarar el tipo de un valor entero.

<span class="caption">Tabla 3-1: Tipos de enteros en Rust</span>

| Longitud  | Con signo | Sin signo |
| ------- | ------- | -------- |
| 8 bits   | `i8`    | `u8`     |
| 16 bits  | `i16`   | `u16`    |
| 32 bits  | `i32`   | `u32`    |
| 64 bits  | `i64`   | `u64`    |
| 128 bits | `i128`  | `u128`   |
| Depende de la arquitectura | `isize` | `usize`  |

Cada variante puede ser con signo o sin signo y tiene un tamaño explícito. _Con
signo_ y _sin signo_ se refieren a si es posible que el número sea negativo; en
otras palabras, si el número necesita llevar un signo (con signo) o si siempre
será positivo y, por lo tanto, puede representarse sin signo (sin signo). Es
como escribir números en papel: cuando el signo importa, el número se muestra
con un signo más o un signo menos; sin embargo, cuando es seguro asumir que el
número es positivo, se muestra sin signo. Los números con signo se almacenan
usando la representación en [complemento a dos][twos-complement]<!-- ignore
-->.

Cada variante con signo puede almacenar números desde −(2<sup>n − 1</sup>) hasta
2<sup>n − 1</sup> − 1, ambos inclusive, donde _n_ es el número de bits que usa
la variante. Así, un `i8` puede almacenar números desde −(2<sup>7</sup>) hasta
2<sup>7</sup> − 1, lo que equivale a −128 a 127. Las variantes sin signo pueden
almacenar números desde 0 hasta 2<sup>n</sup> − 1, de modo que un `u8` puede
almacenar números desde 0 hasta 2<sup>8</sup> − 1, lo que equivale a 0 a 255.

Además, los tipos `isize` y `usize` dependen de la arquitectura de la
computadora en la que se ejecuta tu programa: 64 bits si estás en una
arquitectura de 64 bits y 32 bits si estás en una arquitectura de 32 bits.

Puedes escribir literales de enteros en cualquiera de las formas que se muestran
en la tabla 3-2. Ten en cuenta que los literales numéricos que pueden ser de
varios tipos permiten un sufijo de tipo, como `57u8`, para designar el tipo. Los
literales numéricos también pueden usar `_` como separador visual para que el
número sea más fácil de leer, como `1_000`, que tendrá el mismo valor que si
hubieras especificado `1000`.

<span class="caption">Tabla 3-2: Literales de enteros en Rust</span>

| Literales numéricos  | Ejemplo       |
| ---------------- | ------------- |
| Decimal          | `98_222`      |
| Hexadecimal      | `0xff`        |
| Octal            | `0o77`        |
| Binario          | `0b1111_0000` |
| Byte (solo `u8`) | `b'A'`        |

Entonces, ¿cómo sabes qué tipo de entero usar? Si no estás seguro, los valores
predeterminados de Rust suelen ser un buen punto de partida: los tipos de
enteros usan `i32` de forma predeterminada. La situación principal en la que
usarías `isize` o `usize` es al indexar algún tipo de colección.

> ##### Desbordamiento de enteros {#integer-overflow}
>
> Supongamos que tienes una variable de tipo `u8` que puede contener valores
> entre 0 y 255. Si intentas cambiar la variable a un valor fuera de ese rango,
> como 256, se producirá un _desbordamiento de enteros_ (*integer overflow*),
> que puede dar lugar a uno de dos comportamientos. Cuando compilas en modo
> *debug*, Rust incluye comprobaciones de desbordamiento de enteros que hacen
> que tu programa entre en _panic_ (pánico) en tiempo de ejecución si se
> produce este comportamiento. Rust usa el término _panicking_ cuando un
> programa termina con un error; hablaremos de los panics con más detalle en la
> sección [«Errores irrecuperables con
> `panic!`»][unrecoverable-errors-with-panic]<!-- ignore --> del capítulo 9.
>
> Cuando compilas en modo *release* con la opción `--release`, Rust _no_
> incluye comprobaciones de desbordamiento de enteros que provoquen panics. En
> su lugar, si se produce un desbordamiento, Rust realiza un _desbordamiento
> envolvente en complemento a dos_ (*two’s complement wrapping*). En resumen,
> los valores mayores que el máximo que puede contener el tipo «dan la vuelta»
> hasta el mínimo de los valores que puede contener el tipo. En el caso de un
> `u8`, el valor 256 se convierte en 0, el valor 257 se convierte en 1, y así
> sucesivamente. El programa no entrará en panic, pero la variable tendrá un
> valor que probablemente no sea el que esperabas. Depender del comportamiento
> envolvente del desbordamiento de enteros se considera un error.
>
> Para manejar explícitamente la posibilidad de desbordamiento, puedes usar
> estas familias de métodos que proporciona la biblioteca estándar para los
> tipos numéricos primitivos:
>
> - Envuelve el valor en todos los modos de compilación con los métodos
>   `wrapping_*`, como `wrapping_add`.
> - Devuelve el valor `None` si hay desbordamiento con los métodos `checked_*`.
> - Devuelve el valor y un booleano que indica si hubo desbordamiento con los
>   métodos `overflowing_*`.
> - Satura el valor en su mínimo o máximo con los métodos `saturating_*`.

#### Tipos de coma flotante {#floating-point-types}

Rust también tiene dos tipos primitivos para _números de coma flotante_, que
son números con punto decimal. Los tipos de coma flotante de Rust son `f32` y
`f64`, que ocupan 32 y 64 bits, respectivamente. El tipo predeterminado es
`f64` porque, en las CPU modernas, tiene aproximadamente la misma velocidad que
`f32`, pero es capaz de ofrecer más precisión. Todos los tipos de coma flotante
tienen signo.

Aquí tienes un ejemplo que muestra los números de coma flotante en acción:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-06-floating-point/src/main.rs}}
```

Los números de coma flotante se representan según el estándar IEEE-754.

#### Operaciones numéricas {#numeric-operations}

Rust admite las operaciones matemáticas básicas que esperarías para todos los
tipos numéricos: suma, resta, multiplicación, división y resto. La división de
enteros trunca hacia cero al entero más cercano. El siguiente código muestra
cómo usar cada operación numérica en una sentencia `let`:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-07-numeric-operations/src/main.rs}}
```

Cada expresión de estas sentencias usa un operador matemático y se evalúa como
un único valor, que luego se enlaza a una variable. El [apéndice
B][appendix_b]<!-- ignore --> contiene una lista de todos los operadores que
proporciona Rust.

#### El tipo booleano {#the-boolean-type}

Como en la mayoría de los demás lenguajes de programación, un tipo booleano en
Rust tiene dos valores posibles: `true` y `false`. Los booleanos ocupan un byte.
El tipo booleano en Rust se especifica con `bool`. Por ejemplo:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-08-boolean/src/main.rs}}
```

La forma principal de usar valores booleanos es mediante condicionales, como una
expresión `if`. Veremos cómo funcionan las expresiones `if` en Rust en la
sección [«Flujo de control»][control-flow]<!-- ignore -->.

#### El tipo carácter {#the-character-type}

El tipo `char` de Rust es el tipo alfabético más primitivo del lenguaje. Aquí
tienes algunos ejemplos de declaración de valores `char`:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-09-char/src/main.rs}}
```

Ten en cuenta que especificamos los literales `char` con comillas simples, a
diferencia de los literales de cadena, que usan comillas dobles. El tipo `char`
de Rust ocupa 4 bytes y representa un valor escalar Unicode, lo que significa
que puede representar mucho más que ASCII. Las letras acentuadas; los
caracteres chinos, japoneses y coreanos; los emojis; y los espacios de ancho
cero son todos valores `char` válidos en Rust. Los valores escalares Unicode van
de `U+0000` a `U+D7FF` y de `U+E000` a `U+10FFFF`, ambos inclusive. Sin embargo,
«carácter» no es realmente un concepto en Unicode, por lo que tu intuición
humana sobre qué es un «carácter» puede no coincidir con lo que es un `char` en
Rust. Trataremos este tema en detalle en [«Almacenamiento de texto codificado en
UTF-8 con cadenas»][strings]<!-- ignore --> del capítulo 8.

### Tipos compuestos {#compound-types}

Los _tipos compuestos_ pueden agrupar varios valores en un solo tipo. Rust tiene
dos tipos compuestos primitivos: _tuplas_ y _arrays_ (arreglos).

#### El tipo tupla {#the-tuple-type}

Una _tupla_ es una forma general de agrupar varios valores de tipos distintos en
un solo tipo compuesto. Las tuplas tienen una longitud fija: una vez declaradas,
no pueden crecer ni reducirse de tamaño.

Creamos una tupla escribiendo una lista de valores separados por comas entre
paréntesis. Cada posición de la tupla tiene un tipo, y los tipos de los
distintos valores de la tupla no tienen por qué ser iguales. En este ejemplo
hemos añadido anotaciones de tipo opcionales:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-10-tuples/src/main.rs}}
```

La variable `tup` se enlaza con la tupla completa porque una tupla se considera
un único elemento compuesto. Para extraer los valores individuales de una tupla,
podemos usar la coincidencia de patrones (*pattern matching*) para desestructurar
un valor de tupla, así:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-11-destructuring-tuples/src/main.rs}}
```

Este programa primero crea una tupla y la enlaza con la variable `tup`. Después
usa un patrón con `let` para tomar `tup` y convertirlo en tres variables
separadas: `x`, `y` y `z`. Esto se llama _desestructuración_ porque divide la
única tupla en tres partes. Por último, el programa imprime el valor de `y`, que
es `6.4`.

También podemos acceder directamente a un elemento de la tupla usando un punto
(`.`) seguido del índice del valor al que queremos acceder. Por ejemplo:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-12-tuple-indexing/src/main.rs}}
```

Este programa crea la tupla `x` y luego accede a cada elemento de la tupla usando
sus índices respectivos. Como en la mayoría de los lenguajes de programación, el
primer índice de una tupla es 0.

La tupla sin ningún valor tiene un nombre especial, _unit_ (valor unitario).
Este valor y su tipo correspondiente se escriben ambos como `()` y representan
un valor vacío o un tipo de retorno vacío. Las expresiones devuelven
implícitamente el valor unitario si no devuelven ningún otro valor.

#### El tipo array {#the-array-type}

Otra forma de tener una colección de varios valores es usar un _array_. A
diferencia de una tupla, todos los elementos de un array deben tener el mismo
tipo. A diferencia de los arrays de algunos otros lenguajes, los arrays en Rust
tienen una longitud fija.

Escribimos los valores de un array como una lista separada por comas entre
corchetes:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-13-arrays/src/main.rs}}
```

Los arrays son útiles cuando quieres que tus datos se asignen en la pila, igual
que los demás tipos que hemos visto hasta ahora, en lugar de en el montículo
(hablaremos más de la pila y el montículo en el [capítulo
4][stack-and-heap]<!-- ignore -->), o cuando quieres asegurarte de tener siempre
un número fijo de elementos. Sin embargo, un array no es tan flexible como el
tipo vector. Un vector es un tipo de colección similar que proporciona la
biblioteca estándar y que _sí_ puede crecer o reducirse de tamaño porque su
contenido vive en el montículo. Si no estás seguro de si usar un array o un
vector, lo más probable es que debas usar un vector. El [capítulo
8][vectors]<!-- ignore --> trata los vectores con más detalle.

Sin embargo, los arrays son más útiles cuando sabes que el número de elementos
no necesitará cambiar. Por ejemplo, si usaras los nombres de los meses en un
programa, probablemente usarías un array en lugar de un vector porque sabes que
siempre contendrá 12 elementos:

```rust
let months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"];
```

El tipo de un array se escribe con corchetes que contienen el tipo de cada
elemento, un punto y coma y el número de elementos del array, así:

```rust
let a: [i32; 5] = [1, 2, 3, 4, 5];
```

Aquí, `i32` es el tipo de cada elemento. Después del punto y coma, el número `5`
indica que el array contiene cinco elementos.

También puedes inicializar un array para que contenga el mismo valor en cada
elemento especificando el valor inicial, seguido de un punto y coma y de la
longitud del array entre corchetes, como se muestra aquí:

```rust
let a = [3; 5];
```

El array llamado `a` contendrá `5` elementos, todos ellos establecidos
inicialmente al valor `3`. Esto es lo mismo que escribir
`let a = [3, 3, 3, 3, 3];`, pero de forma más concisa.

<!-- Old headings. Do not remove or links may break. -->
<a id="accessing-array-elements"></a>

#### Acceso a los elementos de un array {#array-element-access}

Un array es un único bloque de memoria de tamaño conocido y fijo que se puede
asignar en la pila. Puedes acceder a los elementos de un array mediante la
indexación, así:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-14-array-indexing/src/main.rs}}
```

En este ejemplo, la variable llamada `first` obtendrá el valor `1` porque ese es
el valor del índice `[0]` del array. La variable llamada `second` obtendrá el
valor `2` del índice `[1]` del array.

#### Acceso inválido a un elemento de un array {#invalid-array-element-access}

Veamos qué ocurre si intentas acceder a un elemento de un array que está más
allá del final del array. Supongamos que ejecutas este código, similar al juego
de adivinanzas del capítulo 2, para obtener un índice de array del usuario:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,panics
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-15-invalid-array-access/src/main.rs}}
```

Este código se compila correctamente. Si ejecutas este código con `cargo run` e
introduces `0`, `1`, `2`, `3` o `4`, el programa imprimirá el valor
correspondiente a ese índice del array. Si en su lugar introduces un número más
allá del final del array, como `10`, verás una salida como esta:

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-15-invalid-array-access
cargo run
10
-->

```console
thread 'main' panicked at src/main.rs:19:19:
index out of bounds: the len is 5 but the index is 10
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

El programa produjo un error en tiempo de ejecución en el momento de usar un
valor inválido en la operación de indexación. El programa terminó con un mensaje
de error y no ejecutó la sentencia `println!` final. Cuando intentas acceder a
un elemento mediante la indexación, Rust comprueba que el índice especificado
sea menor que la longitud del array. Si el índice es mayor o igual que la
longitud, Rust entra en panic. Esta comprobación tiene que ocurrir en tiempo de
ejecución, especialmente en este caso, porque el compilador no puede saber qué
valor introducirá el usuario cuando ejecute el código más adelante.

Este es un ejemplo de los principios de seguridad de memoria (*memory safety*)
de Rust en acción. En muchos lenguajes de bajo nivel no se realiza este tipo de
comprobación y, cuando proporcionas un índice incorrecto, se puede acceder a
memoria no válida. Rust te protege de este tipo de error saliendo de inmediato
en lugar de permitir el acceso a la memoria y continuar. El capítulo 9 analiza
con más detalle el manejo de errores de Rust y cómo puedes escribir código
legible y seguro que no entre en panic ni permita accesos a memoria no válida.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[twos-complement]: https://en.wikipedia.org/wiki/Two%27s_complement
[control-flow]: ch03-05-control-flow.html#control-flow
[strings]: ch08-02-strings.html#storing-utf-8-encoded-text-with-strings
[stack-and-heap]: ch04-01-what-is-ownership.html#the-stack-and-the-heap
[vectors]: ch08-01-vectors.html
[unrecoverable-errors-with-panic]: ch09-01-unrecoverable-errors-with-panic.html
[appendix_b]: appendix-02-operators.md
