## Refutabilidad: si un patrón puede no coincidir {#refutability-whether-a-pattern-might-fail-to-match}

Los patrones se presentan de dos formas: refutables e irrefutables. Los patrones
que coinciden con cualquier valor posible son _irrefutables_. Un ejemplo sería
`x` en la sentencia `let x = 5;`, porque `x` coincide con cualquier cosa y, por
lo tanto, no puede dejar de coincidir. Los patrones que pueden no coincidir con
algún valor posible son _refutables_. Un ejemplo sería `Some(x)` en la expresión
`if let Some(x) = a_value`, porque si el valor de la variable `a_value` es `None`
en lugar de `Some`, el patrón `Some(x)` no coincidirá.

Los parámetros de funciones, las sentencias `let` y los bucles `for` solo pueden
aceptar patrones irrefutables, porque el programa no puede hacer nada
significativo cuando los valores no coinciden. Las expresiones `if let` y `while
let`, y la sentencia `let...else`, aceptan patrones refutables e irrefutables,
pero el compilador advierte contra los patrones irrefutables porque, por
definición, están pensados para manejar un posible fallo: la funcionalidad de un
condicional reside en su capacidad de comportarse de forma distinta según si
tiene éxito o falla.

En general, no deberías tener que preocuparte por la distinción entre patrones
refutables e irrefutables; sin embargo, sí necesitas estar familiarizado con el
concepto de refutabilidad para que puedas responder cuando lo veas en un mensaje
de error. En esos casos, tendrás que cambiar el patrón o la construcción con la
que lo estás usando, según el comportamiento que pretenda el código.

Veamos un ejemplo de lo que ocurre cuando intentamos usar un patrón refutable
donde Rust requiere un patrón irrefutable, y viceversa. El listado 19-8 muestra
una sentencia `let`, pero para el patrón hemos especificado `Some(x)`, un patrón
refutable. Como puedes imaginar, este código no compilará.

<Listing number="19-8" caption="Intentar usar un patrón refutable con `let`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-08/src/main.rs:here}}
```

</Listing>

Si `some_option_value` fuera un valor `None`, no coincidiría con el patrón
`Some(x)`, lo que significa que el patrón es refutable. Sin embargo, la sentencia
`let` solo puede aceptar un patrón irrefutable porque no hay nada válido que el
código pueda hacer con un valor `None`. En tiempo de compilación, Rust se
quejará de que hemos intentado usar un patrón refutable donde se requiere un
patrón irrefutable:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-08/output.txt}}
```

Como no cubrimos (¡ni podíamos cubrir!) todos los valores válidos con el patrón
`Some(x)`, Rust produce, con razón, un error del compilador.

Si tenemos un patrón refutable donde se necesita un patrón irrefutable, podemos
solucionarlo cambiando el código que usa el patrón: en lugar de usar `let`,
podemos usar `let...else`. Entonces, si el patrón no coincide, el código entre
llaves manejará el valor. El listado 19-9 muestra cómo corregir el código del
listado 19-8.

<Listing number="19-9" caption="Usar `let...else` y un bloque con patrones refutables en lugar de `let`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-09/src/main.rs:here}}
```

</Listing>

¡Hemos dado una salida al código! Este código es perfectamente válido, aunque
significa que no podemos usar un patrón irrefutable sin recibir una advertencia.
Si le damos a `let...else` un patrón que siempre coincide, como `x`, tal como
se muestra en el listado 19-10, el compilador emitirá una advertencia.

<Listing number="19-10" caption="Intentar usar un patrón irrefutable con `let...else`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-10/src/main.rs:here}}
```

</Listing>

Rust se queja de que no tiene sentido usar `let...else` con un patrón
irrefutable, porque nunca se alcanzará el `else`:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-10/output.txt}}
```

Por esta razón, las ramas de `match` deben usar patrones refutables, excepto la
última, que debe coincidir con cualquier valor restante mediante un patrón
irrefutable. Rust nos permite usar un patrón irrefutable en un `match` con una
sola rama, pero esta sintaxis no es especialmente útil y podría sustituirse por
una sentencia `let` más simple.

Ahora que sabes dónde usar patrones y la diferencia entre patrones refutables e
irrefutables, veamos toda la sintaxis que podemos usar para crear patrones.
