## Validar referencias con tiempos de vida {#validating-references-with-lifetimes}

Los tiempos de vida (*lifetime*) son otro tipo de genérico que ya hemos estado
usando. En lugar de garantizar que un tipo tenga el comportamiento que queremos,
los tiempos de vida garantizan que las referencias sean válidas durante todo el
tiempo que las necesitemos.

Un detalle que no comentamos en la sección [«Referencias y
préstamos»][references-and-borrowing]<!-- ignore --> del capítulo 4 es que cada
referencia en Rust tiene un tiempo de vida, que corresponde al ámbito durante el
cual esa referencia es válida. La mayoría de las veces, los tiempos de vida son
implícitos y se infieren, igual que la mayoría de las veces se infieren los
tipos. Solo tenemos que anotar los tipos cuando hay varios tipos posibles. De
forma similar, debemos anotar los tiempos de vida cuando los tiempos de vida de
las referencias podrían relacionarse de varias formas distintas. Rust nos exige
que anotemos las relaciones usando parámetros de tiempo de vida genéricos para
garantizar que las referencias reales que se usan en tiempo de ejecución sean
definitivamente válidas.

Anotar tiempos de vida ni siquiera es un concepto que tengan la mayoría de los
demás lenguajes de programación, así que te resultará poco familiar. Aunque no
vamos a cubrir los tiempos de vida en su totalidad en este capítulo, analizaremos
formas habituales en las que puedes encontrarte con la sintaxis de tiempos de
vida para que te familiarices con el concepto.

<!-- Old headings. Do not remove or links may break. -->

<a id="preventing-dangling-references-with-lifetimes"></a>

### Referencias colgantes {#dangling-references}

El objetivo principal de los tiempos de vida es evitar las referencias colgantes
que, si se permitiera que existieran, harían que un programa hiciera referencia
a datos distintos de los que pretende referenciar. Considera el programa del
listado 10-16, que tiene un ámbito externo y un ámbito interno.

<Listing number="10-16" caption="Un intento de usar una referencia cuyo valor ha salido del ámbito">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-16/src/main.rs}}
```

</Listing>

> Nota: Los ejemplos de los listados 10-16, 10-17 y 10-23 declaran variables
> sin darles un valor inicial, por lo que el nombre de la variable existe en el
> ámbito externo. A primera vista, podría parecer que esto entra en conflicto
> con que Rust no tenga valores nulos. Sin embargo, si intentamos usar una variable
> antes de darle un valor, obtendremos un error en tiempo de compilación, lo que
> demuestra que, efectivamente, Rust no permite valores nulos.

El ámbito externo declara una variable llamada `r` sin valor inicial, y el
ámbito interno declara una variable llamada `x` con el valor inicial `5`. Dentro
del ámbito interno, intentamos establecer el valor de `r` como una referencia a
`x`. Después, termina el ámbito interno e intentamos imprimir el valor de `r`.
Este código no compilará, porque el valor al que hace referencia `r` ha salido
del ámbito antes de que intentemos usarlo. Este es el mensaje de error:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-16/output.txt}}
```

El mensaje de error dice que la variable `x` «does not live long enough». La
razón es que `x` estará fuera del ámbito cuando el ámbito interno termine en la
línea 7. Pero `r` sigue siendo válida para el ámbito externo; como su ámbito es
mayor, decimos que «vive más tiempo». Si Rust permitiera que este código
funcionara, `r` estaría haciendo referencia a memoria que se liberó cuando `x`
salió del ámbito, y cualquier cosa que intentáramos hacer con `r` no funcionaría
correctamente. Entonces, ¿cómo determina Rust que este código no es válido? Usa
un *borrow checker* (verificador de préstamos).

### El borrow checker {#the-borrow-checker}

El compilador de Rust tiene un _borrow checker_ que compara ámbitos para
determinar si todos los préstamos son válidos. El listado 10-17 muestra el mismo
código que el listado 10-16, pero con anotaciones que muestran los tiempos de
vida de las variables.

