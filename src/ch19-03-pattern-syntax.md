## Sintaxis de patrones {#pattern-syntax}

En esta sección reunimos toda la sintaxis válida en los patrones y analizamos
por qué y cuándo podrías querer usar cada forma.

### Coincidencia con literales {#matching-literals}

Como viste en el capítulo 6, puedes comparar patrones directamente con
literales. El siguiente código muestra algunos ejemplos:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-01-literals/src/main.rs:here}}
```

Este código imprime `one` porque el valor de `x` es `1`. Esta sintaxis resulta
útil cuando quieres que tu código realice una acción si recibe un valor concreto.

### Coincidencia con variables con nombre {#matching-named-variables}

Las variables con nombre son patrones irrefutables que coinciden con cualquier
valor, y las hemos usado muchas veces en este libro. Sin embargo, hay una
complicación cuando usas variables con nombre en expresiones `match`, `if let` o
`while let`. Como cada una de estas expresiones inicia un nuevo ámbito, las
variables declaradas como parte de un patrón dentro de ellas sombrearán las que
tengan el mismo nombre fuera de la construcción, como ocurre con todas las
variables. En el listado 19-11 declaramos una variable llamada `x` con el valor
`Some(5)` y una variable `y` con el valor `10`. Después creamos una expresión
`match` sobre el valor `x`. Observa los patrones de las ramas de `match` y el
`println!` del final, y trata de averiguar qué imprimirá el código antes de
ejecutarlo o de seguir leyendo.

<Listing number="19-11" file-name="src/main.rs" caption="Una expresión `match` con una rama que introduce una nueva variable que sombrea una variable `y` existente">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-11/src/main.rs:here}}
```

</Listing>

Analicemos qué ocurre cuando se ejecuta la expresión `match`. El patrón de la
primera rama de `match` no coincide con el valor definido de `x`, así que el
código continúa.

El patrón de la segunda rama de `match` introduce una nueva variable llamada `y`
que coincidirá con cualquier valor contenido en un `Some`. Como estamos en un
nuevo ámbito dentro de la expresión `match`, esta es una nueva variable `y`, no
la `y` que declaramos al principio con el valor `10`. Este nuevo enlace `y`
coincidirá con cualquier valor dentro de un `Some`, que es lo que tenemos en
`x`. Por lo tanto, esta nueva `y` se enlaza con el valor interno del `Some` en
`x`. Ese valor es `5`, así que la expresión de esa rama se ejecuta e imprime
`Matched, y = 5`.

Si `x` hubiera sido un valor `None` en lugar de `Some(5)`, los patrones de las
dos primeras ramas no habrían coincidido, así que el valor habría coincidido con
el guion bajo. No introdujimos la variable `x` en el patrón de la rama con
guion bajo, así que la `x` de la expresión sigue siendo la `x` externa que no ha
sido sombreada. En este caso hipotético, el `match` imprimiría `Default case,
x = None`.

Cuando termina la expresión `match`, su ámbito finaliza, y también el de la `y`
interna. El último `println!` produce `at the end: x = Some(5), y = 10`.

Para crear una expresión `match` que compare los valores de las `x` e `y`
externas, en lugar de introducir una nueva variable que sombree la variable `y`
existente, tendríamos que usar una guarda de coincidencia. Hablaremos de las
guardas de coincidencia más adelante, en la sección [«Añadir condiciones con
guardas de coincidencia»](#adding-conditionals-with-match-guards)<!-- ignore -->.

<!-- Old headings. Do not remove or links may break. -->
<a id="multiple-patterns"></a>

### Coincidencia con varios patrones {#matching-multiple-patterns}

En las expresiones `match`, puedes comparar varios patrones con la sintaxis `|`,
que es el operador _o_ de patrones. Por ejemplo, en el siguiente código,
comparamos el valor de `x` con las ramas de `match`, la primera de las cuales
tiene una opción _o_, lo que significa que si el valor de `x` coincide con
cualquiera de los valores de esa rama, se ejecutará el código de esa rama:


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-02-multiple-patterns/src/main.rs:here}}
```

Este código imprime `one or two`.

### Coincidencia de rangos de valores con `..=` {#matching-ranges-of-values-with-}

La sintaxis `..=` nos permite coincidir con un rango inclusivo de valores. En el
siguiente código, cuando un patrón coincide con cualquiera de los valores dentro
del rango dado, esa rama se ejecutará:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-03-ranges/src/main.rs:here}}
```

