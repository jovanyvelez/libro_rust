<!-- Old headings. Do not remove or links may break. -->

<a id="the-match-control-flow-operator"></a>

## La construcción de control de flujo `match` {#the-match-control-flow-construct}

Rust tiene una construcción de control de flujo extremadamente potente llamada
`match` que te permite comparar un valor con una serie de patrones y luego
ejecutar código según qué patrón coincida. Los patrones pueden estar formados
por valores literales, nombres de variables, comodines y muchas otras cosas; el
[capítulo 19][ch19-00-patterns]<!-- ignore --> cubre todos los distintos tipos
de patrones y lo que hacen. La potencia de `match` proviene de la expresividad
de los patrones y del hecho de que el compilador confirma que se manejan todos
los casos posibles.

Piensa en una expresión `match` como una máquina clasificadora de monedas: las
monedas se deslizan por una pista con agujeros de distintos tamaños, y cada
moneda cae por el primer agujero que encuentra en el que encaja. Del mismo
modo, los valores pasan por cada patrón de un `match`, y cuando el valor
«encaja» en el primer patrón, cae en el bloque de código asociado para usarse
durante la ejecución.

Hablando de monedas, ¡usémoslas como ejemplo con `match`! Podemos escribir una
función que tome una moneda estadounidense desconocida y, de forma similar a la
máquina clasificadora, determine de qué moneda se trata y devuelva su valor en
centavos, como se muestra en el listado 6-3.

<Listing number="6-3" caption="Una enumeración y una expresión `match` que tiene las variantes de la enumeración como patrones">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-03/src/main.rs:here}}
```

</Listing>

Desglosemos el `match` de la función `value_in_cents`. Primero escribimos la
palabra clave `match` seguida de una expresión, que en este caso es el valor
`coin`. Esto parece muy similar a una expresión condicional usada con `if`,
pero hay una gran diferencia: con `if`, la condición debe evaluarse a un valor
booleano, pero aquí puede ser de cualquier tipo. El tipo de `coin` en este
ejemplo es la enumeración `Coin` que definimos en la primera línea.

A continuación están las ramas de `match`. Una rama tiene dos partes: un patrón
y algo de código. La primera rama tiene un patrón que es el valor `Coin::Penny`
y luego el operador `=>` que separa el patrón del código que se ejecutará. El
código en este caso es simplemente el valor `1`. Cada rama se separa de la
siguiente con una coma.

Cuando se ejecuta la expresión `match`, compara el valor resultante con el
patrón de cada rama, en orden. Si un patrón coincide con el valor, se ejecuta
el código asociado a ese patrón. Si el patrón no coincide con el valor, la
ejecución continúa con la siguiente rama, de forma muy parecida a como ocurre
en una máquina clasificadora de monedas. Podemos tener tantas ramas como
necesitemos: en el listado 6-3, nuestro `match` tiene cuatro ramas.

El código asociado a cada rama es una expresión, y el valor resultante de la
expresión en la rama que coincide es el valor que se devuelve para toda la
expresión `match`.

Normalmente no usamos llaves si el código de la rama de `match` es corto, como
en el listado 6-3, donde cada rama solo devuelve un valor. Si quieres ejecutar
varias líneas de código en una rama de `match`, debes usar llaves, y la coma
que sigue a la rama es entonces opcional. Por ejemplo, el siguiente código
imprime «Lucky penny!» cada vez que se llama al método con un `Coin::Penny`,
pero sigue devolviendo el último valor del bloque, `1`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-08-match-arm-multiple-lines/src/main.rs:here}}
```

### Patrones que se enlazan a valores {#patterns-that-bind-to-values}

Otra característica útil de las ramas de `match` es que pueden enlazarse a las
partes de los valores que coinciden con el patrón. Así es como podemos extraer
valores de las variantes de una enumeración.

Como ejemplo, cambiemos una de las variantes de nuestra enumeración para que
contenga datos. De 1999 a 2008, la Casa de la Moneda de Estados Unidos acuñó
monedas de 25 centavos con un diseño distinto para cada uno de los 50 estados
en una de sus caras. Ninguna otra moneda tuvo diseños de estados, así que solo
las monedas de 25 centavos tienen este valor adicional. Podemos añadir esta
información a nuestra `enum` cambiando la variante `Quarter` para que incluya
un valor `UsState` almacenado dentro, lo cual hemos hecho en el listado 6-4.