<Listing number="10-17" caption="Anotaciones de los tiempos de vida de `r` y `x`, denominados `'a` y `'b`, respectivamente">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-17/src/main.rs}}
```

</Listing>

Aquí, hemos anotado el tiempo de vida de `r` con `'a` y el tiempo de vida de
`x` con `'b`. Como puedes ver, el bloque interno `'b` es mucho más pequeño que
el bloque de tiempo de vida externo `'a`. En tiempo de compilación, Rust compara
la extensión de los dos tiempos de vida y ve que `r` tiene un tiempo de vida `'a`,
pero que hace referencia a memoria con un tiempo de vida `'b`. El programa se
rechaza porque `'b` es más corto que `'a`: el valor al que hace referencia no
vive tanto como la referencia.

El listado 10-18 corrige el código para que no tenga una referencia colgante y
compile sin errores.

<Listing number="10-18" caption="Una referencia válida porque los datos tienen un tiempo de vida más largo que la referencia">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-18/src/main.rs}}
```

</Listing>

Aquí, `x` tiene el tiempo de vida `'b`, que en este caso es mayor que `'a`. Esto
significa que `r` puede hacer referencia a `x` porque Rust sabe que la referencia
que hay en `r` siempre será válida mientras `x` sea válida.

Ahora que sabes dónde están los tiempos de vida de las referencias y cómo
analiza Rust los tiempos de vida para garantizar que las referencias siempre
sean válidas, exploremos los tiempos de vida genéricos en los parámetros y
valores de retorno de las funciones.

### Tiempos de vida genéricos en funciones {#generic-lifetimes-in-functions}

Escribiremos una función que devuelva el más largo de dos slices de cadena. Esta
función tomará dos slices de cadena y devolverá un único slice de cadena.
Después de implementar la función `longest`, el código del listado 10-19 debería
imprimir `The longest string is abcd`.

<Listing number="10-19" file-name="src/main.rs" caption="Una función `main` que llama a la función `longest` para encontrar el más largo de dos slices de cadena">

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-19/src/main.rs}}
```

</Listing>

Ten en cuenta que queremos que la función tome slices de cadena, que son
referencias, en lugar de cadenas, porque no queremos que la función `longest`
tome la propiedad de sus parámetros. Consulta [«Slices de cadena como
parámetros»][string-slices-as-parameters]<!-- ignore --> en el capítulo 4 para
ver un análisis más detallado de por qué los parámetros que usamos en el listado
10-19 son los que queremos.

Si intentamos implementar la función `longest` como se muestra en el listado
10-20, no compilará.

<Listing number="10-20" file-name="src/main.rs" caption="Una implementación de la función `longest` que devuelve el más largo de dos slices de cadena, pero que todavía no compila">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-20/src/main.rs:here}}
```

</Listing>

En su lugar, obtenemos el siguiente error que habla de tiempos de vida:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-20/output.txt}}
```

El texto de ayuda revela que el tipo de retorno necesita un parámetro de tiempo
de vida genérico porque Rust no puede distinguir si la referencia que se devuelve
se refiere a `x` o a `y`. En realidad, nosotros tampoco lo sabemos, ¡porque el
bloque `if` del cuerpo de esta función devuelve una referencia a `x` y el bloque
`else` devuelve una referencia a `y`!

Cuando definimos esta función, no conocemos los valores concretos que se le
pasarán, así que no sabemos si se ejecutará el caso `if` o el caso `else`.
Tampoco conocemos los tiempos de vida concretos de las referencias que se
pasarán, así que no podemos examinar los ámbitos como hicimos en los listados
10-17 y 10-18 para determinar si la referencia que devolvemos siempre será
válida. El *borrow checker* tampoco puede determinarlo, porque no sabe cómo se
relacionan los tiempos de vida de `x` e `y` con el tiempo de vida del valor de
retorno. Para corregir este error, añadiremos parámetros de tiempo de vida
genéricos que definan la relación entre las referencias para que el
*borrow checker* pueda realizar su análisis.

### Sintaxis de las anotaciones de tiempo de vida {#lifetime-annotation-syntax}

