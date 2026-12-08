## Cómo escribir pruebas {#how-to-write-tests}

Las _pruebas_ son funciones de Rust que verifican que el código que no es de
prueba funciona de la manera esperada. El cuerpo de las funciones de prueba
suele realizar estas tres acciones:

- Preparar los datos o el estado necesarios.
- Ejecutar el código que quieres probar.
- Afirmar que los resultados son los que esperas.

Veamos las características que Rust proporciona específicamente para escribir
pruebas que realicen estas acciones, entre las que se incluyen el atributo
`test`, algunas macros y el atributo `should_panic`.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-anatomy-of-a-test-function"></a>

### Estructurar las funciones de prueba {#structuring-test-functions}

En su forma más simple, una prueba en Rust es una función anotada con el
atributo `test`. Los atributos son metadatos sobre partes del código de Rust; un
ejemplo es el atributo `derive` que usamos con las estructuras en el capítulo 5.
Para convertir una función en una función de prueba, añade `#[test]` en la línea
anterior a `fn`. Cuando ejecutes tus pruebas con el comando `cargo test`, Rust
compilará un binario de pruebas que ejecuta las funciones anotadas e informa de
si cada función de prueba pasa o falla.

Siempre que creamos un nuevo proyecto de biblioteca con Cargo, se genera
automáticamente un módulo de pruebas con una función de prueba. Este módulo te
ofrece una plantilla para escribir tus pruebas, de modo que no tengas que
consultar la estructura y la sintaxis exactas cada vez que inicies un proyecto
nuevo. ¡Puedes añadir tantas funciones de prueba adicionales y tantos módulos de
prueba como quieras!

Exploraremos algunos aspectos de cómo funcionan las pruebas experimentando con
la prueba de la plantilla antes de probar código real. Después escribiremos
algunas pruebas del mundo real que llaman a código que hemos escrito y afirman
que su comportamiento es correcto.

Vamos a crear un nuevo proyecto de biblioteca llamado `adder` que sumará dos
números:

```console
$ cargo new adder --lib
     Created library `adder` project
$ cd adder
```

El contenido del archivo _src/lib.rs_ de tu biblioteca `adder` debería ser como
el del listado 11-1.

<Listing number="11-1" file-name="src/lib.rs" caption="El código generado automáticamente por `cargo new`">

<!-- manual-regeneration
cd listings/ch11-writing-automated-tests
rm -rf listing-11-01
cargo new listing-11-01 --lib --name adder
cd listing-11-01
echo "$ cargo test" > output.txt
RUSTFLAGS="-A unused_variables -A dead_code" RUST_TEST_THREADS=1 cargo test >> output.txt 2>&1
git diff output.txt # commit any relevant changes; discard irrelevant ones
cd ../../..
-->

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-01/src/lib.rs}}
```

</Listing>

El archivo comienza con una función `add` de ejemplo para que tengamos algo que
probar.

Por ahora, centrémonos únicamente en la función `it_works`. Fíjate en la
anotación `#[test]`: este atributo indica que se trata de una función de prueba,
así que el ejecutor de pruebas sabe que debe tratar esta función como una
prueba. También podríamos tener funciones que no sean de prueba en el módulo
`tests` para ayudar a preparar escenarios comunes o realizar operaciones
comunes, por lo que siempre debemos indicar qué funciones son pruebas.

El cuerpo de la función de ejemplo usa la macro `assert_eq!` para afirmar que
`result`, que contiene el resultado de llamar a `add` con 2 y 2, es igual a 4.
Esta aserción sirve como ejemplo del formato de una prueba típica. Ejecutémosla
para ver que esta prueba pasa.

El comando `cargo test` ejecuta todas las pruebas de nuestro proyecto, como se
muestra en el listado 11-2.

