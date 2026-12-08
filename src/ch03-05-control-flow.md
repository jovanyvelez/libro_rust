## Flujo de control {#control-flow}

La capacidad de ejecutar código dependiendo de si una condición es `true` y la
capacidad de ejecutar código repetidamente mientras una condición es `true` son
componentes básicos en la mayoría de los lenguajes de programación. Las
construcciones más comunes que te permiten controlar el flujo de ejecución
del código Rust son las expresiones `if` y los bucles.

### Expresiones `if` {#if-expressions}

Una expresión `if` te permite ramificar tu código según las condiciones.
Proporcionas una condición y luego indicas: «Si se cumple esta condición,
ejecuta este bloque de código. Si no se cumple, no ejecutes este bloque de
código».

Crea un proyecto nuevo llamado _branches_ en tu directorio _projects_ para
explorar la expresión `if`. En el archivo _src/main.rs_, introduce lo siguiente:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/src/main.rs}}
```

Todas las expresiones `if` empiezan con la palabra clave `if`, seguida de una
condición. En este caso, la condición comprueba si la variable `number` tiene un
valor menor que 5. Colocamos el bloque de código que se ejecutará si la condición
es `true` inmediatamente después de la condición, entre llaves. Los bloques de
código asociados con las condiciones de las expresiones `if` a veces se llaman
_ramas_, igual que las ramas de las expresiones `match` que analizamos en la
sección [«Comparación del intento con el número
secreto»][comparing-the-guess-to-the-secret-number]<!--
ignore --> del capítulo
2.

De forma opcional, también podemos incluir una expresión `else`, como hemos
decidido hacer aquí, para dar al programa un bloque de código alternativo que
ejecutar si la condición se evalúa como `false`. Si no proporcionas una expresión
`else` y la condición es `false`, el programa simplemente se saltará el bloque
`if` y pasará a la siguiente parte del código.

Prueba a ejecutar este código; deberías ver la siguiente salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/output.txt}}
```

Probemos a cambiar el valor de `number` por un valor que haga que la condición
sea `false` para ver qué ocurre:

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/src/main.rs:here}}
```

Ejecuta el programa de nuevo y observa la salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/output.txt}}
```

También vale la pena señalar que la condición de este código _debe_ ser un
`bool`. Si la condición no es un `bool`, obtendremos un error. Por ejemplo,
prueba a ejecutar el siguiente código:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/src/main.rs}}
```

Esta vez, la condición `if` se evalúa como el valor `3`, y Rust genera un error:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/output.txt}}
```

El error indica que Rust esperaba un `bool` pero recibió un entero. A diferencia
de lenguajes como Ruby y JavaScript, Rust no intentará convertir
automáticamente tipos no booleanos a booleanos. Debes ser explícito y
proporcionar siempre a `if` un booleano como condición. Por ejemplo, si queremos
que el bloque de código `if` se ejecute solo cuando un número no sea igual a
`0`, podemos cambiar la expresión `if` por la siguiente:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-29-if-not-equal-0/src/main.rs}}
```

Al ejecutar este código se imprimirá `number was something other than zero`.

#### Manejo de múltiples condiciones con `else if` {#handling-multiple-conditions-with-else-if}

Puedes usar varias condiciones combinando `if` y `else` en una expresión
`else if`. Por ejemplo:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/src/main.rs}}
```

Este programa tiene cuatro caminos posibles que puede seguir. Después de
ejecutarlo, deberías ver la siguiente salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/output.txt}}
```

Cuando se ejecuta este programa, comprueba cada expresión `if` por turnos y
ejecuta el primer cuerpo para el que la condición se evalúa como `true`. Ten en
cuenta que, aunque 6 es divisible por 2, no vemos la salida `number is divisible
by 2`, ni tampoco vemos el texto `number is not divisible by 4, 3, or 2` del
bloque `else`. Esto se debe a que Rust solo ejecuta el bloque de la primera
condición `true` y, una vez que encuentra una, ni siquiera comprueba las demás.

Usar demasiadas expresiones `else if` puede recargar tu código, así que, si
tienes más de una, quizá quieras refactorizarlo. El capítulo 6 describe una
potente construcción de ramificación de Rust llamada `match` para estos casos.

#### Uso de `if` en una sentencia `let` {#using-if-in-a-let-statement}

Como `if` es una expresión, podemos usarla en el lado derecho de una sentencia
`let` para asignar el resultado a una variable, como en el listado 3-2.

<Listing number="3-2" file-name="src/main.rs" caption="Asignación del resultado de una expresión `if` a una variable">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-02/src/main.rs}}
```

