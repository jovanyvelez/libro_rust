## Definir una enumeración {#defining-an-enum}

Mientras que las estructuras te permiten agrupar campos y datos relacionados,
como un `Rectangle` con su `width` y su `height`, las enumeraciones te permiten
decir que un valor es uno de un conjunto posible de valores. Por ejemplo,
podríamos querer decir que `Rectangle` es una de un conjunto de formas posibles
que también incluye `Circle` y `Triangle`. Para ello, Rust nos permite
codificar estas posibilidades como una enumeración.

Veamos una situación que podríamos querer expresar en código y por qué las
enumeraciones son útiles y más apropiadas que las estructuras en este caso.
Supongamos que necesitamos trabajar con direcciones IP. Actualmente se usan dos
estándares principales para las direcciones IP: la versión cuatro y la versión
seis. Como estas son las únicas posibilidades de dirección IP que nuestro
programa encontrará, podemos _enumerar_ todas las variantes posibles, y de ahí
proviene el nombre «enumeración».

Cualquier dirección IP puede ser una dirección de la versión cuatro o de la
versión seis, pero no ambas a la vez. Esa propiedad de las direcciones IP hace
que la estructura de datos de enumeración sea apropiada, porque un valor de
enumeración solo puede ser una de sus variantes. Tanto las direcciones de la
versión cuatro como las de la versión seis siguen siendo, fundamentalmente,
direcciones IP, así que deben tratarse como el mismo tipo cuando el código
maneja situaciones que se aplican a cualquier tipo de dirección IP.

Podemos expresar este concepto en código definiendo una enumeración
`IpAddrKind` y enumerando los tipos posibles que puede tener una dirección IP,
`V4` y `V6`. Estas son las variantes de la enumeración:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:def}}
```

`IpAddrKind` es ahora un tipo de datos personalizado que podemos usar en otras
partes de nuestro código.

### Valores de enumeración {#enum-values}

Podemos crear instancias de cada una de las dos variantes de `IpAddrKind` así:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:instance}}
```

Observa que las variantes de la enumeración se encuentran en el espacio de
nombres de su identificador, y usamos el operador de doble dos puntos para
separar ambos. Esto es útil
porque ahora tanto `IpAddrKind::V4` como `IpAddrKind::V6` son del mismo tipo:
`IpAddrKind`. Después podemos, por ejemplo, definir una función que acepte
cualquier `IpAddrKind`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:fn}}
```

Y podemos llamar a esta función con cualquiera de las dos variantes:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:fn_call}}
```

Usar enumeraciones tiene aún más ventajas. Si pensamos un poco más en nuestro
tipo de dirección IP, por ahora no tenemos forma de almacenar los _datos_
reales de la dirección IP; solo sabemos de qué _tipo_ es. Dado que acabas de
aprender sobre estructuras en el capítulo 5, puede que te sientas tentado a
abordar este problema con estructuras, como se muestra en el listado 6-1.

<Listing number="6-1" caption="Almacenar los datos y la variante `IpAddrKind` de una dirección IP usando una `struct`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-01/src/main.rs:here}}
```

</Listing>

Aquí hemos definido una estructura `IpAddr` que tiene dos campos: un campo
`kind` de tipo `IpAddrKind` (la enumeración que definimos antes) y un campo
`address` de tipo `String`. Tenemos dos instancias de esta estructura. La
primera es `home`, y tiene el valor `IpAddrKind::V4` como su `kind`, con los
datos de dirección asociados `127.0.0.1`. La segunda instancia es `loopback`.
Tiene la otra variante de `IpAddrKind` como valor de `kind`, `V6`, y tiene la
dirección `::1` asociada. Hemos usado una estructura para agrupar los valores
`kind` y `address`, así que ahora la variante está asociada con el valor.

Sin embargo, representar el mismo concepto usando solo una enumeración es más
conciso: en lugar de una enumeración dentro de una estructura, podemos poner
datos directamente en cada variante de la enumeración. Esta nueva definición
de la enumeración `IpAddr` dice que tanto la variante `V4` como la `V6`
tendrán valores `String` asociados:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-02-enum-with-data/src/main.rs:here}}
```