<Listing number="11-2" caption="La salida de ejecutar la prueba generada automáticamente">

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-01/output.txt}}
```

</Listing>

Cargo compiló y ejecutó la prueba. Vemos la línea `running 1 test`. La línea
siguiente muestra el nombre de la función de prueba generada, llamada
`tests::it_works`, y que el resultado de ejecutar esa prueba es `ok`. El resumen
general `test result: ok.` significa que todas las pruebas pasaron, y la parte
que dice `1 passed; 0 failed` contabiliza el número de pruebas que pasaron o
fallaron.

Es posible marcar una prueba como ignorada para que no se ejecute en una
ejecución concreta; lo veremos en la sección [«Ignorar pruebas a menos que se
soliciten específicamente»][ignoring]<!-- ignore --> más adelante en este
capítulo. Como no lo hemos hecho aquí, el resumen muestra `0 ignored`. También
podemos pasar un argumento al comando `cargo test` para ejecutar únicamente las
pruebas cuyo nombre coincida con una cadena; esto se llama _filtrado_ y lo
veremos en la sección [«Ejecutar un subconjunto de pruebas por
nombre»][subset]<!-- ignore -->. Aquí no hemos filtrado las pruebas que se
ejecutan, así que el final del resumen muestra `0 filtered out`.

La estadística `0 measured` es para las pruebas de rendimiento (*benchmark*)
que miden el rendimiento del código. En el momento de escribir esto, estas
pruebas solo están disponibles en el canal *nightly* de Rust. Consulta
[la documentación sobre las pruebas de rendimiento][bench] para obtener más
información.

La siguiente parte de la salida de las pruebas, que comienza en `Doc-tests
adder`, corresponde a los resultados de las pruebas de documentación. Todavía no
tenemos ninguna prueba de documentación, pero Rust puede compilar cualquier
ejemplo de código que aparezca en la documentación de nuestra API. ¡Esta
característica ayuda a mantener la documentación y el código sincronizados!
Veremos cómo escribir pruebas de documentación en la sección [«Comentarios de
documentación como pruebas»][doc-comments]<!-- ignore --> del capítulo 14. Por
ahora, ignoraremos la salida de `Doc-tests`.

Empecemos a personalizar la prueba según nuestras necesidades. Primero, cambia
el nombre de la función `it_works` por otro, como `exploration`, así:

<span class="filename">Archivo: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-01-changing-test-name/src/lib.rs}}
```

Luego, ejecuta `cargo test` de nuevo. Ahora la salida muestra `exploration` en
lugar de `it_works`:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-01-changing-test-name/output.txt}}
```

Ahora añadiremos otra prueba, pero esta vez haremos una prueba que falle. Las
pruebas fallan cuando algo en la función de prueba hace panic. Cada prueba se
ejecuta en un hilo nuevo, y cuando el hilo principal ve que un hilo de prueba ha
muerto, la prueba se marca como fallida. En el capítulo 9 hablamos de que la
forma más sencilla de provocar un panic es llamar a la macro `panic!`. Introduce
la nueva prueba como una función llamada `another`, de modo que tu archivo
_src/lib.rs_ quede como el listado 11-3.

<Listing number="11-3" file-name="src/lib.rs" caption="Añadir una segunda prueba que fallará porque llamamos a la macro `panic!`">

```rust,panics,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-03/src/lib.rs}}
```

</Listing>

Ejecuta las pruebas de nuevo con `cargo test`. La salida debería parecerse a la
del listado 11-4, que muestra que nuestra prueba `exploration` pasó y que
`another` falló.

<Listing number="11-4" caption="Resultados de las pruebas cuando una prueba pasa y otra falla">

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-03/output.txt}}
```

</Listing>

<!-- manual-regeneration
rg panicked listings/ch11-writing-automated-tests/listing-11-03/output.txt
check the line number of the panic matches the line number in the following paragraph
 -->

En lugar de `ok`, la línea `test tests::another` muestra `FAILED`. Aparecen dos
secciones nuevas entre los resultados individuales y el resumen: la primera
muestra el motivo detallado de cada fallo de prueba. En este caso, obtenemos los
detalles de que `tests::another` falló porque hizo panic con el mensaje `Make
this test fail` en la línea 17 del archivo _src/lib.rs_. La siguiente sección
enumera solo los nombres de todas las pruebas que fallan, lo cual es útil cuando
hay muchas pruebas y mucha salida detallada de pruebas fallidas. Podemos usar el
nombre de una prueba fallida para ejecutar solo esa prueba y depurarla con más
facilidad; hablaremos más de las formas de ejecutar pruebas en la sección
[«Controlar cómo se ejecutan las
pruebas»][controlling-how-tests-are-run]<!-- ignore -->.

La línea del resumen se muestra al final: en general, el resultado de nuestras
pruebas es `FAILED`. Teníamos una prueba que pasó y otra que falló.