Las anotaciones de tiempo de vida no cambian cuánto tiempo viven las
referencias. En cambio, describen las relaciones entre los tiempos de vida de
varias referencias sin afectar a esos tiempos de vida. Así como las funciones
pueden aceptar cualquier tipo cuando la firma especifica un parámetro de tipo
genérico, pueden aceptar referencias con cualquier tiempo de vida especificando
un parámetro de tiempo de vida genérico.

Las anotaciones de tiempo de vida tienen una sintaxis un poco inusual: los
nombres de los parámetros de tiempo de vida deben empezar con un apóstrofo (`'`)
y normalmente se escriben en minúsculas y son muy cortos, como los tipos
genéricos. La mayoría de la gente usa el nombre `'a` para la primera anotación
de tiempo de vida. Colocamos las anotaciones de los parámetros de tiempo de vida
después del `&` de una referencia, usando un espacio para separar la anotación
del tipo de la referencia.

Aquí tienes algunos ejemplos: una referencia a un `i32` sin parámetro de tiempo
de vida, una referencia a un `i32` que tiene un parámetro de tiempo de vida
llamado `'a`, y una referencia mutable a un `i32` que también tiene el tiempo de
vida `'a`:

```rust,ignore
&i32        // a reference
&'a i32     // a reference with an explicit lifetime
&'a mut i32 // a mutable reference with an explicit lifetime
```

Una anotación de tiempo de vida por sí sola no tiene mucho significado, porque
las anotaciones están pensadas para indicarle a Rust cómo se relacionan entre sí
los parámetros de tiempo de vida genéricos de varias referencias. Examinemos
cómo se relacionan las anotaciones de tiempo de vida en el contexto de la
función `longest`.

<!-- Old headings. Do not remove or links may break. -->

<a id="lifetime-annotations-in-function-signatures"></a>

### En las firmas de funciones {#in-function-signatures}

Para usar anotaciones de tiempo de vida en las firmas de funciones, debemos
declarar los parámetros de tiempo de vida genéricos dentro de los corchetes
angulares que aparecen entre el nombre de la función y la lista de parámetros,
tal como hicimos con los parámetros de tipo genéricos.

Queremos que la firma exprese la siguiente restricción: la referencia devuelta
será válida mientras ambos parámetros sean válidos. Esta es la relación entre
los tiempos de vida de los parámetros y el valor de retorno. Llamaremos al
tiempo de vida `'a` y luego lo añadiremos a cada referencia, como se muestra en
el listado 10-21.

<Listing number="10-21" file-name="src/main.rs" caption="La definición de la función `longest`, que especifica que todas las referencias de la firma deben tener el mismo tiempo de vida `'a`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-21/src/main.rs:here}}
```

</Listing>

Este código debería compilar y producir el resultado que queremos cuando lo
usemos con la función `main` del listado 10-19.

La firma de la función ahora le dice a Rust que, para algún tiempo de vida `'a`,
la función toma dos parámetros, ambos slices de cadena que viven al menos tanto
como el tiempo de vida `'a`. La firma también le dice a Rust que el
slice de cadena que devuelve la función vivirá al menos tanto como el tiempo de
vida `'a`. En la práctica, esto significa que el tiempo de vida de la referencia
devuelta por la función `longest` es igual al menor de los tiempos de vida de
los valores a los que se refieren los argumentos de la función. Estas son las
relaciones que queremos que Rust use al analizar este código.

Recuerda que, cuando especificamos los parámetros de tiempo de vida en esta
firma, no estamos cambiando los tiempos de vida de ningún valor que se pase o se
devuelva. En cambio, estamos especificando que el *borrow checker* debe rechazar
cualquier valor que no cumpla estas restricciones. Ten en cuenta que la función
`longest` no necesita saber exactamente cuánto tiempo vivirán `x` e `y`, solo
que se puede sustituir algún ámbito por `'a` que satisfaga esta firma.

