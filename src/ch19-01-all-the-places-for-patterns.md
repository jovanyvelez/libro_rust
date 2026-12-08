## Todos los lugares donde se pueden usar patrones {#all-the-places-patterns-can-be-used}

Los patrones aparecen en varios lugares de Rust, ¡y los has estado usando mucho
sin darte cuenta! Esta sección analiza todos los lugares donde los patrones son
válidos.

### Ramas de `match` {#match-arms}

Como vimos en el capítulo 6, usamos patrones en las ramas de las expresiones
`match`. Formalmente, las expresiones `match` se definen como la palabra clave
`match`, un valor con el que comparar y una o más ramas que constan de un patrón
y una expresión que se ejecuta si el valor coincide con el patrón de esa rama,
así:

<!--
  Manually formatted rather than using Markdown intentionally: Markdown does not
  support italicizing code in the body of a block like this!
-->

<pre><code>match <em>VALUE</em> {
    <em>PATTERN</em> => <em>EXPRESSION</em>,
    <em>PATTERN</em> => <em>EXPRESSION</em>,
    <em>PATTERN</em> => <em>EXPRESSION</em>,
}</code></pre>

Por ejemplo, esta es la expresión `match` del listado 6-5, que compara con un
valor `Option<i32>` en la variable `x`:

```rust,ignore
match x {
    None => None,
    Some(i) => Some(i + 1),
}
```

Los patrones de esta expresión `match` son `None` y `Some(i)`, a la izquierda de
cada flecha.

Un requisito de las expresiones `match` es que deben ser exhaustivas, en el
sentido de que deben tenerse en cuenta todas las posibilidades del valor de la
expresión `match`. Una forma de asegurarte de que has cubierto todas las
posibilidades es incluir un patrón de captura general en la última rama: por
ejemplo, un nombre de variable que coincida con cualquier valor nunca puede
fallar y, por lo tanto, cubre todos los casos restantes.

El patrón concreto `_` coincide con cualquier cosa, pero nunca se enlaza a una
variable, por lo que a menudo se usa en la última rama. El patrón `_` puede ser
útil cuando quieres ignorar cualquier valor no especificado, por ejemplo.
Veremos el patrón `_` con más detalle en [«Ignorar valores en un
patrón»][ignoring-values-in-a-pattern]<!-- ignore -->, más adelante en este
capítulo.

### Sentencias `let` {#let-statements}

Antes de este capítulo, solo habíamos hablado explícitamente del uso de patrones
con `match` e `if let`, pero, en realidad, también hemos usado patrones en otros
lugares, incluidas las sentencias `let`. Por ejemplo, considera esta asignación
de variable sencilla con `let`:

```rust
let x = 5;
```

Cada vez que has usado una sentencia `let` como esta, has estado usando
patrones, ¡aunque quizá no te hayas dado cuenta! Más formalmente, una sentencia
`let` tiene este aspecto:

<!--
  Manually formatted rather than using Markdown intentionally: Markdown does not
  support italicizing code in the body of a block like this!
-->

<pre>
<code>let <em>PATTERN</em> = <em>EXPRESSION</em>;</code>
</pre>

En sentencias como `let x = 5;` con un nombre de variable en la posición de
PATTERN, el nombre de la variable es solo una forma especialmente simple de
patrón. Rust compara la expresión con el patrón y asigna los nombres que
encuentra. Así, en el ejemplo `let x = 5;`, `x` es un patrón que significa
«enlaza con la variable `x` lo que coincida aquí». Como el nombre `x` es todo el
patrón, este patrón significa en la práctica «enlaza todo con la variable `x`,
sea cual sea el valor».

Para ver más claramente el aspecto de coincidencia de patrones de `let`,
considera el listado 19-1, que usa un patrón con `let` para desestructurar una
tupla.


<Listing number="19-1" caption="Usar un patrón para desestructurar una tupla y crear tres variables a la vez">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-01/src/main.rs:here}}
```

</Listing>

Aquí comparamos una tupla con un patrón. Rust compara el valor `(1, 2, 3)` con
el patrón `(x, y, z)` y ve que el valor coincide con el patrón —es decir, ve que
el número de elementos es el mismo en ambos—, así que enlaza `1` con `x`, `2`
con `y` y `3` con `z`. Puedes pensar en este patrón de tupla como si anidara
tres patrones de variable individuales dentro de él.

Si el número de elementos del patrón no coincide con el número de elementos de
la tupla, el tipo general no coincidirá y obtendremos un error del compilador.
Por ejemplo, el listado 19-2 muestra un intento de desestructurar una tupla de
tres elementos en dos variables, que no funcionará.

<Listing number="19-2" caption="Construir incorrectamente un patrón cuyas variables no coinciden con el número de elementos de la tupla">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-02/src/main.rs:here}}
```

</Listing>

Intentar compilar este código da como resultado este error de tipos:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-02/output.txt}}
```

Para corregir el error, podríamos ignorar uno o más de los valores de la tupla
con `_` o `..`, como verás en la sección [«Ignorar valores en un
patrón»][ignoring-values-in-a-pattern]<!-- ignore -->. Si el problema es que
tenemos demasiadas variables en el patrón, la solución es hacer que los tipos
coincidan eliminando variables hasta que el número de variables sea igual al
número de elementos de la tupla.

### Expresiones condicionales `if let` {#conditional-if-let-expressions}

En el capítulo 6, vimos cómo usar las expresiones `if let` principalmente como
una forma más breve de escribir el equivalente de un `match` que solo coincide
con un caso. Opcionalmente, `if let` puede tener un `else` correspondiente que
contenga código para ejecutar si el patrón del `if let` no coincide.

El listado 19-3 muestra que también es posible combinar expresiones `if let`,
`else if` y `else if let`. Hacerlo nos da más flexibilidad que una expresión
`match`, en la que solo podemos expresar un valor para compararlo con los
patrones. Además, Rust no requiere que las condiciones de una serie de ramas
`if let`, `else if` y `else if let` estén relacionadas entre sí.

El código del listado 19-3 determina de qué color poner tu fondo a partir de una
serie de comprobaciones de varias condiciones. Para este ejemplo, hemos creado
variables con valores codificados directamente que un programa real podría
recibir de la entrada del usuario.

<Listing number="19-3" file-name="src/main.rs" caption="Combinar `if let`, `else if`, `else if let` y `else`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-03/src/main.rs}}
```