Ahora que has visto cómo son los resultados de las pruebas en distintos
escenarios, veamos algunas macros distintas de `panic!` que son útiles en las
pruebas.

<!-- Old headings. Do not remove or links may break. -->

<a id="checking-results-with-the-assert-macro"></a>

### Comprobar resultados con `assert!` {#checking-results-with-assert}

La macro `assert!`, proporcionada por la biblioteca estándar, es útil cuando
quieres asegurarte de que alguna condición de una prueba se evalúa como `true`.
Le damos a la macro `assert!` un argumento que se evalúa como un booleano. Si el
valor es `true`, no ocurre nada y la prueba pasa. Si el valor es `false`, la
macro `assert!` llama a `panic!` para provocar que la prueba falle. Usar la
macro `assert!` nos ayuda a comprobar que nuestro código funciona de la manera
que pretendemos.

En el listado 5-15 del capítulo 5 usamos una estructura `Rectangle` y un método
`can_hold`, que se repiten aquí en el listado 11-5. Pongamos este código en el
archivo _src/lib.rs_ y después escribamos algunas pruebas para él usando la
macro `assert!`.

<Listing number="11-5" file-name="src/lib.rs" caption="La estructura `Rectangle` y su método `can_hold` del capítulo 5">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-05/src/lib.rs}}
```

</Listing>

El método `can_hold` devuelve un booleano, lo que significa que es un caso de
uso perfecto para la macro `assert!`. En el listado 11-6, escribimos una prueba
que ejercita el método `can_hold` creando una instancia de `Rectangle` que tiene
un ancho de 8 y un alto de 7, y afirmando que puede contener otra instancia de
`Rectangle` que tiene un ancho de 5 y un alto de 1.

<Listing number="11-6" file-name="src/lib.rs" caption="Una prueba para `can_hold` que comprueba si un rectángulo más grande puede contener realmente a uno más pequeño">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-06/src/lib.rs:here}}
```

</Listing>

Fíjate en la línea `use super::*;` dentro del módulo `tests`. El módulo `tests`
es un módulo normal que sigue las reglas de visibilidad habituales que vimos en
el capítulo 7, en la sección [«Rutas para hacer referencia a un elemento en el
árbol de módulos»][paths-for-referring-to-an-item-in-the-module-tree]
<!-- ignore -->. Como el módulo `tests` es un módulo interno, necesitamos traer
el código bajo prueba del módulo externo al ámbito del módulo interno. Aquí
usamos una importación global (*glob*), de modo que todo lo que definamos en el
módulo externo esté disponible para este módulo `tests`.

Hemos llamado a nuestra prueba `larger_can_hold_smaller` y hemos creado las dos
instancias de `Rectangle` que necesitamos. Después llamamos a la macro `assert!`
y le pasamos el resultado de llamar a `larger.can_hold(&smaller)`. Se supone que
esta expresión devuelve `true`, así que nuestra prueba debería pasar.
¡Averigüémoslo!

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-06/output.txt}}
```

¡Pasa! Añadamos otra prueba, esta vez afirmando que un rectángulo más pequeño
no puede contener un rectángulo más grande:

<span class="filename">Archivo: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-02-adding-another-rectangle-test/src/lib.rs:here}}
```

Como el resultado correcto de la función `can_hold` en este caso es `false`,
necesitamos negar ese resultado antes de pasarlo a la macro `assert!`. Como
resultado, nuestra prueba pasará si `can_hold` devuelve `false`:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-02-adding-another-rectangle-test/output.txt}}
```

¡Dos pruebas que pasan! Ahora veamos qué ocurre con los resultados de nuestras
pruebas cuando introducimos un error en nuestro código. Cambiaremos la
implementación del método `can_hold` reemplazando el signo mayor que (`>`) por
un signo menor que (`<`) cuando compara los anchos:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-03-introducing-a-bug/src/lib.rs:here}}
```