Cuando se anotan tiempos de vida en funciones, las anotaciones van en la firma
de la función, no en el cuerpo. Las anotaciones de tiempo de vida pasan a formar
parte del contrato de la función, de forma muy parecida a los tipos de la firma.
Que las firmas de las funciones incluyan el contrato de tiempos de vida hace
que el análisis del compilador de Rust sea más sencillo. Si hay un problema con
la forma en que se anota una función o con la forma en que se llama, los errores
del compilador pueden señalar con más precisión la parte de nuestro código y las
restricciones. Si, en cambio, el compilador de Rust hiciera más inferencias sobre
qué relaciones entre los tiempos de vida pretendíamos, es posible que solo
pudiera señalar un uso de nuestro código que esté muy alejado de la causa del
problema.

Cuando pasamos referencias concretas a `longest`, el tiempo de vida concreto que
se sustituye por `'a` es la parte del ámbito de `x` que se solapa con el ámbito
de `y`. En otras palabras, el tiempo de vida genérico `'a` obtendrá el tiempo de
vida concreto igual al menor de los tiempos de vida de `x` e `y`. Como hemos
anotado la referencia devuelta con el mismo parámetro de tiempo de vida `'a`, la
referencia devuelta también será válida mientras dure el menor de los tiempos
de vida de `x` e `y`.

Veamos cómo restringen las anotaciones de tiempo de vida a la función `longest`
pasando referencias que tienen tiempos de vida concretos diferentes. El listado
10-22 es un ejemplo directo.

<Listing number="10-22" file-name="src/main.rs" caption="Usar la función `longest` con referencias a valores `String` que tienen tiempos de vida concretos diferentes">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-22/src/main.rs:here}}
```

</Listing>

En este ejemplo, `string1` es válida hasta el final del ámbito externo,
`string2` es válida hasta el final del ámbito interno, y `result` hace referencia
a algo que es válido hasta el final del ámbito interno. Ejecuta este código y
verás que el *borrow checker* lo aprueba; compilará e imprimirá `The longest
string is long string is long`.

A continuación, probemos un ejemplo que muestra que el tiempo de vida de la
referencia en `result` debe ser el menor de los tiempos de vida de los dos
argumentos. Moveremos la declaración de la variable `result` fuera del ámbito
interno, pero dejaremos la asignación del valor a `result` dentro del ámbito en
el que está `string2`. Luego, moveremos el `println!` que usa `result` fuera del
ámbito interno, después de que el ámbito interno haya terminado. El código del
listado 10-23 no compilará.

<Listing number="10-23" file-name="src/main.rs" caption="Intentar usar `result` después de que `string2` haya salido del ámbito">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-23/src/main.rs:here}}
```

</Listing>

Cuando intentamos compilar este código, obtenemos este error:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-23/output.txt}}
```

El error muestra que, para que `result` sea válida para la sentencia `println!`,
`string2` tendría que ser válida hasta el final del ámbito externo. Rust lo sabe
porque anotamos los tiempos de vida de los parámetros de la función y de los
valores de retorno usando el mismo parámetro de tiempo de vida `'a`.

Como seres humanos, podemos mirar este código y ver que `string1` es más larga
que `string2` y, por lo tanto, `result` contendrá una referencia a `string1`.
Como `string1` todavía no ha salido del ámbito, una referencia a `string1` seguirá
siendo válida para la sentencia `println!`. Sin embargo, el compilador no puede
ver que la referencia sea válida en este caso. Le hemos dicho a Rust que el
tiempo de vida de la referencia devuelta por la función `longest` es el mismo que
el menor de los tiempos de vida de las referencias pasadas. Por lo tanto, el
*borrow checker* rechaza el código del listado 10-23 por la posibilidad de que
contenga una referencia no válida.

Intenta diseñar más experimentos que varíen los valores y los tiempos de vida de
las referencias que se pasan a la función `longest`, y también cómo se usa la
referencia devuelta. Formula hipótesis sobre si tus experimentos pasarán o no el
*borrow checker* antes de compilar; después, ¡comprueba si tienes razón!

<!-- Old headings. Do not remove or links may break. -->

<a id="thinking-in-terms-of-lifetimes"></a>

### Relaciones {#relationships}