Si `x` es `1`, `2`, `3`, `4` o `5`, coincidirá la primera rama. Esta sintaxis es
más cómoda para coincidir con varios valores que usar el operador `|` para
expresar la misma idea; si usáramos `|`, tendríamos que especificar
`1 | 2 | 3 | 4 | 5`. Especificar un rango es mucho más corto, ¡especialmente si
queremos coincidir, por ejemplo, con cualquier número entre 1 y 1000!

El compilador comprueba que el rango no esté vacío en tiempo de compilación, y
como los únicos tipos para los que Rust puede determinar si un rango está vacío
son `char` y los tipos numéricos, los rangos solo se permiten con valores
numéricos o `char`.

Aquí tienes un ejemplo que usa rangos de valores `char`:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-04-ranges-of-char/src/main.rs:here}}
```

Rust puede determinar que `'c'` está dentro del rango del primer patrón e imprime
`early ASCII letter`.

### Desestructuración para separar valores {#destructuring-to-break-apart-values}

También podemos usar patrones para desestructurar estructuras, enumeraciones y
tuplas y usar distintas partes de estos valores. Veamos cada caso.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-structs"></a>

#### Estructuras {#structs}

El listado 19-12 muestra una estructura `Point` con dos campos, `x` e `y`, que
podemos separar usando un patrón con una sentencia `let`.

<Listing number="19-12" file-name="src/main.rs" caption="Desestructurar los campos de una estructura en variables separadas">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-12/src/main.rs}}
```

</Listing>

Este código crea las variables `a` y `b` que coinciden con los valores de los
campos `x` e `y` de la estructura `p`. Este ejemplo muestra que los nombres de
las variables del patrón no tienen que coincidir con los nombres de los campos
de la estructura. Sin embargo, es habitual hacer coincidir los nombres de las
variables con los nombres de los campos para recordar más fácilmente qué
variables provienen de qué campos. Debido a este uso habitual, y a que escribir
`let Point { x: x, y: y } = p;` contiene mucha duplicación, Rust tiene una
abreviatura para los patrones que coinciden con campos de estructuras: solo
tienes que indicar el nombre del campo de la estructura, y las variables creadas
a partir del patrón tendrán los mismos nombres. El listado 19-13 se comporta
igual que el código del listado 19-12, pero las variables creadas en el patrón
`let` son `x` e `y` en lugar de `a` y `b`.

<Listing number="19-13" file-name="src/main.rs" caption="Desestructurar campos de estructura usando la sintaxis abreviada de campos de estructura">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-13/src/main.rs}}
```

</Listing>

Este código crea las variables `x` e `y` que coinciden con los campos `x` e `y`
de la variable `p`. El resultado es que las variables `x` e `y` contienen los
valores de la estructura `p`.

También podemos desestructurar con valores literales como parte del patrón de la
estructura, en lugar de crear variables para todos los campos. Esto nos permite
comprobar algunos campos con valores concretos mientras creamos variables para
desestructurar los demás campos.

En el listado 19-14 tenemos una expresión `match` que separa los valores `Point`
en tres casos: puntos que están directamente sobre el eje `x` (lo cual es cierto
cuando `y = 0`), sobre el eje `y` (`x = 0`), o sobre ninguno de los dos ejes.

<Listing number="19-14" file-name="src/main.rs" caption="Desestructurar y comparar valores literales en un mismo patrón">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-14/src/main.rs:here}}
```

</Listing>

La primera rama coincidirá con cualquier punto que esté sobre el eje `x` porque
especifica que el campo `y` coincide si su valor coincide con el literal `0`. El
patrón sigue creando una variable `x` que podemos usar en el código de esta rama.