Ejecutar las pruebas ahora produce lo siguiente:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-03-introducing-a-bug/output.txt}}
```

¡Nuestras pruebas detectaron el error! Como `larger.width` es `8` y
`smaller.width` es `5`, la comparación de los anchos en `can_hold` ahora
devuelve `false`: 8 no es menor que 5.

<!-- Old headings. Do not remove or links may break. -->

<a id="testing-equality-with-the-assert_eq-and-assert_ne-macros"></a>

### Probar la igualdad con `assert_eq!` y `assert_ne!` {#testing-equality-with-assert_eq-and-assert_ne}

Una forma habitual de verificar la funcionalidad es comprobar la igualdad entre
el resultado del código bajo prueba y el valor que esperas que devuelva el
código. Podrías hacerlo usando la macro `assert!` y pasándole una expresión con
el operador `==`. Sin embargo, esta prueba es tan común que la biblioteca
estándar proporciona un par de macros —`assert_eq!` y `assert_ne!`— para
realizar esta comprobación de forma más cómoda. Estas macros comparan dos
argumentos para determinar su igualdad o desigualdad, respectivamente. También
imprimen los dos valores si la aserción falla, lo que facilita ver _por qué_
falló la prueba; en cambio, la macro `assert!` solo indica que recibió un valor
`false` para la expresión `==`, sin imprimir los valores que dieron lugar a ese
`false`.

En el listado 11-7, escribimos una función llamada `add_two` que suma `2` a su
parámetro y después probamos esta función usando la macro `assert_eq!`.

<Listing number="11-7" file-name="src/lib.rs" caption="Probar la función `add_two` con la macro `assert_eq!`">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-07/src/lib.rs}}
```

</Listing>

¡Comprobemos que pasa!

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-07/output.txt}}
```

Creamos una variable llamada `result` que contiene el resultado de llamar a
`add_two(2)`. Después pasamos `result` y `4` como argumentos a la macro
`assert_eq!`. La línea de salida de esta prueba es
`test tests::it_adds_two ... ok`, y el texto `ok` indica que nuestra prueba
pasó.

Introduzcamos un error en nuestro código para ver cómo es `assert_eq!` cuando
falla. Cambia la implementación de la función `add_two` para que sume `3` en su
lugar:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-04-bug-in-add-two/src/lib.rs:here}}
```

Ejecuta las pruebas de nuevo:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-04-bug-in-add-two/output.txt}}
```

¡Nuestra prueba detectó el error! La prueba `tests::it_adds_two` falló, y el
mensaje nos dice que la aserción que falló fue `left == right` y cuáles son los
valores de `left` y `right`. Este mensaje nos ayuda a empezar a depurar: el
argumento `left`, donde teníamos el resultado de llamar a `add_two(2)`, era `5`,
pero el argumento `right` era `4`. Puedes imaginar que esto sería especialmente
útil cuando tengamos muchas pruebas en marcha.

Ten en cuenta que, en algunos lenguajes y marcos de prueba, los parámetros de
las funciones de aserción de igualdad se llaman `expected` y `actual`, y el
orden en que especificamos los argumentos importa. Sin embargo, en Rust se
llaman `left` y `right`, y el orden en que especificamos el valor que esperamos
y el valor que produce el código no importa. Podríamos escribir la aserción de
esta prueba como `assert_eq!(4, result)`, lo que daría como resultado el mismo
mensaje de fallo que muestra `` assertion `left == right` failed ``.

La macro `assert_ne!` pasará si los dos valores que le damos no son iguales y
fallará si lo son. Esta macro es más útil en los casos en los que no estamos
seguros de cuál _será_ un valor, pero sabemos cuál _no debería_ ser
definitivamente. Por ejemplo, si estamos probando una función que garantiza que
cambiará su entrada de alguna manera, pero la forma en que se cambia la entrada
depende del día de la semana en que ejecutamos las pruebas, lo mejor que
podríamos afirmar es que la salida de la función no es igual a la entrada.

Internamente, las macros `assert_eq!` y `assert_ne!` usan los operadores
`==` y `!=`, respectivamente. Cuando las aserciones fallan, estas macros
imprimen sus argumentos con el formato de depuración, lo que significa que los
valores comparados deben implementar los traits `PartialEq` y `Debug`. Todos
los tipos primitivos y la mayoría de los tipos de la biblioteca estándar
implementan estos traits. Para las estructuras y enumeraciones que definas tú
mismo, necesitarás implementar `PartialEq` para afirmar la igualdad de esos
tipos. También necesitarás implementar `Debug` para imprimir los valores cuando
la aserción falle. Como ambos traits son traits derivables, como se mencionó en
el listado 5-12 del capítulo 5, esto normalmente es tan sencillo como añadir la
anotación `#[derive(PartialEq, Debug)]` a la definición de tu estructura o
enumeración. Consulta el apéndice C,
[«Traits derivables»][derivable-traits]<!-- ignore -->, para obtener más
detalles sobre estos y otros traits derivables.