La forma en que necesitas especificar los parámetros de tiempo de vida depende
de lo que haga tu función. Por ejemplo, si cambiáramos la implementación de la
función `longest` para que siempre devolviera el primer parámetro en lugar del
slice de cadena más largo, no necesitaríamos especificar un tiempo de vida en el
parámetro `y`. El siguiente código compilará:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-08-only-one-reference-with-lifetime/src/main.rs:here}}
```

</Listing>

Hemos especificado un parámetro de tiempo de vida `'a` para el parámetro `x` y
el tipo de retorno, pero no para el parámetro `y`, porque el tiempo de vida de
`y` no tiene ninguna relación con el tiempo de vida de `x` ni con el valor de
retorno.

Cuando se devuelve una referencia desde una función, el parámetro de tiempo de
vida del tipo de retorno debe coincidir con el parámetro de tiempo de vida de uno
de los parámetros. Si la referencia devuelta _no_ se refiere a uno de los
parámetros, debe referirse a un valor creado dentro de esta función. Sin embargo,
eso sería una referencia colgante, porque el valor saldrá del ámbito al final de
la función. Considera este intento de implementación de la función `longest`,
que no compilará:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-09-unrelated-lifetime/src/main.rs:here}}
```

</Listing>

Aquí, aunque hemos especificado un parámetro de tiempo de vida `'a` para el tipo
de retorno, esta implementación no compilará porque el tiempo de vida del valor
de retorno no está relacionado en absoluto con el tiempo de vida de los
parámetros. Este es el mensaje de error que obtenemos:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-09-unrelated-lifetime/output.txt}}
```

El problema es que `result` sale del ámbito y se limpia al final de la función
`longest`. También estamos intentando devolver una referencia a `result` desde
la función. No hay forma de especificar parámetros de tiempo de vida que
cambiaran la referencia colgante, y Rust no nos deja crear una referencia
colgante. En este caso, la mejor solución sería devolver un tipo de dato
propietario en lugar de una referencia, para que la función que llama sea
entonces responsable de limpiar el valor.

En última instancia, la sintaxis de tiempos de vida consiste en conectar los
tiempos de vida de los distintos parámetros y valores de retorno de las
funciones. Una vez conectados, Rust tiene suficiente información para permitir
operaciones seguras en cuanto a memoria y rechazar las operaciones que crearían
punteros colgantes o que de otro modo infringirían la seguridad de memoria.

<!-- Old headings. Do not remove or links may break. -->

<a id="lifetime-annotations-in-struct-definitions"></a>

### En las definiciones de estructuras {#in-struct-definitions}

Hasta ahora, todas las estructuras que hemos definido contienen tipos
propietarios. Podemos definir estructuras que contengan referencias, pero en ese
caso tendríamos que añadir una anotación de tiempo de vida en cada referencia de
la definición de la estructura. El listado 10-24 contiene una estructura llamada
`ImportantExcerpt` que guarda un slice de cadena.

<Listing number="10-24" file-name="src/main.rs" caption="Una estructura que contiene una referencia y que requiere una anotación de tiempo de vida">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-24/src/main.rs}}
```

</Listing>

Esta estructura tiene un único campo, `part`, que contiene un slice de cadena,
es decir, una referencia. Al igual que con los tipos de datos genéricos, declaramos
el nombre del parámetro de tiempo de vida genérico entre corchetes angulares
después del nombre de la estructura para poder usar el parámetro de tiempo de
vida en el cuerpo de la definición. Esta anotación significa que una instancia
de `ImportantExcerpt` no puede sobrevivir a la referencia que contiene en su
campo `part`.

La función `main` que aparece aquí crea una instancia de la estructura
`ImportantExcerpt` que contiene una referencia a la primera frase del `String`
que posee la variable `novel`. Los datos de `novel` existen antes de que se cree
la instancia de `ImportantExcerpt`. Además, `novel` no sale del ámbito hasta
después de que `ImportantExcerpt` salga del ámbito, por lo que la referencia de
la instancia de `ImportantExcerpt` es válida.

