<!-- Old headings. Do not remove or links may break. -->
<a id="developing-the-librarys-functionality-with-test-driven-development"></a>

## Añadir funcionalidad con desarrollo guiado por pruebas {#adding-functionality-with-test-driven-development}

Ahora que tenemos la lógica de búsqueda en _src/lib.rs_ separada de la función
`main`, es mucho más fácil escribir pruebas para la funcionalidad principal de
nuestro código. Podemos llamar directamente a las funciones con distintos
argumentos y comprobar los valores de retorno sin tener que invocar nuestro
binario desde la línea de comandos.

En esta sección, añadiremos la lógica de búsqueda al programa `minigrep`
siguiendo el proceso de desarrollo guiado por pruebas (TDD), que consta de los
siguientes pasos:

1. Escribe una prueba que falle y ejecútala para asegurarte de que falla por la
   razón que esperas.
2. Escribe o modifica solo el código necesario para que la nueva prueba pase.
3. Refactoriza el código que acabas de añadir o cambiar y asegúrate de que las
   pruebas siguen pasando.
4. ¡Repite desde el paso 1!

Aunque es solo una de las muchas formas de escribir software, el TDD puede
ayudar a orientar el diseño del código. Escribir la prueba antes que el código
que la hace pasar ayuda a mantener una cobertura de pruebas alta durante todo el
proceso.

Aplicaremos desarrollo guiado por pruebas a la implementación de la
funcionalidad que se encargará de buscar la cadena de consulta en el contenido
del archivo y de producir una lista de líneas que coincidan con la consulta.
Añadiremos esta funcionalidad en una función llamada `search`.

### Escribir una prueba que falla {#writing-a-failing-test}

En _src/lib.rs_, añadiremos un módulo `tests` con una función de prueba, como
hicimos en el [capítulo 11][ch11-anatomy]<!-- ignore -->. La función de prueba
especifica el comportamiento que queremos que tenga la función `search`:
recibirá una consulta y el texto donde buscar, y devolverá solo las líneas del
texto que contengan la consulta. El listado 12-15 muestra esta prueba.

<Listing number="12-15" file-name="src/lib.rs" caption="Crear una prueba que falla para la función `search` de la funcionalidad que desearíamos tener">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-15/src/lib.rs:here}}
```

</Listing>

Esta prueba busca la cadena `"duct"`. El texto en el que buscamos consta de tres
líneas y solo una de ellas contiene `"duct"` (ten en cuenta que la barra
invertida después de la comilla doble de apertura indica a Rust que no coloque
un carácter de salto de línea al principio del contenido de este literal de
cadena). Afirmamos que el valor devuelto por la función `search` contiene solo
la línea que esperamos.

Si ejecutamos esta prueba, de momento fallará porque la macro `unimplemented!`
provoca un panic con el mensaje «not implemented». De acuerdo con los principios
del TDD, daremos un pequeño paso añadiendo solo el código necesario para que la
prueba no entre en panic al llamar a la función: definiremos la función `search`
para que siempre devuelva un vector vacío, como se muestra en el listado 12-16.
Entonces, la prueba debería compilar y fallar, porque un vector vacío no
coincide con un vector que contiene la línea `"safe, fast, productive."`.

<Listing number="12-16" file-name="src/lib.rs" caption="Definir solo la parte necesaria de la función `search` para que llamarla no provoque un panic">

```rust,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-16/src/lib.rs:here}}
```

</Listing>

Ahora analicemos por qué necesitamos definir un tiempo de vida (*lifetime*)
explícito `'a` en la firma de `search` y usar ese tiempo de vida con el
argumento `contents` y el valor de retorno. Recuerda que en el [capítulo
10][ch10-lifetimes]<!-- ignore --> los parámetros de tiempo de vida especifican
qué tiempo de vida de los argumentos está conectado con el tiempo de vida del
valor de retorno. En este caso, indicamos que el vector devuelto debe contener
slices de cadena que referencian slices del argumento `contents` (y no del
argumento `query`).

En otras palabras, le decimos a Rust que los datos devueltos por la función
`search` vivirán tanto como los datos que se pasan a la función `search` en el
argumento `contents`. ¡Esto es importante! Los datos a los que se hace
referencia _mediante_ un slice deben ser válidos para que la referencia sea
válida; si el compilador asume que estamos creando slices de cadena de `query`
en lugar de `contents`, hará incorrectamente su comprobación de seguridad.

Si olvidamos las anotaciones de tiempo de vida e intentamos compilar esta
función, obtendremos este error:

```console
{{#include ../listings/ch12-an-io-project/output-only-02-missing-lifetimes/output.txt}}
```

Rust no puede saber cuál de los dos parámetros necesitamos para la salida, así
que tenemos que decírselo explícitamente. Ten en cuenta que el texto de ayuda
sugiere especificar el mismo parámetro de tiempo de vida para todos los
parámetros y el tipo de salida, ¡lo cual es incorrecto! Como `contents` es el
parámetro que contiene todo nuestro texto y queremos devolver las partes de ese
texto que coincidan, sabemos que `contents` es el único parámetro que debe
conectarse al valor de retorno mediante la sintaxis de tiempos de vida.