Del mismo modo, la segunda rama coincide con cualquier punto del eje `y` porque
especifica que el campo `x` coincide si su valor es `0`, y crea una variable `y`
para el valor del campo `y`. La tercera rama no especifica ningún literal,
así que coincide con cualquier otro `Point` y crea variables para los campos `x`
e `y`.

En este ejemplo, el valor `p` coincide con la segunda rama porque `x` contiene un
`0`, así que este código imprimirá `On the y axis at 7`.

Recuerda que una expresión `match` deja de comprobar ramas en cuanto encuentra
el primer patrón coincidente, así que aunque `Point { x: 0, y: 0 }` está sobre el
eje `x` y sobre el eje `y`, este código solo imprimiría `On the x axis at 0`.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-enums"></a>

#### Enumeraciones {#enums}

Hemos desestructurado enumeraciones en este libro (por ejemplo, el listado 6-5
del capítulo 6), pero todavía no hemos explicado explícitamente que el patrón
para desestructurar una enumeración se corresponde con la forma en que se
definen los datos almacenados dentro de la enumeración. Como ejemplo, en el
listado 19-15 usamos la enumeración `Message` del listado 6-2 y escribimos un
`match` con patrones que desestructurarán cada valor interno.

<Listing number="19-15" file-name="src/main.rs" caption="Desestructurar variantes de enumeración que contienen distintos tipos de valores">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-15/src/main.rs}}
```

</Listing>

Este código imprimirá `Change color to red 0, green 160, and blue 255`. Intenta
cambiar el valor de `msg` para ver cómo se ejecuta el código de las otras ramas.

Para las variantes de enumeración sin datos, como `Message::Quit`, no podemos
desestructurar más el valor. Solo podemos coincidir con el valor literal
`Message::Quit`, y en ese patrón no hay variables.

Para las variantes de enumeración similares a estructuras, como `Message::Move`,
podemos usar un patrón similar al que especificamos para coincidir con
estructuras. Después del nombre de la variante, colocamos llaves y luego
enumeramos los campos con variables para separar las piezas que usaremos en el
código de esta rama. Aquí usamos la forma abreviada, como hicimos en el listado
19-13.

Para las variantes de enumeración similares a tuplas, como `Message::Write`, que
contiene una tupla con un elemento, y `Message::ChangeColor`, que contiene una
tupla con tres elementos, el patrón es similar al que especificamos para
coincidir con tuplas. El número de variables del patrón debe coincidir con el
número de elementos de la variante con la que estamos comparando.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-nested-structs-and-enums"></a>

#### Estructuras y enumeraciones anidadas {#nested-structs-and-enums}

Hasta ahora, todos nuestros ejemplos se han limitado a estructuras o
enumeraciones de un solo nivel de profundidad, ¡pero la coincidencia también
puede funcionar con elementos anidados! Por ejemplo, podemos refactorizar el
código del listado 19-15 para admitir colores RGB y HSV en el mensaje
`ChangeColor`, como se muestra en el listado 19-16.

<Listing number="19-16" caption="Coincidencia con enumeraciones anidadas">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-16/src/main.rs}}
```

</Listing>

El patrón de la primera rama de la expresión `match` coincide con una variante
de enumeración `Message::ChangeColor` que contiene una variante `Color::Rgb`;
después, el patrón se enlaza con los tres valores `i32` internos. El patrón de la
segunda rama también coincide con una variante de enumeración
`Message::ChangeColor`, pero la enumeración interna coincide con `Color::Hsv` en
su lugar. Podemos especificar estas condiciones complejas en una sola expresión
`match`, aunque haya dos enumeraciones involucradas.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-structs-and-tuples"></a>

#### Estructuras y tuplas {#structs-and-tuples}