### Elisión de tiempos de vida {#lifetime-elision}

Has aprendido que cada referencia tiene un tiempo de vida y que debes
especificar parámetros de tiempo de vida para las funciones o estructuras que
usan referencias. Sin embargo, teníamos una función en el listado 4-9 —que se
muestra de nuevo en el listado 10-25— que compilaba sin anotaciones de tiempo de
vida.

<Listing number="10-25" file-name="src/lib.rs" caption="Una función que definimos en el listado 4-9 y que compilaba sin anotaciones de tiempo de vida, aunque el parámetro y el tipo de retorno son referencias">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-25/src/main.rs:here}}
```

</Listing>

La razón por la que esta función compila sin anotaciones de tiempo de vida es
histórica: en las primeras versiones de Rust (anteriores a la 1.0), este código
no habría compilado, porque cada referencia necesitaba un tiempo de vida
explícito. En aquel entonces, la firma de la función se habría escrito así:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &'a str {
```

Después de escribir mucho código Rust, el equipo de Rust descubrió que los
programadores de Rust introducían las mismas anotaciones de tiempo de vida una y
otra vez en determinadas situaciones. Estas situaciones eran predecibles y
seguían unos cuantos patrones deterministas. Los desarrolladores programaron
estos patrones en el código del compilador para que el *borrow checker* pudiera
inferir los tiempos de vida en esas situaciones y no necesitara anotaciones
explícitas.

Esta parte de la historia de Rust es relevante porque es posible que surjan más
patrones deterministas y se añadan al compilador. En el futuro, es posible que
se necesiten incluso menos anotaciones de tiempo de vida.

Los patrones programados en el análisis de referencias de Rust se llaman
_reglas de elisión de tiempos de vida_. No son reglas que los programadores deban
seguir; son un conjunto de casos concretos que el compilador considerará; si tu
código encaja en ellos, no necesitas escribir los tiempos de vida de forma
explícita.

Las reglas de elisión no proporcionan una inferencia completa. Si, después de
que Rust aplique las reglas, todavía hay ambigüedad sobre qué tiempos de vida
tienen las referencias, el compilador no adivinará cuál debería ser el tiempo de
vida de las referencias restantes. En lugar de adivinar, el compilador te dará
un error que puedes resolver añadiendo las anotaciones de tiempo de vida.

Los tiempos de vida de los parámetros de funciones o métodos se llaman
_tiempos de vida de entrada_, y los tiempos de vida de los valores de retorno se
llaman _tiempos de vida de salida_.

El compilador usa tres reglas para determinar los tiempos de vida de las
referencias cuando no hay anotaciones explícitas. La primera regla se aplica a
los tiempos de vida de entrada, y la segunda y la tercera se aplican a los
tiempos de vida de salida. Si el compilador llega al final de las tres reglas y
todavía hay referencias para las que no puede determinar los tiempos de vida, se
detendrá con un error. Estas reglas se aplican tanto a las definiciones `fn`
como a los bloques `impl`.

La primera regla es que el compilador asigna un parámetro de tiempo de vida a
cada parámetro que sea una referencia. En otras palabras, una función con un
parámetro obtiene un parámetro de tiempo de vida: `fn foo<'a>(x: &'a i32)`; una
función con dos parámetros obtiene dos parámetros de tiempo de vida distintos:
`fn foo<'a, 'b>(x: &'a i32, y: &'b i32)`; y así sucesivamente.

La segunda regla es que, si hay exactamente un parámetro de tiempo de vida de
entrada, ese tiempo de vida se asigna a todos los parámetros de tiempo de vida
de salida: `fn foo<'a>(x: &'a i32) -> &'a i32`.

La tercera regla es que, si hay varios parámetros de tiempo de vida de entrada,
pero uno de ellos es `&self` o `&mut self` porque se trata de un método, el
tiempo de vida de `self` se asigna a todos los parámetros de tiempo de vida de
salida. Esta tercera regla hace que los métodos sean mucho más agradables de leer
y escribir, porque se necesitan menos símbolos.