</Listing>

La variable `number` se enlazará con un valor basado en el resultado de la
expresión `if`. Ejecuta este código para ver qué ocurre:

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-02/output.txt}}
```

Recuerda que los bloques de código se evalúan como la última expresión que
contienen, y que los números por sí solos también son expresiones. En este caso,
el valor de toda la expresión `if` depende de qué bloque de código se ejecute.
Esto significa que los valores que pueden ser el resultado de cada rama del `if`
deben ser del mismo tipo; en el listado 3-2, los resultados de la rama `if` y de
la rama `else` eran enteros `i32`. Si los tipos no coinciden, como en el
siguiente ejemplo, obtendremos un error:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/src/main.rs}}
```

Cuando intentemos compilar este código, obtendremos un error. Las ramas `if` y
`else` tienen tipos de valor incompatibles, y Rust indica exactamente dónde
encontrar el problema en el programa:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/output.txt}}
```

La expresión del bloque `if` se evalúa como un entero, y la expresión del bloque
`else` se evalúa como una cadena. Esto no funcionará, porque las variables deben
tener un único tipo y Rust necesita saber con certeza, en tiempo de compilación,
qué tipo tiene la variable `number`. Conocer el tipo de `number` permite al
compilador verificar que el tipo es válido en todos los lugares donde usamos
`number`. Rust no podría hacerlo si el tipo de `number` solo se determinara en
tiempo de ejecución; el compilador sería más complejo y ofrecería menos
garantías sobre el código si tuviera que llevar la cuenta de varios tipos
hipotéticos para cada variable.

### Repetición con bucles {#repetition-with-loops}

A menudo resulta útil ejecutar un bloque de código más de una vez. Para esta
tarea, Rust proporciona varios _bucles_, que recorren el código del cuerpo del
bucle hasta el final y luego vuelven a empezar inmediatamente por el principio.
Para experimentar con los bucles, creemos un proyecto nuevo llamado _loops_.

Rust tiene tres tipos de bucles: `loop`, `while` y `for`. Probemos cada uno.

#### Repetición de código con `loop` {#repeating-code-with-loop}

La palabra clave `loop` le indica a Rust que ejecute un bloque de código una y
otra vez, ya sea para siempre o hasta que le digas explícitamente que se
detenga.

Como ejemplo, cambia el archivo _src/main.rs_ de tu directorio _loops_ para que
tenga este aspecto:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-loop/src/main.rs}}
```

Cuando ejecutemos este programa, veremos `again!` impreso una y otra vez de forma
continua hasta que detengamos el programa manualmente. La mayoría de las
terminales admiten el atajo de teclado <kbd>ctrl</kbd>-<kbd>C</kbd> para
interrumpir un programa atrapado en un bucle continuo. Pruébalo:

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-32-loop
cargo run
CTRL-C
-->

```console
$ cargo run
   Compiling loops v0.1.0 (file:///projects/loops)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.08s
     Running `target/debug/loops`
again!
again!
again!
again!
^Cagain!
```

El símbolo `^C` representa el lugar donde pulsaste <kbd>ctrl</kbd>-<kbd>C</kbd>.

Es posible que veas o no la palabra `again!` impresa después de `^C`, según
dónde estuviera el código en el bucle cuando recibió la señal de interrupción.