Adjuntamos datos directamente a cada variante de la enumeración, así que no
hace falta una estructura adicional. Aquí también es más fácil ver otro detalle
de cómo funcionan las enumeraciones: el nombre de cada variante que definimos
también se convierte en una función que construye una instancia de la
enumeración. Es decir, `IpAddr::V4()` es una llamada a función que toma un
argumento `String` y devuelve una instancia del tipo `IpAddr`. Esta función
constructora se define automáticamente como resultado de definir la
enumeración.

Hay otra ventaja de usar una enumeración en lugar de una estructura: cada
variante puede tener distintos tipos y cantidades de datos asociados. Las
direcciones IP de la versión cuatro siempre tendrán cuatro componentes
numéricos con valores entre 0 y 255. Si quisiéramos almacenar las direcciones
`V4` como cuatro valores `u8` pero seguir expresando las direcciones `V6` como
un único valor `String`, no podríamos hacerlo con una estructura. Las
enumeraciones manejan este caso con facilidad:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-03-variants-with-different-data/src/main.rs:here}}
```

Hemos mostrado varias formas distintas de definir estructuras de datos para
almacenar direcciones IP de la versión cuatro y de la versión seis. Sin
embargo, resulta que querer almacenar direcciones IP y codificar de qué tipo
son es tan común que [¡la biblioteca estándar tiene una definición que podemos
usar!][IpAddr]<!-- ignore --> Veamos cómo define la biblioteca estándar
`IpAddr`. Tiene exactamente la enumeración y las variantes que hemos definido y
usado, pero incorpora los datos de la dirección dentro de las variantes en
forma de dos estructuras distintas, que se definen de manera diferente para
cada variante:

```rust
struct Ipv4Addr {
    // --snip--
}

struct Ipv6Addr {
    // --snip--
}

enum IpAddr {
    V4(Ipv4Addr),
    V6(Ipv6Addr),
}
```

Este código ilustra que puedes poner cualquier tipo de datos dentro de una
variante de enumeración: cadenas de texto, tipos numéricos o estructuras, por
ejemplo. ¡Incluso puedes incluir otra enumeración! Además, los tipos de la
biblioteca estándar a menudo no son mucho más complicados que lo que podrías
crear tú.

Ten en cuenta que, aunque la biblioteca estándar contiene una definición de
`IpAddr`, podemos seguir creando y usando nuestra propia definición sin
conflictos porque no hemos traído la definición de la biblioteca estándar a
nuestro ámbito. Hablaremos más sobre traer tipos al ámbito en el capítulo 7.

Veamos otro ejemplo de enumeración en el listado 6-2: esta tiene una amplia
variedad de tipos incorporados en sus variantes.

<Listing number="6-2" caption="Una enumeración `Message` cuyas variantes almacenan distintas cantidades y tipos de valores">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-02/src/main.rs:here}}
```

</Listing>

Esta enumeración tiene cuatro variantes con tipos distintos:

- `Quit`: no tiene ningún dato asociado
- `Move`: tiene campos con nombre, como una estructura
- `Write`: incluye un único `String`
- `ChangeColor`: incluye tres valores `i32`

Definir una enumeración con variantes como las del listado 6-2 es similar a
definir varias estructuras diferentes, solo que la enumeración no usa la
palabra clave `struct` y todas las variantes se agrupan bajo el tipo `Message`.
Las siguientes estructuras podrían contener los mismos datos que contienen las
variantes de la enumeración anterior:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-04-structs-similar-to-message-enum/src/main.rs:here}}
```

Pero si usáramos las distintas estructuras, cada una de las cuales tiene su
propio tipo, no podríamos definir con tanta facilidad una función que acepte
cualquiera de estos tipos de mensajes como podemos hacerlo con la enumeración
`Message` definida en el listado 6-2, que es un único tipo.

Hay una similitud más entre enumeraciones y estructuras: igual que podemos
definir métodos en estructuras usando `impl`, también podemos definir métodos
en enumeraciones. Aquí tienes un método llamado `call` que podríamos definir en
nuestra enumeración `Message`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-05-methods-on-enums/src/main.rs:here}}
```