Imaginemos que somos el compilador. Aplicaremos estas reglas para determinar los
tiempos de vida de las referencias en la firma de la función `first_word` del
listado 10-25. La firma comienza sin ningún tiempo de vida asociado a las
referencias:

```rust,ignore
fn first_word(s: &str) -> &str {
```

Luego, el compilador aplica la primera regla, que especifica que cada parámetro
obtiene su propio tiempo de vida. Lo llamaremos `'a` como de costumbre, así que
ahora la firma es esta:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &str {
```

La segunda regla se aplica porque hay exactamente un tiempo de vida de entrada.
La segunda regla especifica que el tiempo de vida del único parámetro de entrada
se asigna al tiempo de vida de salida, así que ahora la firma es esta:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &'a str {
```

Ahora todas las referencias de esta firma de función tienen tiempos de vida, y
el compilador puede continuar su análisis sin que el programador tenga que anotar
los tiempos de vida en esta firma.

Veamos otro ejemplo, esta vez con la función `longest`, que no tenía parámetros
de tiempo de vida cuando empezamos a trabajar con ella en el listado 10-20:

```rust,ignore
fn longest(x: &str, y: &str) -> &str {
```

Apliquemos la primera regla: cada parámetro obtiene su propio tiempo de vida.
Esta vez tenemos dos parámetros en lugar de uno, así que tenemos dos tiempos de
vida:

```rust,ignore
fn longest<'a, 'b>(x: &'a str, y: &'b str) -> &str {
```

Puedes ver que la segunda regla no se aplica, porque hay más de un tiempo de vida
de entrada. La tercera regla tampoco se aplica, porque `longest` es una función y
no un método, así que ninguno de los parámetros es `self`. Después de repasar las
tres reglas, todavía no hemos determinado cuál es el tiempo de vida del tipo de
retorno. Esta es la razón por la que obtuvimos un error al intentar compilar el
código del listado 10-20: el compilador repasó las reglas de elisión de tiempos
de vida, pero todavía no pudo determinar todos los tiempos de vida de las
referencias de la firma.

Como la tercera regla solo se aplica realmente en las firmas de métodos, a
continuación veremos los tiempos de vida en ese contexto para entender por qué la
tercera regla hace que no tengamos que anotar tiempos de vida en las firmas de
métodos con mucha frecuencia.

<!-- Old headings. Do not remove or links may break. -->

<a id="lifetime-annotations-in-method-definitions"></a>

### En las definiciones de métodos {#in-method-definitions}

Cuando implementamos métodos en una estructura con tiempos de vida, usamos la
misma sintaxis que con los parámetros de tipo genéricos, como se muestra en el
listado 10-11. Dónde declaramos y usamos los parámetros de tiempo de vida depende
de si están relacionados con los campos de la estructura o con los parámetros y
valores de retorno del método.

Los nombres de los tiempos de vida de los campos de una estructura siempre deben
declararse después de la palabra clave `impl` y luego usarse después del nombre
de la estructura, porque esos tiempos de vida forman parte del tipo de la
estructura.

En las firmas de métodos dentro del bloque `impl`, las referencias pueden estar
vinculadas al tiempo de vida de las referencias en los campos de la estructura,
o pueden ser independientes. Además, las reglas de elisión de tiempos de vida a
menudo hacen que las anotaciones de tiempo de vida no sean necesarias en las
firmas de métodos. Veamos algunos ejemplos con la estructura llamada
`ImportantExcerpt` que definimos en el listado 10-24.

Primero, usaremos un método llamado `level` cuyo único parámetro es una
referencia a `self` y cuyo valor de retorno es un `i32`, que no es una referencia
a nada:

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-10-lifetimes-on-methods/src/main.rs:1st}}
```

La declaración del parámetro de tiempo de vida después de `impl` y su uso después
del nombre del tipo son obligatorios, pero, debido a la primera regla de elisión,
no es obligatorio anotar el tiempo de vida de la referencia a `self`.

Aquí tienes un ejemplo en el que se aplica la tercera regla de elisión de
tiempos de vida:

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-10-lifetimes-on-methods/src/main.rs:3rd}}
```