Afortunadamente, Rust también proporciona una forma de salir de un bucle
mediante código. Puedes colocar la palabra clave `break` dentro del bucle para
indicarle al programa cuándo debe dejar de ejecutarlo. Recuerda que hicimos esto
en el juego de adivinanzas, en la sección [«Salir después de un intento
correcto»][quitting-after-a-correct-guess]<!-- ignore
--> del capítulo 2, para
salir del programa cuando el usuario ganaba el juego al adivinar el número
correcto.

También usamos `continue` en el juego de adivinanzas, que dentro de un bucle
indica al programa que omita el código restante de esa iteración del bucle y pase
a la siguiente iteración.

#### Devolución de valores desde los bucles {#returning-values-from-loops}

Uno de los usos de un `loop` es reintentar una operación que sabes que podría
fallar, como comprobar si un hilo ha terminado su trabajo. También podrías
necesitar pasar el resultado de esa operación fuera del bucle al resto de tu
código. Para ello, puedes añadir el valor que quieres que se devuelva después de
la expresión `break` que usas para detener el bucle; ese valor se devolverá fuera
del bucle para que puedas usarlo, como se muestra aquí:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-33-return-value-from-loop/src/main.rs}}
```

Antes del bucle, declaramos una variable llamada `counter` y la inicializamos a
`0`. Luego declaramos una variable llamada `result` para guardar el valor
devuelto por el bucle. En cada iteración del bucle, sumamos `1` a la variable
`counter` y después comprobamos si `counter` es igual a `10`. Cuando lo es,
usamos la palabra clave `break` con el valor `counter * 2`. Después del bucle,
usamos un punto y coma para finalizar la sentencia que asigna el valor a
`result`. Por último, imprimimos el valor de `result`, que en este caso es `20`.

También puedes usar `return` desde dentro de un bucle. Mientras que `break` solo
sale del bucle actual, `return` siempre sale de la función actual.

<!-- Old headings. Do not remove or links may break. -->
<a id="loop-labels-to-disambiguate-between-multiple-loops"></a>

#### Desambiguación con etiquetas de bucle {#disambiguating-with-loop-labels}

Si tienes bucles dentro de bucles, `break` y `continue` se aplican al bucle más
interno en ese punto. De forma opcional, puedes especificar una _etiqueta de
bucle_ (*loop label*) en un bucle y luego usarla con `break` o `continue` para
indicar que esas palabras clave se aplican al bucle etiquetado en lugar del bucle
más interno. Las etiquetas de bucle deben empezar con una comilla simple. Aquí
tienes un ejemplo con dos bucles anidados:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/src/main.rs}}
```

El bucle externo tiene la etiqueta `'counting_up` y cuenta de 0 a 2. El bucle
interno, sin etiqueta, cuenta de 10 a 9. El primer `break`, que no especifica una
etiqueta, solo saldrá del bucle interno. La sentencia `break 'counting_up;`
saldrá del bucle externo. Este código imprime:

```console
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/output.txt}}
```

<!-- Old headings. Do not remove or links may break. -->
<a id="conditional-loops-with-while"></a>

#### Simplificación de los bucles condicionales con while {#streamlining-conditional-loops-with-while}

A menudo, un programa necesitará evaluar una condición dentro de un bucle.
Mientras la condición sea `true`, el bucle se ejecuta. Cuando la condición deja
de ser `true`, el programa llama a `break` y detiene el bucle. Es posible
implementar un comportamiento como este usando una combinación de `loop`, `if`,
`else` y `break`; si quieres, puedes probarlo ahora en un programa. Sin embargo,
este patrón es tan común que Rust tiene una construcción de lenguaje integrada
para él, llamada bucle `while`. En el listado 3-3 usamos `while` para ejecutar
el programa en un bucle tres veces, con una cuenta atrás cada vez, y después, al
terminar el bucle, imprimir un mensaje y salir.

