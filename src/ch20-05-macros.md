## Macros {#macros}

Hemos usado macros como `println!` a lo largo de este libro, pero no hemos
explorado del todo qué es una macro ni cómo funciona. El término _macro_ designa
una familia de características de Rust: las macros declarativas con
`macro_rules!` y tres tipos de macros procedimentales:

- Macros `#[derive]` personalizadas que especifican el código que se añade con
  el atributo `derive` al aplicarlo a estructuras y enumeraciones
- Macros de atributo que definen atributos personalizados que se pueden usar en
  cualquier elemento
- Macros similares a función que parecen llamadas a funciones pero operan sobre
  los tokens (unidades léxicas) especificados como argumento

Hablaremos de cada una de ellas por separado, pero primero veamos por qué
necesitamos macros si ya tenemos funciones.

### Diferencias entre macros y funciones {#the-difference-between-macros-and-functions}

En esencia, las macros son una forma de escribir código que escribe otro código,
lo que se conoce como _metaprogramación_. En el apéndice C analizamos el atributo
`derive`, que genera por ti la implementación de varios traits. También hemos
usado las macros `println!` y `vec!` a lo largo del libro. Todas estas macros se
_expanden_ para producir más código que el que has escrito manualmente.

La metaprogramación ayuda a reducir la cantidad de código que tienes que
escribir y mantener, algo que las funciones también hacen. Sin embargo, las
macros tienen algunos poderes adicionales que las funciones no tienen.

La firma de una función debe declarar el número y el tipo de sus parámetros. Las
macros, en cambio, pueden aceptar un número variable de parámetros: podemos
llamar a `println!("hello")` con un argumento o a `println!("hello {}", name)`
con dos. Además, las macros se expanden antes de que el compilador interprete el
significado del código, así que una macro puede, por ejemplo, implementar un
trait en un tipo determinado. Una función no puede hacerlo, porque se llama en
tiempo de ejecución y un trait debe implementarse en tiempo de compilación.

La desventaja de implementar una macro en lugar de una función es que las
definiciones de macros son más complejas que las definiciones de funciones,
porque estás escribiendo código Rust que escribe código Rust. Debido a esta
indirección, las definiciones de macros suelen ser más difíciles de leer,
comprender y mantener que las definiciones de funciones.

Otra diferencia importante entre macros y funciones es que debes definir las
macros o traerlas al ámbito _antes_ de llamarlas en un archivo, a diferencia de
las funciones, que puedes definir y llamar en cualquier lugar.

<!-- Old headings. Do not remove or links may break. -->

<a id="declarative-macros-with-macro_rules-for-general-metaprogramming"></a>

### Macros declarativas para metaprogramación general {#declarative-macros-for-general-metaprogramming}

La forma de macro más utilizada en Rust es la _macro declarativa_. A veces
también se las denomina «macros por ejemplo», «macros `macro_rules!`» o
simplemente «macros». En esencia, las macros declarativas te permiten escribir
algo similar a una expresión `match` de Rust. Como vimos en el capítulo 6, las
expresiones `match` son estructuras de control que toman una expresión, comparan
el valor resultante de la expresión con patrones y después ejecutan el código
asociado al patrón que coincide. Las macros también comparan un valor con
patrones asociados a un código concreto: en este caso, el valor es el código
fuente Rust literal que se pasa a la macro; los patrones se comparan con la
estructura de ese código fuente; y el código asociado a cada patrón, cuando
coincide, sustituye al código pasado a la macro. Todo esto ocurre durante la
compilación.

Para definir una macro, usa la construcción `macro_rules!`. Veamos cómo usar
`macro_rules!` examinando cómo se define la macro `vec!`. El capítulo 8 explicó
cómo usar la macro `vec!` para crear un nuevo vector con valores concretos. Por
ejemplo, la siguiente macro crea un nuevo vector que contiene tres enteros:

```rust
let v: Vec<u32> = vec![1, 2, 3];
```

También podríamos usar la macro `vec!` para crear un vector de dos enteros o un
vector de cinco slices de cadena. No podríamos hacer lo mismo con una función,
porque no sabríamos de antemano el número ni el tipo de los valores.

El listado 20-35 muestra una versión ligeramente simplificada de la definición
de la macro `vec!`.