Podemos mezclar, combinar y anidar patrones de desestructuración de formas aún
más complejas. El siguiente ejemplo muestra una desestructuración complicada en
la que anidamos estructuras y tuplas dentro de una tupla y extraemos todos los
valores primitivos:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-05-destructuring-structs-and-tuples/src/main.rs:here}}
```

Este código nos permite dividir tipos complejos en sus partes componentes para
poder usar por separado los valores que nos interesan.

La desestructuración con patrones es una forma cómoda de usar por separado
piezas de valores, como el valor de cada campo de una estructura.

### Ignorar valores en un patrón {#ignoring-values-in-a-pattern}

Has visto que a veces es útil ignorar valores en un patrón, como en la última
rama de un `match`, para obtener una captura general que en realidad no hace
nada pero que tiene en cuenta todos los valores posibles restantes. Hay varias
formas de ignorar valores completos o partes de valores en un patrón: usar el
patrón `_` (que ya has visto), usar el patrón `_` dentro de otro patrón, usar un
nombre que empiece por un guion bajo, o usar `..` para ignorar las partes
restantes de un valor. Veamos cómo y por qué usar cada uno de estos patrones.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-an-entire-value-with-_"></a>

#### Un valor completo con `_` {#an-entire-value-with-_}

Hemos usado el guion bajo como un patrón comodín que coincide con cualquier
valor pero no se enlaza con él. Esto es especialmente útil como última
rama de una expresión `match`, pero también podemos usarlo en cualquier patrón,
incluidos los parámetros de función, como se muestra en el listado 19-17.

<Listing number="19-17" file-name="src/main.rs" caption="Usar `_` en la firma de una función">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-17/src/main.rs}}
```

</Listing>

Este código ignorará por completo el valor `3` pasado como primer argumento e
imprimirá `This code only uses the y parameter: 4`.

En la mayoría de los casos, cuando ya no necesitas un parámetro de función
concreto, cambiarías la firma para que no incluya el parámetro sin usar. Ignorar
un parámetro de función puede resultar especialmente útil cuando, por ejemplo,
estás implementando un trait y necesitas una firma de tipos concreta, pero el
cuerpo de la función en tu implementación no necesita uno de los parámetros.
Así evitas recibir una advertencia del compilador sobre parámetros de función sin
usar, como sucedería si usaras un nombre en su lugar.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-parts-of-a-value-with-a-nested-_"></a>

#### Partes de un valor con un `_` anidado {#parts-of-a-value-with-a-nested-_}

También podemos usar `_` dentro de otro patrón para ignorar solo parte de un
valor, por ejemplo, cuando queremos comprobar solo una parte de un valor pero no
tenemos uso para las demás partes en el código correspondiente que queremos
ejecutar. El listado 19-18 muestra código responsable de gestionar el valor de
una configuración. Los requisitos de negocio son que el usuario no debe poder
sobrescribir una personalización existente de una configuración, pero sí puede
quitarle el valor y asignarle uno si actualmente no tiene ninguno.

<Listing number="19-18" caption="Usar un guion bajo dentro de patrones que coinciden con variantes `Some` cuando no necesitamos usar el valor dentro del `Some`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-18/src/main.rs:here}}
```

</Listing>

Este código imprimirá `Can't overwrite an existing customized value` y luego
`setting is Some(5)`. En la primera rama de `match`, no necesitamos comparar ni
usar los valores dentro de ninguna de las variantes `Some`, pero sí necesitamos
comprobar el caso en que `setting_value` y `new_setting_value` son la variante
`Some`. En ese caso, imprimimos el motivo por el que no se cambia
`setting_value`, y este no cambia.

En todos los demás casos (si `setting_value` o `new_setting_value` es `None`),
expresados por el patrón `_` de la segunda rama, queremos permitir que
`new_setting_value` pase a ser `setting_value`.

También podemos usar guiones bajos en varios lugares de un mismo patrón para
ignorar valores concretos. El listado 19-19 muestra un ejemplo en el que se
ignoran el segundo y el cuarto valor de una tupla de cinco elementos.