<Listing number="6-4" caption="Una enumeración `Coin` en la que la variante `Quarter` también contiene un valor `UsState`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-04/src/main.rs:here}}
```

</Listing>

Imaginemos que un amigo está intentando coleccionar las monedas de 25 centavos
de los 50 estados. Mientras clasificamos nuestro cambio suelto por tipo de
moneda, también diremos en voz alta el nombre del estado asociado a cada moneda
de 25 centavos, para que, si es una que nuestro amigo no tiene, pueda añadirla
a su colección.

En la expresión `match` de este código, añadimos una variable llamada `state`
al patrón que coincide con los valores de la variante `Coin::Quarter`. Cuando
coincide un `Coin::Quarter`, la variable `state` se enlazará con el valor del
estado de esa moneda de 25 centavos. Después, podemos usar `state` en el código
de esa rama, así:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-09-variable-in-pattern/src/main.rs:here}}
```

Si llamáramos a `value_in_cents(Coin::Quarter(UsState::Alaska))`, `coin` sería
`Coin::Quarter(UsState::Alaska)`. Cuando comparamos ese valor con cada una de
las ramas de `match`, ninguna coincide hasta que llegamos a
`Coin::Quarter(state)`. En ese punto, el enlace de `state` será el valor
`UsState::Alaska`. Después podemos usar ese enlace en la expresión `println!`,
obteniendo así el valor del estado interno de la variante `Quarter` de la
enumeración `Coin`.

<!-- Old headings. Do not remove or links may break. -->

<a id="matching-with-optiont"></a>

### El patrón `match` de `Option<T>` {#the-optiont-match-pattern}

En la sección anterior queríamos obtener el valor `T` interno del caso `Some`
cuando usábamos `Option<T>`; ¡también podemos manejar `Option<T>` usando
`match`, como hicimos con la enumeración `Coin`! En lugar de comparar monedas,
compararemos las variantes de `Option<T>`, pero la forma en que funciona la
expresión `match` sigue siendo la misma.

Supongamos que queremos escribir una función que tome un `Option<i32>` y, si
hay un valor dentro, le sume 1 a ese valor. Si no hay un valor dentro, la
función debe devolver el valor `None` y no intentar realizar ninguna operación.

Esta función es muy fácil de escribir gracias a `match`, y se verá como en el
listado 6-5.

<Listing number="6-5" caption="Una función que usa una expresión `match` sobre un `Option<i32>`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:here}}
```

</Listing>

Examinemos con más detalle la primera ejecución de `plus_one`. Cuando llamamos
a `plus_one(five)`, la variable `x` en el cuerpo de `plus_one` tendrá el valor
`Some(5)`. Después comparamos ese valor con cada rama de `match`:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:first_arm}}
```

El valor `Some(5)` no coincide con el patrón `None`, así que continuamos con la
siguiente rama:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:second_arm}}
```

¿Coincide `Some(5)` con `Some(i)`? ¡Sí! Tenemos la misma variante. La `i` se
enlaza con el valor contenido en `Some`, así que `i` toma el valor `5`. Después
se ejecuta el código de la rama de `match`, así que sumamos 1 al valor de `i` y
creamos un nuevo valor `Some` con nuestro total, `6`, dentro.

Ahora consideremos la segunda llamada a `plus_one` en el listado 6-5, donde `x`
es `None`. Entramos en el `match` y comparamos con la primera rama:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:first_arm}}
```

¡Coincide! No hay ningún valor al que sumar, así que el programa se detiene y
devuelve el valor `None` a la derecha de `=>`. Como la primera rama coincidió,
no se comparan las demás.

Combinar `match` y enumeraciones es útil en muchas situaciones. Verás este
patrón a menudo en el código Rust: hacer `match` con una enumeración, enlazar
una variable a los datos internos y luego ejecutar código basado en ello. Al
principio es un poco complicado, pero una vez que te acostumbras, desearás
tenerlo en todos los lenguajes. Siempre está entre los favoritos de quienes lo
usan.

### Las coincidencias son exhaustivas {#matches-are-exhaustive}