<Listing number="3-3" file-name="src/main.rs" caption="Uso de un bucle `while` para ejecutar código mientras una condición se evalúa como `true`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-03/src/main.rs}}
```

</Listing>

Esta construcción elimina gran parte del anidamiento que sería necesario si
usaras `loop`, `if`, `else` y `break`, y es más clara. Mientras una condición se
evalúa como `true`, el código se ejecuta; de lo contrario, se sale del bucle.

#### Recorrido de una colección con `for` {#looping-through-a-collection-with-for}

Puedes optar por usar la construcción `while` para recorrer los elementos de una
colección, como un array. Por ejemplo, el bucle del listado 3-4 imprime cada
elemento del array `a`.

<Listing number="3-4" file-name="src/main.rs" caption="Recorrido de cada elemento de una colección con un bucle `while`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-04/src/main.rs}}
```

</Listing>

Aquí, el código recorre los elementos del array en orden ascendente. Empieza en
el índice `0` y luego itera hasta llegar al índice final del array (es decir,
hasta que `index < 5` deja de ser `true`). Al ejecutar este código se imprimirá
cada elemento del array:

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-04/output.txt}}
```

Los cinco valores del array aparecen en la terminal, como era de esperar. Aunque
`index` llegará en algún momento al valor `5`, el bucle deja de ejecutarse antes
de intentar obtener un sexto valor del array.

Sin embargo, este enfoque es propenso a errores; podríamos hacer que el programa
entre en *panic* (pánico) si el valor del índice o la condición de comprobación
no son correctos. Por ejemplo, si cambiaras la definición del array `a` para que
tuviera cuatro elementos pero olvidaras actualizar la condición a
`while index < 4`, el código entraría en panic. También es lento, porque el
compilador añade código en tiempo de ejecución para comprobar en cada iteración
del bucle si el índice está dentro de los límites del array.

Como alternativa más concisa, puedes usar un bucle `for` y ejecutar código para
cada elemento de una colección. Un bucle `for` tiene el aspecto del código del
listado 3-5.

<Listing number="3-5" file-name="src/main.rs" caption="Recorrido de cada elemento de una colección con un bucle `for`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-05/src/main.rs}}
```

</Listing>

Cuando ejecutemos este código, veremos la misma salida que en el listado 3-4.
Más importante aún, ahora hemos aumentado la seguridad del código y eliminado la
posibilidad de errores que podrían deberse a ir más allá del final del array o a
no llegar lo suficientemente lejos y omitir algunos elementos. El código máquina
generado a partir de bucles `for` también puede ser más eficiente, porque no es
necesario comparar el índice con la longitud del array en cada iteración.

Con el bucle `for`, no tendrías que acordarte de cambiar ningún otro código si
cambiaras el número de valores del array, como sí ocurriría con el método usado
en el listado 3-4.

La seguridad y la concisión de los bucles `for` hacen que sean la construcción
de bucle más usada en Rust. Incluso en situaciones en las que quieres ejecutar
código un número determinado de veces, como en el ejemplo de cuenta atrás que
usaba un bucle `while` en el listado 3-3, la mayoría de quienes programan en
Rust usaría un bucle `for`. La forma de hacerlo sería usar un `Range`,
proporcionado por la biblioteca estándar, que genera todos los números en
secuencia desde un número inicial hasta otro número sin incluirlo.

Así se vería la cuenta atrás usando un bucle `for` y otro método del que aún no
hemos hablado, `rev`, para invertir el rango:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-34-for-range/src/main.rs}}
```

Este código es un poco más elegante, ¿verdad?

## Resumen {#summary}

¡Lo lograste! Este ha sido un capítulo considerable: ¡aprendiste sobre
variables, tipos de datos escalares y compuestos, funciones, comentarios,
expresiones `if` y bucles! Para practicar los conceptos analizados en este
capítulo, intenta crear programas que hagan lo siguiente:

- Convertir temperaturas entre Fahrenheit y Celsius.
- Generar el *n*-ésimo número de Fibonacci.
- Imprimir la letra del villancico «The Twelve Days of Christmas», aprovechando
  la repetición de la canción.

Cuando estés listo para continuar, hablaremos de un concepto de Rust que _no_
suele existir en otros lenguajes de programación: la propiedad (*ownership*).

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[quitting-after-a-correct-guess]: ch02-00-guessing-game-tutorial.html#quitting-after-a-correct-guess