</Listing>

Si el usuario especifica un color favorito, se usa ese color como fondo. Si no
se especifica ningún color favorito y hoy es martes, el color de fondo es verde.
En caso contrario, si el usuario especifica su edad como una cadena y
conseguimos analizarla sintácticamente como un número, el color es morado o
naranja según el valor del número. Si no se cumple ninguna de estas condiciones,
el color de fondo es azul.

Esta estructura condicional nos permite admitir requisitos complejos. Con los
valores codificados directamente que tenemos aquí, este ejemplo imprimirá
`Using purple as the background color`.

Puedes ver que `if let` también puede introducir nuevas variables que sombrean
variables existentes, igual que pueden hacerlo las ramas de `match`: la línea
`if let Ok(age) = age` introduce una nueva variable `age` que contiene el valor
dentro de la variante `Ok`, sombreando la variable `age` existente. Esto
significa que debemos colocar la condición `if age > 30` dentro de ese bloque: no
podemos combinar estas dos condiciones en `if let Ok(age) = age && age > 30`. La
nueva `age` que queremos comparar con 30 no es válida hasta que empieza el nuevo
ámbito con la llave de apertura.

La desventaja de usar expresiones `if let` es que el compilador no comprueba la
exhaustividad, mientras que con las expresiones `match` sí lo hace. Si
omitiéramos el último bloque `else` y, por tanto, dejáramos de manejar algunos
casos, el compilador no nos alertaría del posible error de lógica.

### Bucles condicionales `while let` {#while-let-conditional-loops}

De construcción similar a `if let`, el bucle condicional `while let` permite
que un bucle `while` se ejecute mientras un patrón siga coincidiendo. En el
listado 19-4, mostramos un bucle `while let` que espera mensajes enviados entre
hilos, pero en este caso comprueba un `Result` en lugar de un `Option`.

<Listing number="19-4" caption="Usar un bucle `while let` para imprimir valores mientras `rx.recv()` devuelve `Ok`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-04/src/main.rs:here}}
```

</Listing>

Este ejemplo imprime `1`, `2` y luego `3`. El método `recv` saca el primer
mensaje del lado receptor del canal y devuelve un `Ok(value)`. Cuando vimos
`recv` por primera vez en el capítulo 16, desenvolvíamos el error directamente o
interactuábamos con él como un iterador usando un bucle `for`. Sin embargo, como
muestra el listado 19-4, también podemos usar `while let`, porque el método
`recv` devuelve un `Ok` cada vez que llega un mensaje, siempre que el transmisor
exista, y luego produce un `Err` cuando el lado del transmisor se desconecta.

### Bucles `for` {#for-loops}

En un bucle `for`, el valor que sigue directamente a la palabra clave `for` es
un patrón. Por ejemplo, en `for x in y`, la `x` es el patrón. El listado 19-5
muestra cómo usar un patrón en un bucle `for` para desestructurar, o separar en
partes, una tupla como parte del bucle `for`.


<Listing number="19-5" caption="Usar un patrón en un bucle `for` para desestructurar una tupla">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-05/src/main.rs:here}}
```

</Listing>

El código del listado 19-5 imprimirá lo siguiente:


```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-05/output.txt}}
```

Adaptamos un iterador con el método `enumerate` para que produzca un valor y el
índice de ese valor, colocados en una tupla. El primer valor producido es la
tupla `(0, 'a')`. Cuando este valor se compara con el patrón `(index, value)`,
index será `0` y value será `'a'`, lo que imprime la primera línea de la salida.


### Parámetros de funciones {#function-parameters}

Los parámetros de funciones también pueden ser patrones. El código del listado
19-6, que declara una función llamada `foo` que recibe un parámetro llamado `x`
de tipo `i32`, a estas alturas debería resultarte familiar.

<Listing number="19-6" caption="Una firma de función que usa patrones en los parámetros">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-06/src/main.rs:here}}
```

</Listing>

¡La parte `x` es un patrón! Como hicimos con `let`, podríamos hacer coincidir
una tupla con el patrón en la lista de parámetros de una función. El listado
19-7 separa los valores de una tupla a medida que la pasamos a una función.

<Listing number="19-7" file-name="src/main.rs" caption="Una función con parámetros que desestructuran una tupla">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-07/src/main.rs}}
```

</Listing>

Este código imprime `Current location: (3, 5)`. Los valores `&(3, 5)` coinciden
con el patrón `&(x, y)`, así que `x` es el valor `3` y `y` es el valor `5`.

También podemos usar patrones en las listas de parámetros de las clausuras del
mismo modo que en las listas de parámetros de las funciones, porque las
clausuras son similares a las funciones, como vimos en el capítulo 13.

En este punto, has visto varias formas de usar patrones, pero los patrones no
funcionan igual en todos los lugares donde podemos usarlos. En algunos lugares,
los patrones deben ser irrefutables; en otras circunstancias, pueden ser
refutables. A continuación, analizaremos estos dos conceptos.

[ignoring-values-in-a-pattern]: ch19-03-pattern-syntax.html#ignoring-values-in-a-pattern