<Listing number="19-19" caption="Ignorar varias partes de una tupla">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-19/src/main.rs:here}}
```

</Listing>

Este código imprimirá `Some numbers: 2, 8, 32`, y se ignorarán los valores `4` y
`16`.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-an-unused-variable-by-starting-its-name-with-_"></a>

#### Una variable sin usar cuyo nombre empieza por `_` {#an-unused-variable-by-starting-its-name-with-_}

Si creas una variable pero no la usas en ningún lugar, Rust normalmente emitirá
una advertencia, porque una variable sin usar podría ser un error. Sin embargo, a
veces resulta útil poder crear una variable que todavía no vas a usar, como
cuando estás creando un prototipo o acabas de empezar un proyecto. En esta
situación, puedes decirle a Rust que no te avise sobre la variable sin usar
haciendo que el nombre de la variable empiece por un guion bajo. En el listado
19-20 creamos dos variables sin usar, pero cuando compilamos este código solo
deberíamos recibir una advertencia sobre una de ellas.

<Listing number="19-20" file-name="src/main.rs" caption="Comenzar el nombre de una variable con un guion bajo para evitar advertencias de variable sin usar">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-20/src/main.rs}}
```

</Listing>

Aquí recibimos una advertencia por no usar la variable `y`, pero no recibimos
una advertencia por no usar `_x`.

Ten en cuenta que hay una diferencia sutil entre usar solo `_` y usar un nombre
que empiece por un guion bajo. La sintaxis `_x` todavía enlaza el valor con la
variable, mientras que `_` no enlaza nada. Para mostrar un caso en el que esta
distinción importa, el listado 19-21 nos dará un error.

<Listing number="19-21" caption="Una variable sin usar que empieza por un guion bajo sigue enlazando el valor, lo que podría tomar la propiedad del valor.">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-21/src/main.rs:here}}
```

</Listing>

Recibiremos un error porque el valor `s` se moverá igualmente a `_s`, lo que nos
impide volver a usar `s`. Sin embargo, usar el guion bajo por sí solo nunca
enlaza con el valor. El listado 19-22 compilará sin errores porque `s` no se
mueve a `_`.

<Listing number="19-22" caption="Usar un guion bajo no enlaza el valor.">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-22/src/main.rs:here}}
```

</Listing>

Este código funciona perfectamente porque nunca enlazamos `s` con nada; no se
mueve.

<a id="ignoring-remaining-parts-of-a-value-with-"></a>

#### Partes restantes de un valor con `..` {#remaining-parts-of-a-value-with-}

Con valores que tienen muchas partes, podemos usar la sintaxis `..` para
quedarnos con partes concretas e ignorar el resto, evitando la necesidad de
enumerar guiones
bajos para cada valor ignorado. El patrón `..` ignora cualquier parte de un
valor que no hayamos comparado explícitamente en el resto del patrón. En el
listado 19-23 tenemos una estructura `Point` que contiene una coordenada en el
espacio tridimensional. En la expresión `match`, queremos operar solo sobre la
coordenada `x` e ignorar los valores de los campos `y` y `z`.

<Listing number="19-23" caption="Ignorar todos los campos de un `Point` excepto `x` usando `..`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-23/src/main.rs:here}}
```

</Listing>

Indicamos el valor `x` y luego incluimos simplemente el patrón `..`. Esto es más
rápido que tener que enumerar `y: _` y `z: _`, sobre todo cuando trabajamos con
estructuras que tienen muchos campos y solo uno o dos son relevantes.

La sintaxis `..` se expandirá a tantos valores como sea necesario. El listado
19-24 muestra cómo usar `..` con una tupla.

<Listing number="19-24" file-name="src/main.rs" caption="Comparar solo el primer y el último valor de una tupla e ignorar todos los demás valores">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-24/src/main.rs}}
```

</Listing>

En este código, el primer y el último valor se comparan con `first` y `last`. El
`..` coincidirá con todo lo del medio y lo ignorará.

Sin embargo, el uso de `..` debe ser inequívoco. Si no está claro qué valores se
pretenden comparar y cuáles deben ignorarse, Rust nos dará un error. El listado
19-25 muestra un ejemplo de uso ambiguo de `..`, por lo que no compilará.

<Listing number="19-25" file-name="src/main.rs" caption="Un intento de usar `..` de forma ambigua">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-25/src/main.rs}}
```

</Listing>

Cuando compilamos este ejemplo, obtenemos este error:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-25/output.txt}}
```