Hay dos tiempos de vida de entrada, así que Rust aplica la primera regla de
elisión y da a `&self` y a `announcement` sus propios tiempos de vida. Luego,
como uno de los parámetros es `&self`, el tipo de retorno obtiene el tiempo de
vida de `&self`, y todos los tiempos de vida han quedado determinados.

### El tiempo de vida estático {#the-static-lifetime}

Un tiempo de vida especial que debemos mencionar es `'static`, que indica que la
referencia en cuestión _puede_ vivir durante toda la duración del programa. Todos
los literales de cadena tienen el tiempo de vida `'static`, que podemos anotar
así:

```rust
let s: &'static str = "I have a static lifetime.";
```

El texto de esta cadena se almacena directamente en el binario del programa, que
siempre está disponible. Por lo tanto, el tiempo de vida de todos los literales
de cadena es `'static`.

Es posible que veas sugerencias en los mensajes de error para usar el tiempo de
vida `'static`. Pero antes de especificar `'static` como el tiempo de vida de una
referencia, piensa si la referencia que tienes realmente vive durante toda la
vida de tu programa y si quieres que lo haga. La mayoría de las veces, un mensaje
de error que sugiere el tiempo de vida `'static` se debe a un intento de crear
una referencia colgante o a una discrepancia entre los tiempos de vida
disponibles. En esos casos, la solución es corregir esos problemas, no
especificar el tiempo de vida `'static`.

<!-- Old headings. Do not remove or links may break. -->

<a id="generic-type-parameters-trait-bounds-and-lifetimes-together"></a>

## Parámetros de tipo genéricos, restricciones de trait y tiempos de vida {#generic-type-parameters-trait-bounds-and-lifetimes}

¡Veamos brevemente la sintaxis para especificar parámetros de tipo genéricos,
restricciones de trait y tiempos de vida en una sola función!

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-11-generics-traits-and-lifetimes/src/main.rs:here}}
```

Esta es la función `longest` del listado 10-21, que devuelve el más largo de dos
slices de cadena. Pero ahora tiene un parámetro adicional llamado `ann` del tipo
genérico `T`, que puede completarse con cualquier tipo que implemente el trait
`Display`, como especifica la cláusula `where`. Este parámetro adicional se
imprimirá usando `{}`, y por eso es necesaria la restricción de trait `Display`.
Como los tiempos de vida son un tipo de genérico, las declaraciones del
parámetro de tiempo de vida `'a` y del parámetro de tipo genérico `T` van en la
misma lista entre corchetes angulares después del nombre de la función.

## Resumen {#summary}

¡Hemos cubierto mucho en este capítulo! Ahora que conoces los parámetros de tipo
genéricos, los traits y las restricciones de trait, y los parámetros de tiempo
de vida genéricos, estás listo para escribir código sin repetición que funcione
en muchas situaciones distintas. Los parámetros de tipo genéricos te permiten
aplicar el código a distintos tipos. Los traits y las restricciones de trait
garantizan que, aunque los tipos sean genéricos, tengan el comportamiento que el
código necesita. Aprendiste a usar anotaciones de tiempo de vida para garantizar
que este código flexible no tenga referencias colgantes. ¡Y todo este análisis
ocurre en tiempo de compilación, lo que no afecta al rendimiento en tiempo de
ejecución!

Lo creas o no, hay mucho más que aprender sobre los temas que tratamos en este
capítulo: el capítulo 18 analiza los objetos trait (*trait objects*), que son
otra forma de usar traits. También hay escenarios más complejos relacionados con
las anotaciones de tiempo de vida que solo necesitarás en situaciones muy
avanzadas; para esos casos, deberías leer la [Referencia de Rust][reference].
Pero a continuación aprenderás a escribir pruebas en Rust para asegurarte de que
tu código funcione como debería.

[references-and-borrowing]: ch04-02-references-and-borrowing.html#references-and-borrowing
[string-slices-as-parameters]: ch04-03-slices.html#string-slices-as-parameters
[reference]: ../reference/trait-bounds.html