### Añadir mensajes de fallo personalizados {#adding-custom-failure-messages}

También puedes añadir un mensaje personalizado que se imprima con el mensaje de
fallo como argumentos opcionales de las macros `assert!`, `assert_eq!` y
`assert_ne!`. Cualquier argumento especificado después de los argumentos
obligatorios se pasa a la macro `format!` (analizada en [«Concatenar con `+` o
`format!`»][concatenating]<!--
ignore --> en el capítulo 8), así que puedes pasar una cadena de formato que
contenga marcadores de posición `{}` y los valores que irán en esos marcadores.
Los mensajes personalizados son útiles para documentar qué significa una
aserción; cuando una prueba falla, tendrás una idea más clara de cuál es el
problema del código.

Por ejemplo, supongamos que tenemos una función que saluda a las personas por
su nombre y queremos comprobar que el nombre que pasamos a la función aparece
en la salida:

<span class="filename">Archivo: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-05-greeter/src/lib.rs}}
```

Los requisitos de este programa aún no se han acordado, y estamos bastante
seguros de que el texto `Hello` al principio del saludo cambiará. Decidimos que
no queremos tener que actualizar la prueba cuando cambien los requisitos, así
que, en lugar de comprobar la igualdad exacta con el valor devuelto por la
función `greeting`, solo afirmaremos que la salida contiene el texto del
parámetro de entrada.

Ahora introduzcamos un error en este código cambiando `greeting` para que
excluya `name` y veamos cómo es el fallo de prueba predeterminado:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-06-greeter-with-bug/src/lib.rs:here}}
```

Ejecutar esta prueba produce lo siguiente:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-06-greeter-with-bug/output.txt}}
```

Este resultado solo indica que la aserción falló y en qué línea está. Un mensaje
de fallo más útil imprimiría el valor de la función `greeting`. Añadamos un
mensaje de fallo personalizado compuesto por una cadena de formato con un
marcador de posición rellenado con el valor real que obtuvimos de la función
`greeting`:

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-07-custom-failure-message/src/lib.rs:here}}
```

Ahora, cuando ejecutemos la prueba, obtendremos un mensaje de error más
informativo:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-07-custom-failure-message/output.txt}}
```

Podemos ver el valor que obtuvimos realmente en la salida de la prueba, lo que
nos ayudaría a depurar qué ocurrió en lugar de qué esperábamos que ocurriera.

### Comprobar panics con `should_panic` {#checking-for-panics-with-should_panic}

Además de comprobar los valores de retorno, es importante comprobar que nuestro
código maneja las condiciones de error como esperamos. Por ejemplo, considera el
tipo `Guess` que creamos en el capítulo 9, listado 9-13. Otro código que usa
`Guess` depende de la garantía de que las instancias de `Guess` contendrán solo
valores entre 1 y 100. Podemos escribir una prueba que asegure que intentar
crear una instancia de `Guess` con un valor fuera de ese rango provoca un panic.

Para ello, añadimos el atributo `should_panic` a nuestra función de prueba. La
prueba pasa si el código dentro de la función hace panic; la prueba falla si el
código dentro de la función no hace panic.

El listado 11-8 muestra una prueba que comprueba que las condiciones de error de
`Guess::new` se producen cuando esperamos que se produzcan.

<Listing number="11-8" file-name="src/lib.rs" caption="Probar que una condición provocará un `panic!`">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-08/src/lib.rs}}
```

</Listing>

Colocamos el atributo `#[should_panic]` después del atributo `#[test]` y antes
de la función de prueba a la que se aplica. Veamos el resultado cuando esta
prueba pasa:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-08/output.txt}}
```

¡Se ve bien! Ahora introduzcamos un error en nuestro código eliminando la
condición que hace que la función `new` provoque un panic si el valor es mayor
que 100:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-08-guess-with-bug/src/lib.rs:here}}
```

Cuando ejecutemos la prueba del listado 11-8, fallará:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-08-guess-with-bug/output.txt}}
```

No obtenemos un mensaje muy útil en este caso, pero cuando miramos la función de
prueba, vemos que está anotada con `#[should_panic]`. El fallo que obtuvimos
significa que el código de la función de prueba no provocó un panic.