Es imposible que Rust determine cuántos valores de la tupla debe ignorar antes de
comparar un valor con `second` y cuántos valores más debe ignorar después. Este
código podría significar que queremos ignorar `2`, enlazar `second` con `4` y
luego ignorar `8`, `16` y `32`; o que queremos ignorar `2` y `4`, enlazar
`second` con `8` y luego ignorar `16` y `32`; y así sucesivamente. El nombre de
variable `second` no significa nada especial para Rust, así que obtenemos un
error del compilador porque usar `..` en dos lugares como este es ambiguo.

<!-- Old headings. Do not remove or links may break. -->

<a id="extra-conditionals-with-match-guards"></a>

### Añadir condiciones con guardas de coincidencia {#adding-conditionals-with-match-guards}

Una *guarda de coincidencia* (*match guard*) es una condición `if` adicional,
especificada después del patrón en una rama de `match`, que también debe
cumplirse para que se elija esa rama. Las guardas de coincidencia son útiles
para expresar ideas más complejas de lo que permite un patrón por sí solo. Ten
en cuenta, sin embargo, que solo están disponibles en expresiones `match`, no en
expresiones `if let` o `while let`.

La condición puede usar variables creadas en el patrón. El listado 19-26 muestra
un `match` en el que la primera rama tiene el patrón `Some(x)` y también tiene
una guarda de coincidencia `if x % 2 == 0` (que será `true` si el número es par).

<Listing number="19-26" caption="Añadir una guarda de coincidencia a un patrón">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-26/src/main.rs:here}}
```

</Listing>

Este ejemplo imprimirá `The number 4 is even`. Cuando se compara `num` con el
patrón de la primera rama, coincide porque `Some(4)` coincide con `Some(x)`.
Después, la guarda de coincidencia comprueba si el resto de dividir `x` entre 2
es igual a 0 y, al serlo, se selecciona la primera rama.

Si `num` hubiera sido `Some(5)` en su lugar, la guarda de coincidencia de la
primera rama habría sido `false` porque el resto de dividir 5 entre 2 es 1, que
no es igual a 0. Rust pasaría entonces a la segunda rama, que coincidiría porque
la segunda rama no tiene guarda de coincidencia y, por lo tanto, coincide con
cualquier variante `Some`.

No hay forma de expresar la condición `if x % 2 == 0` dentro de un patrón, así
que la guarda de coincidencia nos permite expresar esta lógica. La desventaja de
esta expresividad adicional es que el compilador no intenta comprobar la
exhaustividad cuando hay expresiones de guarda de coincidencia involucradas.

Cuando hablamos del listado 19-11, mencionamos que podíamos usar guardas de
coincidencia para resolver nuestro problema de sombreado de patrones. Recuerda
que creamos una nueva variable dentro del patrón de la expresión `match` en
lugar de usar la variable fuera del `match`. Esa nueva variable hacía que no
pudiéramos comprobar el valor de la variable externa. El listado 19-27 muestra
cómo podemos usar una guarda de coincidencia para solucionar este problema.

<Listing number="19-27" file-name="src/main.rs" caption="Usar una guarda de coincidencia para comprobar la igualdad con una variable externa">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-27/src/main.rs}}
```

</Listing>

Este código imprimirá ahora `Default case, x = Some(5)`. El patrón de la segunda
rama de `match` no introduce una nueva variable `y` que sombrearía la `y`
externa, lo que significa que podemos usar la `y` externa en la guarda de
coincidencia. En lugar de especificar el patrón como `Some(y)`, que habría
sombreado la `y` externa, especificamos `Some(n)`. Esto crea una nueva variable
`n` que no sombrea nada porque no hay ninguna variable `n` fuera del `match`.

La guarda de coincidencia `if n == y` no es un patrón y, por lo tanto, no
introduce nuevas variables. Esta `y` *es* la `y` externa en lugar de una nueva
`y` que la sombree, y podemos buscar un valor igual al de la `y`
externa comparando `n` con `y`.