<Listing number="20-35" file-name="src/lib.rs" caption="Una versión simplificada de la definición de la macro `vec!`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-35/src/lib.rs}}
```

</Listing>

> Nota: La definición real de la macro `vec!` en la biblioteca estándar incluye
> código para reservar de antemano la cantidad correcta de memoria. Ese código
> es una optimización que no incluimos aquí para simplificar el ejemplo.

La anotación `#[macro_export]` indica que esta macro debe estar disponible
siempre que se traiga al ámbito el crate en el que se define. Sin esta anotación,
la macro no se puede traer al ámbito.

A continuación, comenzamos la definición de la macro con `macro_rules!` y el
nombre de la macro que estamos definiendo _sin_ el signo de exclamación. Al
nombre, en este caso `vec`, le siguen unas llaves que delimitan el cuerpo de la
definición de la macro.

La estructura del cuerpo de `vec!` es similar a la de una expresión `match`.
Aquí tenemos una rama con el patrón `( $( $x:expr ),* )`, seguida de `=>` y el
bloque de código asociado a este patrón. Si el patrón coincide, se emite el
bloque de código asociado. Dado que este es el único patrón de la macro, solo
hay una forma válida de coincidir; cualquier otro patrón producirá un error. Las
macros más complejas tendrán más de una rama.

La sintaxis válida de los patrones en las definiciones de macros es distinta de
la sintaxis de patrones que vimos en el capítulo 19, porque los patrones de las
macros se comparan con la estructura del código Rust, no con valores. Veamos qué
significa cada parte del patrón del listado 20-29; para la sintaxis completa de
patrones de macros, consulta la [Referencia de Rust][ref].

Primero usamos un par de paréntesis para abarcar todo el patrón. Usamos el signo
de dólar (`$`) para declarar una variable del sistema de macros que contendrá el
código Rust que coincide con el patrón. El signo de dólar deja claro que se trata
de una variable de macro y no de una variable normal de Rust. A continuación
viene un par de paréntesis que captura los valores que coinciden con el patrón
para usarlos en el código de reemplazo. Dentro de `$()` está
`$x:expr`, que coincide con cualquier expresión Rust y da a la expresión el
nombre `$x`.

La coma que sigue a `$()` indica que debe aparecer una coma literal como
separador entre cada instancia del código que coincide con el contenido de `$()`.
El `*` especifica que el patrón coincide con cero o más repeticiones de lo que
precede al `*`.

Cuando llamamos a esta macro con `vec![1, 2, 3];`, el patrón `$x` coincide tres
veces, con las tres expresiones `1`, `2` y `3`.

Ahora veamos el patrón en el cuerpo del código asociado a esta rama:
`temp_vec.push()` dentro de `$()*` se genera para cada parte que coincide con
`$()` en el patrón, cero o más veces según cuántas veces coincida el patrón. El `$x`
se sustituye por cada expresión con la que coincide. Cuando llamamos a esta
macro con `vec![1, 2, 3];`, el código generado que sustituye a esta llamada a la
macro es el siguiente:

```rust,ignore
{
    let mut temp_vec = Vec::new();
    temp_vec.push(1);
    temp_vec.push(2);
    temp_vec.push(3);
    temp_vec
}
```

Hemos definido una macro que puede aceptar cualquier número de argumentos de
cualquier tipo y generar código para crear un vector que contenga los elementos
especificados.

Para obtener más información sobre cómo escribir macros, consulta la
documentación en línea u otros recursos, como [«The Little Book of Rust
Macros»][tlborm], iniciado por Daniel Keep y continuado por Lukas Wirth.

### Macros procedimentales para generar código a partir de atributos {#procedural-macros-for-generating-code-from-attributes}

La segunda forma de macro es la macro procedimental, que se comporta más como
una función (y es un tipo de procedimiento). Las _macros procedimentales_
aceptan código como entrada, operan sobre ese código y producen código como
salida, en lugar de comparar con patrones y sustituir el código por otro, como
hacen las macros declarativas. Los tres tipos de macros procedimentales son las
macros `derive` personalizadas, las macros de atributo y las macros similares a
función, y todas funcionan de manera similar.

Al crear macros procedimentales, las definiciones deben residir en su propio
crate con un tipo de crate especial. Esto se debe a complejas razones técnicas
que esperamos eliminar en el futuro. En el listado 20-36 mostramos cómo definir
una macro procedimental, donde `some_attribute` es un marcador de posición para
usar una variedad concreta de macro.