Otros lenguajes de programación no requieren que conectes los argumentos con los
valores de retorno en la firma, pero esta práctica resultará más fácil con el
tiempo. Puede que quieras comparar este ejemplo con los ejemplos de la sección
[«Validar referencias con tiempos de vida»][validating-references-with-lifetimes]<!--
ignore --> del capítulo 10.

### Escribir el código que haga pasar la prueba {#writing-code-to-pass-the-test}

Actualmente, nuestra prueba falla porque siempre devolvemos un vector vacío.
Para solucionarlo e implementar `search`, nuestro programa debe seguir estos
pasos:

1. Itera por cada línea del contenido.
2. Comprueba si la línea contiene nuestra cadena de consulta.
3. Si la contiene, añádela a la lista de valores que devolvemos.
4. Si no la contiene, no hagas nada.
5. Devuelve la lista de resultados que coinciden.

Vayamos paso a paso, empezando por iterar por las líneas.

#### Iterar por las líneas con el método `lines` {#iterating-through-lines-with-the-lines-method}

Rust tiene un método útil para manejar la iteración de cadenas línea por línea,
convenientemente llamado `lines`, que funciona como se muestra en el listado
12-17. Ten en cuenta que esto aún no compilará.

<Listing number="12-17" file-name="src/lib.rs" caption="Iterar por cada línea de `contents`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-17/src/lib.rs:here}}
```

</Listing>

El método `lines` devuelve un iterador. Hablaremos de los iteradores en
profundidad en el [capítulo 13][ch13-iterators]<!-- ignore -->. Pero recuerda
que viste esta forma de usar un iterador en el [listado 3-5][ch3-iter]<!--
ignore -->, donde usamos un bucle `for` con un iterador para ejecutar código en
cada elemento de una colección.

#### Buscar la consulta en cada línea {#searching-each-line-for-the-query}

A continuación, comprobaremos si la línea actual contiene nuestra cadena de
consulta. Por suerte, las cadenas tienen un método muy útil llamado `contains`
que hace esto por nosotros. Añade una llamada al método `contains` en la función
`search`, como se muestra en el listado 12-18. Ten en cuenta que esto todavía no
compilará.

<Listing number="12-18" file-name="src/lib.rs" caption="Añadir funcionalidad para comprobar si la línea contiene la cadena en `query`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-18/src/lib.rs:here}}
```

</Listing>

Por ahora, estamos construyendo la funcionalidad poco a poco. Para que el código
compile, necesitamos devolver un valor desde el cuerpo, tal como indicamos que
haríamos en la firma de la función.

#### Almacenar las líneas coincidentes {#storing-matching-lines}

Para terminar esta función, necesitamos una forma de almacenar las líneas
coincidentes que queremos devolver. Para ello, podemos crear un vector mutable
antes del bucle `for` y llamar al método `push` para almacenar una `line` en el
vector. Después del bucle `for`, devolvemos el vector, como se muestra en el
listado 12-19.

<Listing number="12-19" file-name="src/lib.rs" caption="Almacenar las líneas que coinciden para poder devolverlas">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-19/src/lib.rs:here}}
```

</Listing>

Ahora la función `search` debería devolver solo las líneas que contienen
`query`, y nuestra prueba debería pasar. Ejecutemos la prueba:

```console
{{#include ../listings/ch12-an-io-project/listing-12-19/output.txt}}
```

Nuestra prueba pasó, así que sabemos que funciona.

En este punto, podríamos considerar oportunidades para refactorizar la
implementación de la función de búsqueda manteniendo las pruebas en verde para
conservar la misma funcionalidad. El código de la función de búsqueda no está
mal, pero no aprovecha algunas características útiles de los iteradores.
Volveremos a este ejemplo en el [capítulo 13][ch13-iterators]<!-- ignore -->,
donde exploraremos los iteradores en detalle y veremos cómo mejorarlo.

¡Ahora todo el programa debería funcionar! Probémoslo, primero con una palabra
que debería devolver exactamente una línea del poema de Emily Dickinson: _frog_.

```console
{{#include ../listings/ch12-an-io-project/no-listing-02-using-search-in-run/output.txt}}
```

¡Genial! Ahora probemos una palabra que coincida con varias líneas, como
_body_:

```console
{{#include ../listings/ch12-an-io-project/output-only-03-multiple-matches/output.txt}}
```

Y, por último, asegurémonos de que no obtenemos ninguna línea cuando buscamos
una palabra que no aparece en el poema, como _monomorphization_:

```console
{{#include ../listings/ch12-an-io-project/output-only-04-no-matches/output.txt}}
```

¡Excelente! Hemos construido nuestra propia versión mini de una herramienta
clásica y hemos aprendido mucho sobre cómo estructurar aplicaciones. También
hemos aprendido un poco sobre entrada y salida de archivos, tiempos de vida,
pruebas y análisis de la línea de comandos.

Para completar este proyecto, mostraremos brevemente cómo trabajar con variables
de entorno y cómo imprimir en el error estándar, dos cosas que resultan útiles
cuando escribes programas de línea de comandos.

[validating-references-with-lifetimes]: ch10-03-lifetime-syntax.html#validating-references-with-lifetimes
[ch11-anatomy]: ch11-01-writing-tests.html#the-anatomy-of-a-test-function
[ch10-lifetimes]: ch10-03-lifetime-syntax.html
[ch3-iter]: ch03-05-control-flow.html#looping-through-a-collection-with-for
[ch13-iterators]: ch13-02-iterators.html