Las pruebas que usan `should_panic` pueden ser imprecisas. Una prueba
`should_panic` pasaría incluso si la prueba provoca un panic por un motivo
distinto del que esperábamos. Para hacer más precisas las pruebas
`should_panic`, podemos añadir un parámetro opcional `expected` al atributo
`should_panic`. El arnés de pruebas (*test harness*) comprobará que el mensaje
de fallo contiene el texto proporcionado. Por ejemplo, considera el código
modificado de `Guess` en el listado 11-9, donde la función `new` provoca un
panic con mensajes distintos según si el valor es demasiado pequeño o demasiado
grande.

<Listing number="11-9" file-name="src/lib.rs" caption="Probar un `panic!` con un mensaje de panic que contiene una subcadena especificada">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-09/src/lib.rs:here}}
```

</Listing>

Esta prueba pasará porque el valor que pusimos en el parámetro `expected` del
atributo `should_panic` es una subcadena del mensaje con el que la función
`Guess::new` provoca el panic. Podríamos haber especificado todo el mensaje de
panic que esperamos, que en este caso sería `Guess value must be less than or
equal to 100, got 200`. Lo que elijas especificar depende de qué parte del
mensaje de panic sea única o dinámica y de la precisión que quieras en tu
prueba. En este caso, una subcadena del mensaje de panic basta para asegurar que
el código de la función de prueba ejecuta el caso `else if value > 100`.

Para ver qué ocurre cuando una prueba `should_panic` con un mensaje `expected`
falla, introduzcamos de nuevo un error en nuestro código intercambiando los
cuerpos de los bloques `if value < 1` y `else if value > 100`:

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-09-guess-with-panic-msg-bug/src/lib.rs:here}}
```

Esta vez, cuando ejecutemos la prueba `should_panic`, fallará:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-09-guess-with-panic-msg-bug/output.txt}}
```

El mensaje de fallo indica que esta prueba efectivamente provocó un panic como
esperábamos, pero el mensaje de panic no incluía la cadena esperada `less than
or equal to 100`. El mensaje de panic que sí obtuvimos en este caso fue `Guess
value must be greater than or equal to 1, got 200`. ¡Ahora podemos empezar a
averiguar dónde está nuestro error!

### Usar `Result<T, E>` en las pruebas {#using-resultt-e-in-tests}

Todas nuestras pruebas hasta ahora hacen panic cuando fallan. ¡También podemos
escribir pruebas que usen `Result<T, E>`! Aquí está la prueba del listado 11-1,
reescrita para usar `Result<T, E>` y devolver un `Err` en lugar de provocar un
panic:

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-10-result-in-tests/src/lib.rs:here}}
```

La función `it_works` ahora tiene el tipo de retorno `Result<(), String>`. En el
cuerpo de la función, en lugar de llamar a la macro `assert_eq!`, devolvemos
`Ok(())` cuando la prueba pasa y un `Err` con un `String` dentro cuando la
prueba falla.

Escribir pruebas de modo que devuelvan un `Result<T, E>` te permite usar el
operador de signo de interrogación en el cuerpo de las pruebas, lo que puede ser
una forma cómoda de escribir pruebas que deben fallar si cualquier operación
dentro de ellas devuelve una variante `Err`.

No puedes usar la anotación `#[should_panic]` en pruebas que usan `Result<T,
E>`. Para afirmar que una operación devuelve una variante `Err`, _no_ uses el
operador de signo de interrogación sobre el valor `Result<T, E>`. En su lugar,
usa `assert!(value.is_err())`.

Ahora que conoces varias formas de escribir pruebas, veamos qué ocurre cuando
ejecutamos nuestras pruebas y exploremos las distintas opciones que podemos usar
con `cargo test`.

[concatenating]: ch08-02-strings.html#concatenating-with--or-format
[bench]: ../unstable-book/library-features/test.html
[ignoring]: ch11-02-running-tests.html#ignoring-tests-unless-specifically-requested
[subset]: ch11-02-running-tests.html#running-a-subset-of-tests-by-name
[controlling-how-tests-are-run]: ch11-02-running-tests.html#controlling-how-tests-are-run
[derivable-traits]: appendix-03-derivable-traits.html
[doc-comments]: ch14-02-publishing-to-crates-io.html#documentation-comments-as-tests
[paths-for-referring-to-an-item-in-the-module-tree]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