<Listing number="20-36" file-name="src/lib.rs" caption="Un ejemplo de definición de una macro procedimental">

```rust,ignore
use proc_macro::TokenStream;

#[some_attribute]
pub fn some_name(input: TokenStream) -> TokenStream {
}
```

</Listing>

La función que define una macro procedimental recibe un `TokenStream` como
entrada y produce un `TokenStream` como salida. El tipo `TokenStream` está
definido por el crate `proc_macro`, que viene incluido con Rust, y representa una
secuencia de tokens. Este es el núcleo de la macro: el código fuente sobre el
que opera la macro constituye el `TokenStream` de entrada, y el código que
produce la macro es el `TokenStream` de salida. La función también lleva adjunto
un atributo que especifica qué tipo de macro procedimental estamos creando.
Podemos tener varios tipos de macros procedimentales en el mismo crate.

Veamos los distintos tipos de macros procedimentales. Empezaremos con una macro
`derive` personalizada y después explicaremos las pequeñas diferencias que
distinguen a las demás formas.

<!-- Old headings. Do not remove or links may break. -->

<a id="how-to-write-a-custom-derive-macro"></a>

### Macros `derive` personalizadas {#custom-derive-macros}

Vamos a crear un crate llamado `hello_macro` que define un trait llamado
`HelloMacro` con una función asociada llamada `hello_macro`. En lugar de hacer
que nuestros usuarios implementen el trait `HelloMacro` para cada uno de sus
tipos, proporcionaremos una macro procedimental para que puedan anotar su tipo
con `#[derive(HelloMacro)]` y obtener una implementación predeterminada de la
función `hello_macro`. La implementación predeterminada imprimirá
`Hello, Macro! My name is TypeName!`, donde `TypeName` es el nombre del tipo
sobre el que se ha definido este trait. En otras palabras, escribiremos un crate
que permita a otro programador escribir código como el del listado 20-37 usando
nuestro crate.

<Listing number="20-37" file-name="src/main.rs" caption="El código que podrá escribir quien use nuestro crate al utilizar nuestra macro procedimental">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-37/src/main.rs}}
```

</Listing>

Cuando terminemos, este código imprimirá `Hello, Macro! My name is Pancakes!`.
El primer paso es crear un nuevo crate de biblioteca, así:

```console
$ cargo new hello_macro --lib
```

A continuación, en el listado 20-38, definiremos el trait `HelloMacro` y su
función asociada.

<Listing file-name="src/lib.rs" number="20-38" caption="Un trait sencillo que usaremos con la macro `derive`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-38/hello_macro/src/lib.rs}}
```

</Listing>

Ya tenemos un trait y su función. En este punto, quien use nuestro crate podría
implementar el trait para lograr la funcionalidad deseada, como en el listado
20-39.