También puedes usar el operador _o_ `|` en una guarda de coincidencia para
especificar varios patrones; la condición de la guarda de coincidencia se
aplicará a todos los patrones. El listado 19-28 muestra la precedencia cuando se
combina un patrón que usa `|` con una guarda de coincidencia. La parte
importante de este ejemplo es que la guarda de coincidencia `if y` se aplica a
`4`, `5` *y* `6`, aunque pueda parecer que `if y` solo se aplica a `6`.

<Listing number="19-28" caption="Combinar varios patrones con una guarda de coincidencia">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-28/src/main.rs:here}}
```

</Listing>

La condición del `match` establece que la rama solo coincide si el valor de `x`
es igual a `4`, `5` o `6` *y* si `y` es `true`. Cuando se ejecuta este código, el
patrón de la primera rama coincide porque `x` es `4`, pero la guarda de
coincidencia `if y` es `false`, así que no se elige la primera rama. El código
pasa a la segunda rama, que sí coincide, y este programa imprime `no`. El motivo
es que la condición `if` se aplica a todo el patrón `4 | 5 | 6`, no solo al
último valor `6`. En otras palabras, la precedencia de una guarda de
coincidencia en relación con un patrón se comporta así:

```text
(4 | 5 | 6) if y => ...
```

y no así:

```text
4 | 5 | (6 if y) => ...
```

Después de ejecutar el código, el comportamiento de la precedencia es evidente:
si la guarda de coincidencia se aplicara solo al valor final de la lista de
valores especificada con el operador `|`, la rama habría coincidido y el
programa habría impreso `yes`.

<!-- Old headings. Do not remove or links may break. -->

<a id="-bindings"></a>

### Uso de enlaces con `@` {#using--bindings}

El operador *at* `@` nos permite crear una variable que contiene un valor al
mismo tiempo que comprobamos ese valor con un patrón. En el listado 19-29
queremos comprobar que el campo `id` de un `Message::Hello` está dentro del rango
`3..=7`. También queremos enlazar el valor con la variable `id` para poder usarlo
en el código asociado a la rama.

<Listing number="19-29" caption="Usar `@` para enlazar un valor en un patrón mientras también se comprueba">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-29/src/main.rs:here}}
```

</Listing>

Este ejemplo imprimirá `Found an id in range: 5`. Al especificar `id @` antes del
rango `3..=7`, capturamos cualquier valor que coincida con el rango en una
variable llamada `id`, a la vez que comprobamos que el valor coincide con el
patrón de rango.

En la segunda rama, donde solo hemos especificado un rango en el patrón, el
código asociado a la rama no tiene una variable que contenga el valor real del
campo `id`. El valor del campo `id` podría haber sido 10, 11 o 12, pero el código
que acompaña a ese patrón no sabe cuál es. El código del patrón no puede usar el
valor del campo `id` porque no hemos guardado el valor de `id` en una variable.

En la última rama, donde hemos especificado una variable sin un rango, sí tenemos
el valor disponible en una variable llamada `id` para usarlo en el código de la
rama. El motivo es que hemos usado la sintaxis abreviada de campos de estructura.
Pero no hemos aplicado ninguna comprobación al valor del campo `id` en esta rama,
como hicimos con las dos primeras: cualquier valor coincidiría con este patrón.

Usar `@` nos permite comprobar un valor y guardarlo en una variable dentro de un
mismo patrón.

## Resumen {#summary}

Los patrones de Rust son muy útiles para distinguir unos tipos de datos de
otros. Cuando se usan en expresiones `match`, Rust garantiza que tus patrones
cubren todos los valores posibles, o tu programa no compilará. Los patrones en
sentencias `let` y en parámetros de función hacen que esas construcciones sean
más útiles, ya que permiten desestructurar valores en partes más pequeñas y
asignar esas partes a variables. Podemos crear patrones simples o complejos
según nuestras necesidades.

A continuación, en el penúltimo capítulo del libro, veremos algunos aspectos
avanzados de diversas características de Rust.
