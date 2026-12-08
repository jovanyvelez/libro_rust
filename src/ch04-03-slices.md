## El tipo slice {#the-slice-type}

Los _slices_ (porciones) te permiten hacer referencia a una secuencia contigua de
elementos de una [colección](ch08-00-common-collections.md)<!-- ignore -->. Un
slice es una forma de referencia, por lo que no tiene propiedad.

Aquí tienes un pequeño problema de programación: escribe una función que reciba
una cadena de palabras separadas por espacios y devuelva la primera palabra que
encuentre en esa cadena. Si la función no encuentra un espacio en la cadena,
toda la cadena debe ser una sola palabra, así que debe devolverse la cadena
completa.

> Nota: A efectos de presentar los slices, en esta sección suponemos que solo se
> usa ASCII; en la sección [«Almacenar texto codificado en UTF-8 con cadenas de
> texto»][strings]<!-- ignore --> del capítulo 8 se analiza el manejo de
> UTF-8 con más detalle.

Veamos cómo escribiríamos la firma de esta función sin usar slices, para
entender el problema que los slices resolverán:

```rust,ignore
fn first_word(s: &String) -> ?
```

La función `first_word` tiene un parámetro de tipo `&String`. No necesitamos la
propiedad, así que está bien. (En Rust idiomático, las funciones no toman la
propiedad de sus argumentos a menos que lo necesiten, y las razones quedarán
claras a medida que avancemos.) Pero, ¿qué deberíamos devolver? En realidad, no
tenemos forma de referirnos a una _parte_ de una cadena. Sin embargo, podríamos
devolver el índice del final de la palabra, indicado por un espacio. Probemos
eso, como se muestra en el listado 4-7.

<Listing number="4-7" file-name="src/main.rs" caption="La función `first_word`, que devuelve un índice de byte dentro del parámetro `String`">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:here}}
```

</Listing>

Como necesitamos recorrer el `String` elemento por elemento y comprobar si un
valor es un espacio, convertiremos nuestro `String` en un _array_ (arreglo) de
bytes usando el método `as_bytes`.

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:as_bytes}}
```

A continuación, creamos un iterador sobre el array de bytes usando el método
`iter`:

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:iter}}
```

Analizaremos los iteradores con más detalle en el [capítulo
13][ch13]<!-- ignore -->. Por ahora, ten en cuenta que `iter` es un método que
devuelve cada elemento de una colección y que `enumerate` envuelve el resultado
de `iter` y devuelve, en su lugar, cada elemento como parte de una tupla. El
primer elemento de la tupla que devuelve `enumerate` es el índice, y el segundo
es una referencia al elemento. Esto es un poco más cómodo que calcular el índice
nosotros mismos.

Como el método `enumerate` devuelve una tupla, podemos usar patrones para
desestructurarla. Analizaremos los patrones con más detalle en el [capítulo
6][ch6]<!-- ignore -->. En el bucle `for`, especificamos un patrón que tiene `i`
para el índice de la tupla y `&item` para el byte individual de la tupla. Como
obtenemos una referencia al elemento de `.iter().enumerate()`, usamos `&` en el
patrón.

Dentro del bucle `for`, buscamos el byte que representa el espacio usando la
sintaxis de literal de byte. Si encontramos un espacio, devolvemos la posición.
De lo contrario, devolvemos la longitud de la cadena usando `s.len()`.

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:inside_for}}
```

Ahora tenemos una forma de averiguar el índice del final de la primera palabra
de la cadena, pero hay un problema. Devolvemos un `usize` aislado, pero solo
tiene sentido en el contexto del `&String`. En otras palabras, como es un valor
separado del `String`, no hay garantía de que siga siendo válido en el futuro.
Considera el programa del listado 4-8, que usa la función `first_word` del
listado 4-7.