<Listing number="20-39" file-name="src/main.rs" caption="Cómo se vería si los usuarios escribieran una implementación manual del trait `HelloMacro`">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-39/pancakes/src/main.rs}}
```

</Listing>

Sin embargo, tendrían que escribir el bloque de implementación para cada tipo
que quisieran usar con `hello_macro`; queremos ahorrarles este trabajo.

Además, todavía no podemos dar a la función `hello_macro` una implementación
predeterminada que imprima el nombre del tipo sobre el que se implementa el
trait: Rust no tiene capacidades de reflexión, así que no puede consultar el
nombre del tipo en tiempo de ejecución. Necesitamos una macro que genere código
en tiempo de compilación.

El siguiente paso es definir la macro procedimental. En el momento de escribir
esto, las macros procedimentales deben estar en su propio crate. Con el tiempo,
es posible que se elimine esta restricción. La convención para estructurar
crates y crates de macros es la siguiente: para un crate llamado `foo`, el crate
de la macro procedimental `derive` personalizada se llama `foo_derive`. Vamos a
crear un nuevo crate llamado `hello_macro_derive` dentro de nuestro proyecto
`hello_macro`:

```console
$ cargo new hello_macro_derive --lib
```

Nuestros dos crates están estrechamente relacionados, así que creamos el crate
de la macro procedimental dentro del directorio de nuestro crate `hello_macro`.
Si cambiamos la definición del trait en `hello_macro`, también tendremos que
cambiar la implementación de la macro procedimental en `hello_macro_derive`. Los
dos crates deberán publicarse por separado, y los programadores que los usen
tendrán que añadir ambos como dependencias y traerlos al ámbito. En su lugar,
podríamos hacer que el crate `hello_macro` usara `hello_macro_derive` como
dependencia y reexportara el código de la macro procedimental. Sin embargo, la
forma en que hemos estructurado el proyecto permite que los programadores usen
`hello_macro` incluso si no quieren la funcionalidad `derive`.

Necesitamos declarar el crate `hello_macro_derive` como un crate de macros
procedimentales. También necesitaremos funcionalidad de los crates `syn` y
`quote`, como verás en un momento, así que tenemos que añadirlos como
dependencias. Añade lo siguiente al archivo _Cargo.toml_ de
`hello_macro_derive`:

<Listing file-name="hello_macro_derive/Cargo.toml">

```toml
{{#include ../listings/ch20-advanced-features/listing-20-40/hello_macro/hello_macro_derive/Cargo.toml:6:12}}
```

</Listing>

Para empezar a definir la macro procedimental, coloca el código del listado 20-40
en el archivo _src/lib.rs_ de tu crate `hello_macro_derive`. Ten en cuenta que este
código no compilará hasta que añadamos una definición para la función
`impl_hello_macro`.

<Listing number="20-40" file-name="hello_macro_derive/src/lib.rs" caption="Código que necesitarán la mayoría de los crates de macros procedimentales para procesar código Rust">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-40/hello_macro/hello_macro_derive/src/lib.rs}}
```

</Listing>

Observa que hemos dividido el código en la función `hello_macro_derive`, que se
encarga de analizar sintácticamente el `TokenStream`, y la función
`impl_hello_macro`, que se encarga de transformar el árbol de sintaxis: esto hace
que escribir una macro procedimental sea más cómodo. El código de la función
exterior (en este caso, `hello_macro_derive`) será el mismo para casi todos los
crates de macros procedimentales que veas o crees. El código que especifiques en
el cuerpo de la función interna (en este caso, `impl_hello_macro`) será distinto
según el propósito de tu macro procedimental.

Hemos presentado tres crates nuevos: `proc_macro`, [`syn`][syn]<!-- ignore --> y
[`quote`][quote]<!-- ignore -->. El crate `proc_macro` viene con Rust, así que no
necesitábamos añadirlo a las dependencias de _Cargo.toml_. El crate `proc_macro`
es la API del compilador que nos permite leer y manipular código Rust desde
nuestro código.

El crate `syn` analiza sintácticamente código Rust a partir de una cadena y lo
convierte en una estructura de datos sobre la que podemos operar. El crate
`quote` convierte las estructuras de datos de `syn` de nuevo en código Rust.
Estos crates simplifican mucho el análisis sintáctico de cualquier tipo de código
Rust que queramos manejar: escribir un analizador sintáctico completo para código
Rust no es una tarea sencilla.

Se llamará a la función `hello_macro_derive` cuando quien use nuestra biblioteca
especifique `#[derive(HelloMacro)]` en un tipo. Esto es posible porque hemos
anotado aquí la función `hello_macro_derive` con `proc_macro_derive` y hemos
especificado el nombre `HelloMacro`, que coincide con el nombre de nuestro trait;
esta es la convención que siguen la mayoría de las macros procedimentales.

La función `hello_macro_derive` primero convierte la entrada `input`, que es un
`TokenStream`, en una estructura de datos que después podamos interpretar y sobre
la que podamos operar. Aquí es donde entra en juego `syn`. La función `parse` de
`syn` recibe un `TokenStream` y devuelve una estructura `DeriveInput` que
representa el código Rust analizado. El listado 20-41 muestra las partes
relevantes de la estructura `DeriveInput` que obtenemos al analizar la cadena
`struct Pancakes;`.

<Listing number="20-41" caption="La instancia de `DeriveInput` que obtenemos al analizar el código que tiene el atributo de la macro en el listado 20-37">

```rust,ignore
DeriveInput {
    // --snip--

    ident: Ident {
        ident: "Pancakes",
        span: #0 bytes(95..103)
    },
    data: Struct(
        DataStruct {
            struct_token: Struct,
            fields: Unit,
            semi_token: Some(
                Semi
            )
        }
    )
}
```

</Listing>

Los campos de esta estructura muestran que el código Rust que hemos analizado
es una estructura unitaria cuyo `ident` (_identifier_, es decir, el nombre) es
`Pancakes`. Hay más campos en esta estructura para describir todo tipo de código
Rust; consulta la [documentación de `syn` para `DeriveInput`][syn-docs] para
obtener más información.

Pronto definiremos la función `impl_hello_macro`, que es donde construiremos el
nuevo código Rust que queremos incluir. Pero antes de hacerlo, ten en cuenta que
la salida de nuestra macro `derive` también es un `TokenStream`. El `TokenStream`
devuelto se añade al código que escriben quienes usan nuestro crate, así que,
cuando compilen su crate, obtendrán la funcionalidad adicional que proporcionamos
en el `TokenStream` modificado.

Es posible que hayas observado que llamamos a `unwrap` para que la función
`hello_macro_derive` provoque un panic si la llamada a la función `syn::parse`
falla aquí. Es necesario que nuestra macro procedimental provoque un panic ante
los errores, porque las funciones `proc_macro_derive` deben devolver
`TokenStream` en lugar de `Result` para cumplir con la API de las macros
procedimentales. Hemos simplificado este ejemplo usando `unwrap`; en código de
producción, deberías proporcionar mensajes de error más específicos sobre qué
salió mal usando `panic!` o `expect`.

Ahora que tenemos el código para convertir el código Rust anotado de un
`TokenStream` en una instancia de `DeriveInput`, vamos a generar el código que
implementa el trait `HelloMacro` en el tipo anotado, como se muestra en el
listado 20-42.

<Listing number="20-42" file-name="hello_macro_derive/src/lib.rs" caption="Implementar el trait `HelloMacro` usando el código Rust analizado">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-42/hello_macro/hello_macro_derive/src/lib.rs:here}}
```

</Listing>

Con `ast.ident` obtenemos una instancia de la estructura `Ident` que contiene el
nombre (identificador) del tipo anotado. La estructura del listado 20-41 muestra
que, cuando ejecutamos la función `impl_hello_macro` sobre el código del listado
20-37, el `ident` que obtenemos tendrá el campo `ident` con el valor
`"Pancakes"`. Por lo tanto, la variable `name` del listado 20-42 contendrá una
instancia de la estructura `Ident` que, al imprimirse, será la cadena
`"Pancakes"`, el nombre de la estructura del listado 20-37.

La macro `quote!` nos permite definir el código Rust que queremos devolver. El
compilador espera algo distinto del resultado directo de la ejecución de la macro
`quote!`, así que tenemos que convertirlo en un `TokenStream`. Lo hacemos llamando
al método `into`, que consume esta representación intermedia y devuelve un valor
del tipo `TokenStream` requerido.

La macro `quote!` también ofrece mecanismos de plantillas muy interesantes:
podemos escribir `#name` y `quote!` lo sustituirá por el valor de la variable
`name`. Incluso puedes hacer repeticiones similares a las de las macros normales.
Consulta [la documentación del crate `quote`][quote-docs] para obtener una
introducción completa.

