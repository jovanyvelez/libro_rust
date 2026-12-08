## Control de flujo conciso con `if let` y `let...else` {#concise-control-flow-with-if-let-and-letelse}

La sintaxis `if let` te permite combinar `if` y `let` en una forma menos
verbosa de manejar valores que coinciden con un patrón mientras ignoras el
resto. Considera el programa del listado 6-6, que hace coincidir un valor
`Option<u8>` de la variable `config_max`, pero solo quiere ejecutar código si
el valor es la variante `Some`.

<Listing number="6-6" caption="Un `match` que solo se interesa por ejecutar código cuando el valor es `Some`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-06/src/main.rs:here}}
```

</Listing>

Si el valor es `Some`, imprimimos el valor de la variante `Some` enlazándolo
con la variable `max` del patrón. No queremos hacer nada con el valor `None`.
Para satisfacer la expresión `match`, tenemos que añadir `_ => ()` después de
procesar una sola variante, lo cual es código repetitivo molesto de añadir.

En su lugar, podríamos escribirlo de forma más breve usando `if let`. El
siguiente código se comporta igual que el `match` del listado 6-6:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-12-if-let/src/main.rs:here}}
```

La sintaxis `if let` toma un patrón y una expresión separados por un signo
igual. Funciona igual que un `match`, donde la expresión se pasa al `match` y
el patrón es su primera rama. En este caso, el patrón es `Some(max)`, y `max`
se enlaza con el valor dentro de `Some`. Después podemos usar `max` en el
cuerpo del bloque `if let` igual que usamos `max` en la rama de `match`
correspondiente. El código del bloque `if let` solo se ejecuta si el valor
coincide con el patrón.

Usar `if let` implica escribir menos, menos indentación y menos código
repetitivo. Sin embargo, pierdes la comprobación exhaustiva que impone `match`
para asegurar que no olvidas manejar ningún caso. Elegir entre `match` e
`if let` depende de lo que estés haciendo en tu situación concreta y de si
ganar concisión es un compromiso apropiado a cambio de perder la comprobación
exhaustiva.

En otras palabras, puedes pensar en `if let` como azúcar sintáctico para un
`match` que ejecuta código cuando el valor coincide con un patrón y luego
ignora todos los demás valores.

Podemos incluir un `else` con un `if let`. El bloque de código que acompaña al
`else` es el mismo que acompañaría al caso `_` en la expresión `match`
equivalente al `if let` y `else`. Recuerda la definición de la enumeración
`Coin` del listado 6-4, donde la variante `Quarter` también contenía un valor
`UsState`. Si quisiéramos contar todas las monedas que no son de 25 centavos
que vemos y, al mismo tiempo, anunciar el estado de las monedas de 25 centavos,
podríamos hacerlo con una expresión `match`, así:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-13-count-and-announce-match/src/main.rs:here}}
```

O podríamos usar una expresión `if let` y `else`, así:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-14-count-and-announce-if-let-else/src/main.rs:here}}
```

## Mantenerse en el «caso ideal» con `let...else` {#staying-on-the-happy-path-with-letelse}

El patrón común es realizar algún cálculo cuando un valor está presente y, en
caso contrario, devolver un valor predeterminado. Siguiendo con nuestro ejemplo
de monedas con un valor `UsState`, si quisiéramos decir algo divertido según la
antigüedad del estado que aparece en la moneda de 25 centavos, podríamos añadir
un método a `UsState` para comprobar la edad de un estado, así:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-07/src/main.rs:state}}
```

Después, podríamos usar `if let` para aplicar coincidencia de patrones al tipo
de moneda, introduciendo una variable `state` dentro del cuerpo de la condición,
como en el listado 6-7.

<Listing number="6-7" caption="Comprobar si un estado existía en 1900 usando condicionales anidados dentro de un `if let`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-07/src/main.rs:describe}}
```

</Listing>

Eso hace el trabajo, pero ha llevado la lógica al cuerpo de la sentencia
`if let`, y si el trabajo por hacer es más complicado, puede resultar difícil
seguir con exactitud cómo se relacionan las ramas de nivel superior. También
podríamos aprovechar que las expresiones producen un valor, ya sea para
producir el `state` desde el `if let` o para hacer un retorno anticipado, como
en el listado 6-8. (También podrías hacer algo similar con un `match`.)

<Listing number="6-8" caption="Usar `if let` para producir un valor o hacer un retorno anticipado">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-08/src/main.rs:describe}}
```

</Listing>

Sin embargo, ¡esto también resulta un poco molesto de seguir! Una rama del
`if let` produce un valor y la otra retorna desde la función por completo.

Para que este patrón común sea más agradable de expresar, Rust tiene
`let...else`. La sintaxis `let...else` toma un patrón a la izquierda y una
expresión a la derecha, de forma muy similar a `if let`, pero no tiene una rama
`if`, solo una rama `else`. Si el patrón coincide, enlaza el valor del patrón
en el ámbito externo. Si el patrón _no_ coincide, el programa fluye hacia la
rama `else`, que debe retornar desde la función.

En el listado 6-9 puedes ver cómo se ve el listado 6-8 cuando se usa
`let...else` en lugar de `if let`.

<Listing number="6-9" caption="Usar `let...else` para aclarar el flujo a través de la función">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-09/src/main.rs:describe}}
```

</Listing>

Observa que de esta forma se mantiene en el «caso ideal» en el cuerpo principal
de la función, sin tener un flujo de control significativamente distinto para
dos ramas, como ocurría con `if let`.

Si tienes una situación en la que tu programa tiene lógica demasiado verbosa
para expresarla con un `match`, recuerda que `if let` y `let...else` también
están en tu caja de herramientas de Rust.

## Resumen {#summary}

Ahora hemos visto cómo usar enumeraciones para crear tipos personalizados que
pueden ser uno de un conjunto de valores enumerados. Hemos mostrado cómo el
tipo `Option<T>` de la biblioteca estándar te ayuda a usar el sistema de tipos
para prevenir errores. Cuando los valores de enumeración contienen datos,
puedes usar `match` o `if let` para extraerlos y usarlos, según cuántos casos
necesites manejar.

Tus programas Rust ahora pueden expresar conceptos de tu dominio usando
estructuras y enumeraciones. Crear tipos personalizados para usar en tu API
garantiza la seguridad de tipos: el compilador se asegurará de que tus
funciones solo reciban valores del tipo que cada función espera.

Para proporcionar a tus usuarios una API bien organizada, fácil de usar y que
exponga exactamente lo que necesitarán, pasemos ahora a los módulos de Rust.