Hay otro aspecto de `match` que debemos tratar: los patrones de las ramas deben
cubrir todas las posibilidades. Considera esta versión de nuestra función
`plus_one`, que tiene un error y no compilará:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-10-non-exhaustive-match/src/main.rs:here}}
```

No manejamos el caso `None`, así que este código provocará un error. Por
suerte, es un error que Rust sabe detectar. Si intentamos compilar este código,
obtendremos este error:

```console
{{#include ../listings/ch06-enums-and-pattern-matching/no-listing-10-non-exhaustive-match/output.txt}}
```

¡Rust sabe que no cubrimos todos los casos posibles e incluso sabe qué patrón
olvidamos! Las coincidencias en Rust son _exhaustivas_: debemos agotar hasta la
última posibilidad para que el código sea válido. Especialmente en el caso de
`Option<T>`, cuando Rust nos impide olvidar manejar explícitamente el caso
`None`, nos protege de suponer que tenemos un valor cuando podríamos tener
null, haciendo así imposible el error de mil millones de dólares que comentamos
antes.

### Patrones de captura general y el marcador de posición `_` {#catch-all-patterns-and-the-_-placeholder}

Con las enumeraciones, también podemos realizar acciones especiales para unos
pocos valores concretos, pero para todos los demás valores realizar una acción
predeterminada. Imagina que estamos implementando un juego en el que, si sacas
un 3 al lanzar un dado, tu jugador no se mueve, sino que obtiene un nuevo
sombrero elegante. Si sacas un 7, tu jugador pierde un sombrero elegante. Para
todos los demás valores, tu jugador avanza ese número de casillas en el
tablero. Aquí tienes un `match` que implementa esa lógica, con el resultado del
lanzamiento del dado codificado directamente en lugar de ser un valor aleatorio,
y toda la demás lógica representada por funciones sin cuerpo, porque
implementarlas de verdad queda fuera del alcance de este ejemplo:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-15-binding-catchall/src/main.rs:here}}
```

Para las dos primeras ramas, los patrones son los valores literales `3` y `7`.
Para la última rama, que cubre todos los demás valores posibles, el patrón es
la variable a la que hemos llamado `other`. El código que se ejecuta para la
rama `other` usa la variable pasándola a la función `move_player`.

Este código compila, aunque no hemos enumerado todos los valores posibles que
puede tener un `u8`, porque el último patrón coincidirá con todos los valores
que no estén enumerados específicamente. Este patrón de captura general cumple
el requisito de que `match` sea exhaustivo. Ten en cuenta que tenemos que poner
la rama de captura general al final porque los patrones se evalúan en orden. Si
hubiéramos puesto la rama de captura general antes, las demás ramas nunca se
ejecutarían, así que Rust nos avisará si añadimos ramas después de una de
captura general.

Rust también tiene un patrón que podemos usar cuando queremos una captura
general pero no queremos _usar_ el valor del patrón de captura general: `_` es
un patrón especial que coincide con cualquier valor y no se enlaza con ese
valor. Esto le dice a Rust que no vamos a usar el valor, así que Rust no nos
avisará de una variable sin usar.

Cambiemos las reglas del juego: ahora, si sacas cualquier cosa que no sea un 3
o un 7, debes volver a lanzar. Ya no necesitamos usar el valor de captura
general, así que podemos cambiar nuestro código para usar `_` en lugar de la
variable llamada `other`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-16-underscore-catchall/src/main.rs:here}}
```

Este ejemplo también cumple el requisito de exhaustividad porque estamos
ignorando explícitamente todos los demás valores en la última rama; no hemos
olvidado nada.

Por último, cambiaremos las reglas del juego una vez más para que no ocurra
nada más en tu turno si sacas cualquier cosa que no sea un 3 o un 7. Podemos
expresarlo usando el valor unitario (el tipo tupla vacío que mencionamos en la
sección [«El tipo tupla»][tuples]<!-- ignore -->) como el código que acompaña
a la rama `_`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-17-underscore-unit/src/main.rs:here}}
```

Aquí le decimos a Rust explícitamente que no vamos a usar ningún otro valor que
no coincida con un patrón en una rama anterior, y que no queremos ejecutar
ningún código en este caso.

Hay más sobre patrones y coincidencia que trataremos en el [capítulo
19][ch19-00-patterns]<!-- ignore -->. Por ahora, pasaremos a la sintaxis
`if let`, que puede ser útil en situaciones en las que la expresión `match` es
un poco verbosa.

[tuples]: ch03-02-data-types.html#the-tuple-type
[ch19-00-patterns]: ch19-00-patterns.html