<Listing number="4-8" file-name="src/main.rs" caption="Almacenar el resultado de llamar a la función `first_word` y luego cambiar el contenido del `String`">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-08/src/main.rs:here}}
```

</Listing>

Este programa compila sin errores y también lo haría si usáramos `word` después
de llamar a `s.clear()`. Como `word` no tiene ninguna relación con el estado
de `s`, `word` sigue conteniendo el valor `5`. Podríamos usar ese valor `5` con
la variable `s` para intentar extraer la primera palabra, pero sería un error,
porque el contenido de `s` ha cambiado desde que guardamos `5` en `word`.

¡Tener que preocuparse por que el índice de `word` se desincronice con los datos
de `s` es tedioso y propenso a errores! Gestionar estos índices es aún más
frágil si escribimos una función `second_word`. Su firma tendría que ser así:

```rust,ignore
fn second_word(s: &String) -> (usize, usize) {
```

Ahora tenemos que llevar la cuenta de un índice de inicio _y_ de uno de fin, y
tenemos aún más valores que se calcularon a partir de datos en un estado
concreto pero que no están vinculados a ese estado en absoluto. Tenemos tres
variables no relacionadas dando vueltas que deben mantenerse sincronizadas.

Por suerte, Rust tiene una solución para este problema: los slices de cadena.

### Slices de cadena {#string-slices}

Un _slice de cadena_ es una referencia a una secuencia contigua de los elementos
de un `String`, y tiene este aspecto:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-17-slice/src/main.rs:here}}
```

En lugar de una referencia al `String` completo, `hello` es una referencia a una
porción del `String`, especificada en el fragmento adicional `[0..5]`. Creamos
slices con un rango entre corchetes, especificado como
`[starting_index..ending_index]`, donde _`starting_index`_ es la primera posición
del slice y _`ending_index`_ es uno más que la última posición del slice.
Internamente, la estructura de datos del slice almacena la posición inicial y la
longitud del slice, que corresponde a _`ending_index`_ menos
_`starting_index`_. Así, en el caso de `let world = &s[6..11];`, `world` sería
un slice que contiene un puntero al byte en el índice 6 de `s` con una longitud
de `5`.

La figura 4-7 muestra esto en un diagrama.

<img alt="Tres tablas: una tabla que representa los datos de la pila de s, que
apunta al byte en el índice 0 de una tabla de los datos de la cadena
&quot;hello world&quot; en el montículo. La tercera tabla representa los datos de
la pila del slice world, que tiene una longitud de 5 y apunta al byte 6
de la tabla de datos del montículo." src="img/trpl04-07.svg" class="center"
style="width: 50%;" />

<span class="caption">Figura 4-7: Un slice de cadena que hace referencia a parte
de un `String`</span>

Con la sintaxis de rango `..` de Rust, si quieres empezar en el índice 0, puedes
omitir el valor que va antes de los dos puntos del rango. En otras palabras,
estos son equivalentes:

```rust
let s = String::from("hello");

let slice = &s[0..2];
let slice = &s[..2];
```

Del mismo modo, si tu slice incluye el último byte del `String`, puedes omitir
el número final. Eso significa que estos son equivalentes:

```rust
let s = String::from("hello");

let len = s.len();

let slice = &s[3..len];
let slice = &s[3..];
```

También puedes omitir ambos valores para obtener un slice de toda la cadena. Por
lo tanto, estos son equivalentes:

```rust
let s = String::from("hello");

let len = s.len();

let slice = &s[0..len];
let slice = &s[..];
```

> Nota: Los índices de rango de un slice de cadena deben corresponder a límites
> válidos de caracteres UTF-8. Si intentas crear un slice de cadena en medio de
> un carácter multibyte, tu programa terminará con un error.

Con toda esta información en mente, reescribamos `first_word` para que devuelva
un slice. El tipo que designa un «slice de cadena» se escribe `&str`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-18-first-word-slice/src/main.rs:here}}
```

</Listing>

Obtenemos el índice del final de la palabra de la misma manera que en el listado
4-7: buscando la primera aparición de un espacio. Cuando encontramos un espacio,
devolvemos un slice de cadena usando el inicio de la cadena y el índice del
espacio como índices de inicio y fin.

Ahora, cuando llamamos a `first_word`, obtenemos un único valor que está
vinculado a los datos subyacentes. El valor se compone de una referencia al
punto de inicio del slice y el número de elementos del slice.

Devolver un slice también funcionaría para una función `second_word`:

```rust,ignore
fn second_word(s: &String) -> &str {
```

Ahora tenemos una API sencilla con la que es mucho más difícil equivocarse,
porque el compilador se asegurará de que las referencias al interior del
`String` sigan siendo válidas. ¿Recuerdas el error en el programa del listado
4-8, cuando obtuvimos el índice del final de la primera palabra pero luego
vaciamos la cadena, de modo que nuestro índice quedó invalidado? Ese código era lógicamente
incorrecto, pero no mostró ningún error inmediato. Los problemas aparecerían más
tarde si siguiéramos intentando usar el índice de la primera palabra con una
cadena vaciada. Los slices hacen que este error sea imposible y nos permiten
saber mucho antes que tenemos un problema con nuestro código. Usar la versión
con slices de `first_word` producirá un error en tiempo de compilación:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-19-slice-error/src/main.rs:here}}
```

</Listing>

Este es el error del compilador:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-19-slice-error/output.txt}}
```

Recuerda las reglas del préstamo: si tenemos una referencia inmutable a algo,
tampoco podemos tomar una referencia mutable. Como `clear` tiene que truncar el
`String`, necesita obtener una referencia mutable. El `println!` posterior a la
llamada a `clear` usa la referencia de `word`, así que la referencia inmutable
debe seguir activa en ese punto. Rust no permite que la referencia mutable de
`clear` y la referencia inmutable de `word` existan al mismo tiempo, y la
compilación falla. ¡Rust no solo ha hecho que nuestra API sea más fácil de usar,
sino que también ha eliminado toda una clase de errores en tiempo de
compilación!

<!-- Old headings. Do not remove or links may break. -->

<a id="string-literals-are-slices"></a>

#### Los literales de cadena como slices {#string-literals-as-slices}

Recuerda que comentamos que los literales de cadena se almacenan dentro del
binario. Ahora que conocemos los slices, podemos entender correctamente los
literales de cadena:

```rust
let s = "Hello, world!";
```

El tipo de `s` aquí es `&str`: es un slice que apunta a ese punto concreto del
binario. Esto también explica por qué los literales de cadena son inmutables;
`&str` es una referencia inmutable.

#### Los slices de cadena como parámetros {#string-slices-as-parameters}

Saber que puedes obtener slices de literales y de valores `String` nos lleva a
mejorar `first_word` una vez más: su firma.

```rust,ignore
fn first_word(s: &String) -> &str {
```

Un Rustacean con más experiencia escribiría en su lugar la firma que se muestra
en el listado 4-9, porque permite usar la misma función tanto con valores
`&String` como con valores `&str`.

<Listing number="4-9" caption="Mejorar la función `first_word` usando un slice de cadena como tipo del parámetro `s`">

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-09/src/main.rs:here}}
```

</Listing>

Si tenemos un slice de cadena, podemos pasarlo directamente. Si tenemos un
`String`, podemos pasar un slice del `String` o una referencia al `String`. Esta
flexibilidad aprovecha las coerciones de desreferencia (*deref coercions*), una
característica que veremos en la sección [«Usar coerciones de desreferencia en
funciones y métodos»][deref-coercions]<!--
ignore --> del capítulo 15.

Definir una función que acepte un slice de cadena en lugar de una referencia a
un `String` hace que nuestra API sea más general y útil sin perder
funcionalidad:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-09/src/main.rs:usage}}
```

</Listing>

### Otros slices {#other-slices}

Los slices de cadena, como puedes imaginar, son específicos de las cadenas. Pero
también hay un tipo de slice más general. Considera este array:

```rust
let a = [1, 2, 3, 4, 5];
```

Así como podríamos querer hacer referencia a parte de una cadena, podríamos
querer hacer referencia a parte de un array. Lo haríamos así:

```rust
let a = [1, 2, 3, 4, 5];