El cuerpo del método usaría `self` para obtener el valor sobre el que llamamos
al método. En este ejemplo, hemos creado una variable `m` que tiene el valor
`Message::Write(String::from("hello"))`, y eso es lo que será `self` en el
cuerpo del método `call` cuando se ejecute `m.call()`.

Veamos otra enumeración de la biblioteca estándar muy común y útil: `Option`.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-option-enum-and-its-advantages-over-null-values"></a>

### La enumeración `Option` {#the-option-enum}

Esta sección explora un caso práctico de `Option`, que es otra enumeración
definida por la biblioteca estándar. El tipo `Option` codifica el escenario tan
común en el que un valor podría ser algo o podría ser nada.

Por ejemplo, si solicitas el primer elemento de una lista no vacía, obtendrías
un valor. Si solicitas el primer elemento de una lista vacía, no obtendrías
nada. Expresar este concepto en términos del sistema de tipos significa que el
compilador puede comprobar si has manejado todos los casos que deberías
manejar; esta funcionalidad puede prevenir errores extremadamente comunes en
otros lenguajes de programación.

El diseño de lenguajes de programación a menudo se concibe en términos de qué
características incluyes, pero las características que excluyes también
importan. Rust no tiene la característica null que tienen muchos otros
lenguajes. _Null_ es un valor que significa que no hay ningún valor. En los
lenguajes con null, las variables siempre pueden estar en uno de dos estados:
null o no null.

En su presentación de 2009 «Null References: The Billion Dollar Mistake», Tony
Hoare, el inventor de null, dijo lo siguiente:

> Lo llamo mi error de mil millones de dólares. En aquel momento, estaba
> diseñando el primer sistema de tipos integral para referencias en un lenguaje
> orientado a objetos. Mi objetivo era garantizar que todo uso de referencias
> fuera absolutamente seguro, con comprobaciones realizadas automáticamente por
> el compilador. Pero no pude resistir la tentación de incluir una referencia
> null, simplemente porque era muy fácil de implementar. Esto ha provocado
> innumerables errores, vulnerabilidades y fallos del sistema, que
> probablemente han causado mil millones de dólares en dolor y daños en los
> últimos cuarenta años.

El problema con los valores null es que, si intentas usar un valor null como
si fuera un valor no null, obtendrás algún tipo de error. Como esta propiedad
de null o no null está muy extendida, es extremadamente fácil cometer este
tipo de error.

Sin embargo, el concepto que null intenta expresar sigue siendo útil: un null
es un valor que actualmente no es válido o está ausente por algún motivo.

El problema no está realmente en el concepto, sino en la implementación
concreta. Por eso, Rust no tiene null, pero sí tiene una enumeración que puede
codificar el concepto de que un valor esté presente o ausente. Esta enumeración
es `Option<T>`, y la [biblioteca estándar la define][option]<!-- ignore --> de
la siguiente manera:

```rust
enum Option<T> {
    None,
    Some(T),
}
```

La enumeración `Option<T>` es tan útil que incluso está incluida en el
prelude; no necesitas traerla al ámbito explícitamente. Sus variantes también
están incluidas en el prelude: puedes usar `Some` y `None` directamente sin el
prefijo `Option::`. La enumeración `Option<T>` sigue siendo una enumeración
normal, y `Some(T)` y `None` siguen siendo variantes del tipo `Option<T>`.