Queremos que nuestra macro procedimental genere una implementación de nuestro
trait `HelloMacro` para el tipo que el usuario anotó, lo que podemos obtener
usando `#name`. La implementación del trait tiene una única función
`hello_macro`, cuyo cuerpo contiene la funcionalidad que queremos proporcionar:
imprimir `Hello, Macro! My name is` y después el nombre del tipo anotado.

La macro `stringify!` que se usa aquí viene integrada en Rust. Toma una expresión
Rust, como `1 + 2`, y en tiempo de compilación convierte la expresión en un
literal de cadena, como `"1 + 2"`. Esto es distinto de `format!` o `println!`,
que son macros que evalúan la expresión y después convierten el resultado en un
`String`. Existe la posibilidad de que la entrada `#name` sea una expresión que
deba imprimirse literalmente, así que usamos `stringify!`. Usar `stringify!`
también ahorra una asignación de memoria al convertir `#name` en un literal de
cadena en tiempo de compilación.

En este punto, `cargo build` debería completarse correctamente tanto en
`hello_macro` como en `hello_macro_derive`. ¡Vamos a conectar estos crates con el
código del listado 20-37 para ver la macro procedimental en acción! Crea un nuevo
proyecto binario en tu directorio _projects_ con `cargo new pancakes`. Tenemos
que añadir `hello_macro` y `hello_macro_derive` como dependencias en el archivo
_Cargo.toml_ del crate `pancakes`. Si publicas tus versiones de `hello_macro` y
`hello_macro_derive` en [crates.io](https://crates.io/)<!-- ignore -->, serán
dependencias normales; si no, puedes especificarlas como dependencias de ruta
usando `path` de la siguiente manera:

```toml
{{#include ../listings/ch20-advanced-features/no-listing-21-pancakes/pancakes/Cargo.toml:6:8}}
```

Coloca el código del listado 20-37 en _src/main.rs_ y ejecuta `cargo run`:
debería imprimir `Hello, Macro! My name is Pancakes!`. La implementación del
trait `HelloMacro` procedente de la macro procedimental se incluyó sin que el
crate `pancakes` tuviera que implementarlo; `#[derive(HelloMacro)]` añadió la
implementación del trait.

A continuación, veamos en qué se diferencian los demás tipos de macros
procedimentales de las macros `derive` personalizadas.

### Macros de atributo {#attribute-like-macros}

Las macros de atributo son similares a las macros `derive` personalizadas, pero,
en lugar de generar código para el atributo `derive`, te permiten crear atributos
nuevos. También son más flexibles: `derive` solo funciona con estructuras y
enumeraciones; los atributos se pueden aplicar también a otros elementos, como
las funciones. Aquí tienes un ejemplo de uso de una macro de atributo.
Supongamos que tienes un atributo llamado `route` que anota funciones cuando usas
un framework de aplicaciones web:

```rust,ignore
#[route(GET, "/")]
fn index() {
```

El framework definiría este atributo `#[route]` como una macro procedimental. La
firma de la función de definición de la macro sería así:

```rust,ignore
#[proc_macro_attribute]
pub fn route(attr: TokenStream, item: TokenStream) -> TokenStream {
```

Aquí tenemos dos parámetros de tipo `TokenStream`. El primero corresponde al
contenido del atributo: la parte `GET, "/"`. El segundo es el cuerpo del elemento
al que se adjunta el atributo: en este caso, `fn index() {}` y el resto del
cuerpo de la función.

Aparte de eso, las macros de atributo funcionan igual que las macros `derive`
personalizadas: creas un crate con el tipo de crate `proc-macro` e implementas
una función que genera el código que quieres.

### Macros similares a función {#function-like-macros}

Las macros similares a función definen macros que parecen llamadas a funciones.
Al igual que las macros `macro_rules!`, son más flexibles que las funciones; por
ejemplo, pueden aceptar un número desconocido de argumentos. Sin embargo, las
macros `macro_rules!` solo se pueden definir con la sintaxis de coincidencia de
patrones que analizamos antes en la sección [«Macros declarativas para metaprogramación
general»][decl]<!-- ignore -->. Las macros similares a función reciben un
parámetro `TokenStream`, y su definición manipula ese `TokenStream` con código
Rust, igual que los otros dos tipos de macros procedimentales. Un ejemplo de
macro similar a función es una macro `sql!` que podría llamarse así:

```rust,ignore
let sql = sql!(SELECT * FROM posts WHERE id=1);
```

Esta macro analizaría la sentencia SQL que contiene y comprobaría que su sintaxis
es correcta, un procesamiento mucho más complejo de lo que puede hacer una macro
`macro_rules!`. La macro `sql!` se definiría así:

```rust,ignore
#[proc_macro]
pub fn sql(input: TokenStream) -> TokenStream {
```

Esta definición es similar a la firma de la macro `derive` personalizada:
recibimos los tokens que están dentro de los paréntesis y devolvemos el código
que queríamos generar.

## Resumen {#summary}

¡Uf! Ahora tienes en tu caja de herramientas algunas características de Rust que
probablemente no usarás a menudo, pero sabrás que están disponibles en
circunstancias muy concretas. Hemos presentado varios temas complejos para que,
cuando te los encuentres en las sugerencias de los mensajes de error o en el
código de otras personas, puedas reconocer estos conceptos y esta sintaxis. Usa
este capítulo como referencia para orientarte hacia las soluciones.

A continuación, pondremos en práctica todo lo que hemos analizado a lo largo del
libro y haremos un proyecto más.

[ref]: ../reference/macros-by-example.html
[tlborm]: https://veykril.github.io/tlborm/
[syn]: https://crates.io/crates/syn
[quote]: https://crates.io/crates/quote
[syn-docs]: https://docs.rs/syn/2.0/syn/struct.DeriveInput.html
[quote-docs]: https://docs.rs/quote
[decl]: #declarative-macros-with-macro_rules-for-general-metaprogramming