let slice = &a[1..3];

assert_eq!(slice, &[2, 3]);
```

Este slice tiene el tipo `&[i32]`. Funciona de la misma manera que los slices de
cadena: almacena una referencia al primer elemento y una longitud. Usarás este
tipo de slice con todo tipo de colecciones. Analizaremos estas colecciones en
detalle cuando hablemos de los vectores en el capítulo 8.

## Resumen {#summary}

Los conceptos de propiedad, préstamo y slices garantizan la seguridad de memoria
en los programas Rust en tiempo de compilación. El lenguaje Rust te da control
sobre el uso de la memoria de la misma manera que otros lenguajes de programación
de sistemas. Pero que el propietario de los datos limpie automáticamente esos
datos cuando sale del ámbito significa que no tienes que escribir ni depurar
código adicional para obtener ese control.

La propiedad afecta a cómo funcionan muchas otras partes de Rust, así que
seguiremos hablando de estos conceptos a lo largo del resto del libro. Pasemos al
capítulo 5 y veamos cómo agrupar piezas de datos en una `struct`.

[ch13]: ch13-02-iterators.html
[ch6]: ch06-02-match.html#patterns-that-bind-to-values
[strings]: ch08-02-strings.html#storing-utf-8-encoded-text-with-strings
[deref-coercions]: ch15-02-deref.html#using-deref-coercions-in-functions-and-methods