La sintaxis `<T>` es una característica de Rust de la que aún no hemos hablado.
Es un parámetro de tipo genérico, y trataremos los genéricos con más detalle en
el capítulo 10. Por ahora, lo único que necesitas saber es que `<T>` significa
que la variante `Some` de la enumeración `Option` puede contener un dato de
cualquier tipo, y que cada tipo concreto que se usa en lugar de `T` hace que el
tipo `Option<T>` en su conjunto sea un tipo distinto. Aquí tienes algunos
ejemplos de valores `Option` que contienen tipos numéricos y tipos `char`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-06-option-examples/src/main.rs:here}}
```

El tipo de `some_number` es `Option<i32>`. El tipo de `some_char` es
`Option<char>`, que es un tipo distinto. Rust puede inferir estos tipos porque
hemos especificado un valor dentro de la variante `Some`. Para `absent_number`,
Rust nos exige anotar el tipo `Option` completo: el compilador no puede inferir
el tipo que contendrá la variante `Some` correspondiente mirando solo un valor
`None`. Aquí le decimos a Rust que queremos que `absent_number` sea de tipo
`Option<i32>`.

Cuando tenemos un valor `Some`, sabemos que hay un valor presente, y el valor
está contenido en el `Some`. Cuando tenemos un valor `None`, en cierto sentido
significa lo mismo que null: no tenemos un valor válido. Entonces, ¿por qué
tener `Option<T>` es mejor que tener null?

En resumen, como `Option<T>` y `T` (donde `T` puede ser cualquier tipo) son
tipos distintos, el compilador no nos permitirá usar un valor `Option<T>` como
si fuera definitivamente un valor válido. Por ejemplo, este código no
compilará, porque intenta sumar un `i8` a un `Option<i8>`:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-07-cant-use-option-directly/src/main.rs:here}}
```

Si ejecutamos este código, obtenemos un mensaje de error como este:

```console
{{#include ../listings/ch06-enums-and-pattern-matching/no-listing-07-cant-use-option-directly/output.txt}}
```

¡Intenso! En efecto, este mensaje de error significa que Rust no entiende cómo
sumar un `i8` y un `Option<i8>`, porque son tipos distintos. Cuando tenemos un
valor de un tipo como `i8` en Rust, el compilador se asegurará de que siempre
tengamos un valor válido. Podemos continuar con confianza sin tener que
comprobar si hay null antes de usar ese valor. Solo cuando tenemos un
`Option<i8>` (o cualquier tipo de valor con el que estemos trabajando) debemos
preocuparnos por la posibilidad de no tener un valor, y el compilador se
asegurará de que manejemos ese caso antes de usar el valor.

En otras palabras, tienes que convertir un `Option<T>` en un `T` antes de poder
realizar operaciones de `T` con él. En general, esto ayuda a detectar uno de
los problemas más comunes con null: suponer que algo no es null cuando en
realidad sí lo es.

Eliminar el riesgo de suponer incorrectamente que un valor no es null te ayuda
a tener más confianza en tu código. Para tener un valor que pueda ser null,
debes optar por ello explícitamente haciendo que el tipo de ese valor sea
`Option<T>`. Después, cuando uses ese valor, debes manejar explícitamente el
caso en que el valor sea null. En todos los lugares donde un valor tenga un
tipo que no sea `Option<T>`, _puedes_ suponer con seguridad que el valor no es
null. Esta fue una decisión de diseño deliberada de Rust para limitar la
omnipresencia de null y aumentar la seguridad del código Rust.

Entonces, ¿cómo obtienes el valor `T` de una variante `Some` cuando tienes un
valor de tipo `Option<T>` para poder usar ese valor? La enumeración `Option<T>`
tiene una gran cantidad de métodos útiles en diversas situaciones; puedes
consultarlos en [su documentación][docs]<!-- ignore -->. Familiarizarte con los
métodos de `Option<T>` te resultará extremadamente útil en tu recorrido con
Rust.

En general, para usar un valor `Option<T>`, necesitas código que maneje cada
variante. Necesitas código que se ejecute solo cuando tengas un valor
`Some(T)`, y ese código puede usar el `T` interno. Necesitas otro código que se
ejecute solo si tienes un valor `None`, y ese código no tiene ningún valor `T`
disponible. La expresión `match` es una construcción de control de flujo que
hace exactamente esto cuando se usa con enumeraciones: ejecutará código
distinto según la variante de la enumeración que tenga, y ese código puede usar
los datos dentro del valor coincidente.

[IpAddr]: ../std/net/enum.IpAddr.html
[option]: ../std/option/enum.Option.html
[docs]: ../std/option/enum.Option.html
