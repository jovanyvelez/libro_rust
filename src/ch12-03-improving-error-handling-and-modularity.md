## Refactorizar para mejorar la modularidad y el manejo de errores {#refactoring-to-improve-modularity-and-error-handling}

Para mejorar nuestro programa, vamos a corregir cuatro problemas relacionados
con la estructura del programa y con cómo está manejando los posibles errores.
Primero, nuestra función `main` ahora realiza dos tareas: analiza los argumentos
y lee archivos. A medida que el programa crezca, aumentará el número de tareas
distintas que maneja la función `main`. A medida que una función acumula
responsabilidades, resulta más difícil razonar sobre ella, más difícil de probar
y más difícil de modificar sin romper alguna de sus partes. Lo mejor es separar
la funcionalidad para que cada función sea responsable de una sola tarea.

Este problema también se relaciona con el segundo: aunque `query` y `file_path`
son variables de configuración de nuestro programa, variables como `contents` se
usan para ejecutar la lógica del programa. Cuanto más larga se vuelve `main`,
más variables tendremos que traer al ámbito; cuantas más variables tengamos en
el ámbito, más difícil será llevar la cuenta del propósito de cada una. Lo mejor
es agrupar las variables de configuración en una sola estructura para que su
propósito quede claro.

El tercer problema es que hemos usado `expect` para imprimir un mensaje de error
cuando falla la lectura del archivo, pero el mensaje de error solo imprime
`Should have been able to read the file`. La lectura de un archivo puede fallar
de varias formas: por ejemplo, puede que el archivo no exista o que no tengamos
permiso para abrirlo. En este momento, independientemente de la situación,
imprimiríamos el mismo mensaje de error para todo, ¡lo que no daría ninguna
información al usuario!

Cuarto, usamos `expect` para manejar un error y, si el usuario ejecuta nuestro
programa sin especificar suficientes argumentos, obtendrá un error `index out of
bounds` de Rust que no explica claramente el problema. Lo mejor sería que todo
el código de manejo de errores estuviera en un solo lugar, de modo que quienes
mantengan el código en el futuro solo tuvieran que consultarlo en un sitio si la
lógica de manejo de errores necesitara cambiar. Tener todo el código de manejo
de errores en un solo lugar también garantizará que imprimamos mensajes
significativos para nuestros usuarios finales.

Vamos a abordar estos cuatro problemas refactorizando nuestro proyecto.

<!-- Old headings. Do not remove or links may break. -->

<a id="separation-of-concerns-for-binary-projects"></a>

### Separación de responsabilidades en proyectos binarios {#separating-concerns-in-binary-projects}

El problema organizativo de asignar la responsabilidad de múltiples tareas a la
función `main` es común en muchos proyectos binarios. Por ello, a muchos
programadores de Rust les resulta útil separar las distintas responsabilidades
de un programa binario cuando la función `main` empieza a hacerse grande. Este
proceso consta de los siguientes pasos:

- Divide tu programa en un archivo _main.rs_ y un archivo _lib.rs_, y mueve la
  lógica del programa a _lib.rs_.
- Mientras la lógica de análisis de la línea de comandos sea pequeña, puede
  permanecer en la función `main`.
- Cuando la lógica de análisis de la línea de comandos empiece a complicarse,
  extráela de la función `main` y llévala a otras funciones o tipos.

Las responsabilidades que quedan en la función `main` después de este proceso
deberían limitarse a las siguientes:

- Llamar a la lógica de análisis de la línea de comandos con los valores de los
  argumentos.
- Configurar cualquier otra opción.
- Llamar a una función `run` en _lib.rs_.
- Manejar el error si `run` devuelve uno.

Este patrón consiste en separar responsabilidades: _main.rs_ se encarga de
ejecutar el programa y _lib.rs_ se encarga de toda la lógica de la tarea en
cuestión. Como no puedes probar la función `main` directamente, esta estructura
te permite probar toda la lógica del programa sacándola de `main`. El código que
queda en la función `main` será lo bastante pequeño como para verificar su
corrección leyéndolo. Vamos a reestructurar nuestro programa siguiendo este
proceso.

#### Extraer el analizador de argumentos {#extracting-the-argument-parser}

Vamos a extraer la funcionalidad de análisis de argumentos a una función que
`main` llamará. El listado 12-5 muestra el nuevo comienzo de la función `main`,
que llama a una nueva función `parse_config`, la cual definiremos en
_src/main.rs_.

<Listing number="12-5" file-name="src/main.rs" caption="Extraer una función `parse_config` de `main`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-05/src/main.rs:here}}
```

</Listing>

Todavía estamos recopilando los argumentos de la línea de comandos en un
vector, pero, en lugar de asignar el valor del argumento en el índice 1 a la
variable `query` y el valor del argumento en el índice 2 a la variable
`file_path` dentro de la función `main`, pasamos el vector completo a la función
`parse_config`. La función `parse_config` contiene entonces la lógica que
determina qué argumento va en qué variable y devuelve los valores a `main`.
Seguimos creando las variables `query` y `file_path` en `main`, pero `main` ya
no tiene la responsabilidad de determinar cómo se corresponden los argumentos de
la línea de comandos y las variables.

Puede que esta reestructuración parezca excesiva para un programa tan pequeño,
pero estamos refactorizando en pasos pequeños e incrementales. Después de hacer
este cambio, ejecuta el programa de nuevo para verificar que el análisis de
argumentos sigue funcionando. Es bueno comprobar tu progreso con frecuencia,
para ayudar a identificar la causa de los problemas cuando surjan.

#### Agrupar los valores de configuración {#grouping-configuration-values}

Podemos dar otro pequeño paso para mejorar aún más la función `parse_config`. En
este momento, devolvemos una tupla, pero luego la descomponemos inmediatamente
en partes individuales otra vez. Esto es una señal de que quizá todavía no
tenemos la abstracción adecuada.

Otro indicador de que hay margen de mejora es la parte `config` de
`parse_config`, que implica que los dos valores que devolvemos están
relacionados y forman parte de un mismo valor de configuración. Actualmente no
transmitimos este significado en la estructura de los datos salvo agrupando los
dos valores en una tupla; en su lugar, pondremos los dos valores en una sola
estructura y daremos a cada campo de la estructura un nombre significativo.
Hacerlo facilitará que quienes mantengan este código en el futuro entiendan cómo
se relacionan los distintos valores entre sí y cuál es su propósito.

El listado 12-6 muestra las mejoras en la función `parse_config`.

<Listing number="12-6" file-name="src/main.rs" caption="Refactorizar `parse_config` para que devuelva una instancia de la estructura `Config`">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-06/src/main.rs:here}}
```

</Listing>

Hemos añadido una estructura llamada `Config` definida con los campos `query` y
`file_path`. La firma de `parse_config` ahora indica que devuelve un valor
`Config`. En el cuerpo de `parse_config`, donde antes devolvíamos slices de
cadena que hacen referencia a valores `String` de `args`, ahora definimos
`Config` para que contenga valores `String` con propiedad. La variable `args` de
`main` es la propietaria de los valores de los argumentos y solo permite que la
función `parse_config` los tome prestados, lo que significa que infringiríamos
las reglas de préstamo de Rust si `Config` intentara tomar la propiedad de los
valores de `args`.

Hay varias formas de gestionar los datos `String`; la ruta más sencilla, aunque
algo ineficiente, es llamar al método `clone` sobre los valores. Esto hará una
copia completa de los datos para que la instancia de `Config` los posea, lo que
requiere más tiempo y memoria que almacenar una referencia a los datos de la
cadena. Sin embargo, clonar los datos también hace que nuestro código sea muy
directo, porque no tenemos que gestionar los tiempos de vida de las referencias;
en esta circunstancia, renunciar a un poco de rendimiento para ganar simplicidad
es un compromiso que vale la pena.

> ### Los compromisos de usar `clone` {#the-trade-offs-of-using-clone}
>
> Hay una tendencia entre muchos Rustaceans a evitar el uso de `clone` para
> resolver problemas de propiedad debido a su coste en tiempo de ejecución. En
> el [capítulo 13][ch13]<!-- ignore -->, aprenderás a usar métodos más
> eficientes en este tipo de situaciones. Pero por ahora, no pasa nada por
> copiar unas cuantas cadenas para seguir avanzando, porque solo harás estas
> copias una vez y la ruta de tu archivo y la cadena de búsqueda son muy
> pequeñas. Es mejor tener un programa que funcione y sea un poco ineficiente
> que intentar optimizar el código en exceso en la primera versión. A medida que
> adquieras experiencia con Rust, te resultará más fácil empezar con la solución
> más eficiente, pero por ahora es perfectamente aceptable llamar a `clone`.

Hemos actualizado `main` para que coloque la instancia de `Config` que devuelve
`parse_config` en una variable llamada `config`, y hemos actualizado el código
que antes usaba las variables separadas `query` y `file_path` para que ahora use
los campos de la estructura `Config`.

Ahora nuestro código transmite con más claridad que `query` y `file_path` están
relacionados y que su propósito es configurar cómo funcionará el programa.
Cualquier código que use estos valores sabe que debe encontrarlos en la instancia
`config`, en los campos nombrados según su propósito.

#### Crear un constructor para `Config` {#creating-a-constructor-for-config}

Hasta ahora, hemos extraído de `main` la lógica responsable de analizar los
argumentos de la línea de comandos y la hemos colocado en la función
`parse_config`. Hacerlo nos ayudó a ver que los valores `query` y `file_path`
estaban relacionados, y esa relación debía transmitirse en nuestro código.
Después añadimos una estructura `Config` para nombrar el propósito relacionado
de `query` y `file_path` y para poder devolver los nombres de los valores como
nombres de campos de la estructura desde la función `parse_config`.

Así que, ahora que el propósito de la función `parse_config` es crear una
instancia de `Config`, podemos cambiar `parse_config` de una función normal a
una función llamada `new` asociada a la estructura `Config`. Este cambio hará
que el código sea más idiomático. Podemos crear instancias de tipos de la
biblioteca estándar, como `String`, llamando a `String::new`. De forma similar,
al convertir `parse_config` en una función `new` asociada a `Config`, podremos
crear instancias de `Config` llamando a `Config::new`. El listado 12-7 muestra
los cambios que necesitamos hacer.

<Listing number="12-7" file-name="src/main.rs" caption="Convertir `parse_config` en `Config::new`">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-07/src/main.rs:here}}
```

</Listing>

Hemos actualizado `main` para que, donde llamábamos a `parse_config`, llame
ahora a `Config::new`. Hemos cambiado el nombre de `parse_config` por `new` y lo
hemos movido a un bloque `impl`, que asocia la función `new` con `Config`.
Intenta compilar este código de nuevo para asegurarte de que funciona.

### Corregir el manejo de errores {#fixing-the-error-handling}

Ahora vamos a trabajar en corregir el manejo de errores. Recuerda que intentar
acceder a los valores del vector `args` en el índice 1 o en el índice 2 hará que
el programa entre en panic si el vector contiene menos de tres elementos. Prueba
a ejecutar el programa sin ningún argumento; se verá así:

```console
{{#include ../listings/ch12-an-io-project/listing-12-07/output.txt}}
```

La línea `index out of bounds: the len is 1 but the index is 1` es un mensaje de
error destinado a quienes programan. No ayudará a nuestros usuarios finales a
entender qué deberían hacer en su lugar. Vamos a corregirlo ahora.

#### Mejorar el mensaje de error {#improving-the-error-message}

En el listado 12-8, añadimos una comprobación en la función `new` que verificará
que el slice tiene la longitud suficiente antes de acceder al índice 1 y al
índice 2. Si el slice no es lo bastante largo, el programa entra en panic y
muestra un mensaje de error mejor.

<Listing number="12-8" file-name="src/main.rs" caption="Añadir una comprobación del número de argumentos">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-08/src/main.rs:here}}
```

</Listing>

Este código es similar a [la función `Guess::new` que escribimos en el listado
9-13][ch9-custom-types]<!-- ignore -->, donde llamábamos a `panic!` cuando el
argumento `value` estaba fuera del rango de valores válidos. En lugar de
comprobar un rango de valores, aquí comprobamos que la longitud de `args` sea al
menos `3`, y el resto de la función puede operar bajo la suposición de que se
cumple esta condición. Si `args` tiene menos de tres elementos, esta condición
será `true` y llamamos a la macro `panic!` para terminar el programa de
inmediato.

Con estas pocas líneas de código adicionales en `new`, ejecutemos el programa
sin ningún argumento otra vez para ver cómo es el error ahora:

```console
{{#include ../listings/ch12-an-io-project/listing-12-08/output.txt}}
```

Esta salida es mejor: ahora tenemos un mensaje de error razonable. Sin embargo,
también tenemos información superflua que no queremos dar a nuestros usuarios.
Quizá la técnica que usamos en el listado 9-13 no sea la mejor aquí: una llamada
a `panic!` es más apropiada para un problema de programación que para un
problema de uso, [como se analizó en el capítulo
9][ch9-error-guidelines]<!-- ignore -->. En su lugar, usaremos la otra técnica
que aprendiste en el capítulo 9: [devolver un `Result`][ch9-result]<!-- ignore
--> que indique éxito o error.

<!-- Old headings. Do not remove or links may break. -->

<a id="returning-a-result-from-new-instead-of-calling-panic"></a>

#### Devolver un `Result` en lugar de llamar a `panic!` {#returning-a-result-instead-of-calling-panic}

En su lugar, podemos devolver un valor `Result` que contendrá una instancia de
`Config` en el caso de éxito y describirá el problema en el caso de error.
También vamos a cambiar el nombre de la función de `new` a `build`, porque
muchos programadores esperan que las funciones `new` nunca fallen. Cuando
`Config::build` se comunique con `main`, podemos usar el tipo `Result` para
indicar que hubo un problema. Después, podemos cambiar `main` para convertir una
variante `Err` en un error más práctico para nuestros usuarios, sin el texto que
rodea a `thread 'main'` y `RUST_BACKTRACE` que provoca una llamada a `panic!`.

El listado 12-9 muestra los cambios que debemos hacer en el valor de retorno de
la función que ahora llamamos `Config::build` y en el cuerpo de la función para
devolver un `Result`. Ten en cuenta que esto no compilará hasta que actualicemos
`main` también, lo cual haremos en el siguiente listado.

<Listing number="12-9" file-name="src/main.rs" caption="Devolver un `Result` desde `Config::build`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-09/src/main.rs:here}}
```

</Listing>

Nuestra función `build` devuelve un `Result` con una instancia de `Config` en el
caso de éxito y un literal de cadena en el caso de error. Nuestros valores de
error siempre serán literales de cadena que tienen el tiempo de vida `'static`.

Hemos hecho dos cambios en el cuerpo de la función: en lugar de llamar a
`panic!` cuando el usuario no pasa suficientes argumentos, ahora devolvemos un
valor `Err`, y hemos envuelto el valor de retorno `Config` en un `Ok`. Estos
cambios hacen que la función se ajuste a su nueva firma de tipo.

Devolver un valor `Err` desde `Config::build` permite que la función `main`
maneje el valor `Result` devuelto por la función `build` y salga del proceso de
forma más limpia en el caso de error.

<!-- Old headings. Do not remove or links may break. -->

<a id="calling-confignew-and-handling-errors"></a>

#### Llamar a `Config::build` y manejar los errores {#calling-configbuild-and-handling-errors}

Para manejar el caso de error e imprimir un mensaje fácil de entender para el
usuario, necesitamos actualizar `main` para que maneje el `Result` que devuelve
`Config::build`, como se muestra en el listado 12-10. También vamos a quitarle a
`panic!` la responsabilidad de salir de la herramienta de línea de comandos con
un código de error distinto de cero y, en su lugar, la implementaremos a mano.
Un estado de salida distinto de cero es una convención para indicar al proceso
que llamó a nuestro programa que este terminó con un estado de error.

<Listing number="12-10" file-name="src/main.rs" caption="Salir con un código de error si falla la construcción de un `Config`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-10/src/main.rs:here}}
```

</Listing>

En este listado, hemos usado un método que aún no hemos explicado en detalle:
`unwrap_or_else`, que la biblioteca estándar define sobre `Result<T, E>`. Usar
`unwrap_or_else` nos permite definir un manejo de errores personalizado que no
recurre a `panic!`. Si el `Result` es un valor `Ok`, el comportamiento de este
método es similar al de `unwrap`: devuelve el valor interno que `Ok` envuelve.
Sin embargo, si el valor es un `Err`, este método llama al código de la clausura,
que es una función anónima que definimos y pasamos como argumento a
`unwrap_or_else`. Veremos las clausuras con más detalle en el [capítulo
13][ch13]<!-- ignore -->. Por ahora, solo necesitas saber que `unwrap_or_else`
pasará el valor interno del `Err` —que en este caso es la cadena estática
`"not enough arguments"` que añadimos en el listado 12-9— a nuestra clausura, en
el argumento `err` que aparece entre las barras verticales. El código de la
clausura puede entonces usar el valor `err` cuando se ejecute.

Hemos añadido una nueva línea `use` para traer `process` de la biblioteca
estándar al ámbito. El código de la clausura que se ejecutará en el caso de
error tiene solo dos líneas: imprimimos el valor `err` y luego llamamos a
`process::exit`. La función `process::exit` detendrá el programa de inmediato y
devolverá el número que se pasó como código de estado de salida. Esto es similar
al manejo basado en `panic!` que usamos en el listado 12-8, pero ya no obtenemos
toda la salida adicional. Probémoslo:

```console
{{#include ../listings/ch12-an-io-project/listing-12-10/output.txt}}
```

¡Genial! Esta salida es mucho más amigable para nuestros usuarios.

<!-- Old headings. Do not remove or links may break. -->

<a id="extracting-logic-from-the-main-function"></a>

### Extraer la lógica de `main` {#extracting-logic-from-main}

Ahora que hemos terminado de refactorizar el análisis de la configuración,
pasemos a la lógica del programa. Como dijimos en [«Separación de
responsabilidades en proyectos
binarios»](#separation-of-concerns-for-binary-projects)<!-- ignore -->,
extraeremos una función llamada `run` que contendrá toda la lógica que ahora
está en la función `main` y que no tiene que ver con configurar el programa ni
con manejar errores. Cuando terminemos, la función `main` será concisa y fácil
de verificar a simple vista, y podremos escribir pruebas para toda la demás
lógica.

El listado 12-11 muestra la pequeña mejora incremental de extraer una función
`run`.

<Listing number="12-11" file-name="src/main.rs" caption="Extraer una función `run` que contiene el resto de la lógica del programa">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-11/src/main.rs:here}}
```

</Listing>

La función `run` ahora contiene toda la lógica restante de `main`, empezando por
la lectura del archivo. La función `run` recibe la instancia de `Config` como
argumento.

<!-- Old headings. Do not remove or links may break. -->

<a id="returning-errors-from-the-run-function"></a>

#### Devolver errores desde `run` {#returning-errors-from-run}

Con la lógica restante del programa separada en la función `run`, podemos
mejorar el manejo de errores, como hicimos con `Config::build` en el listado
12-9. En lugar de permitir que el programa entre en panic llamando a `expect`,
la función `run` devolverá un `Result<T, E>` cuando algo salga mal. Esto nos
permitirá consolidar aún más la lógica de manejo de errores en `main` de una
forma fácil de entender para el usuario. El listado 12-12 muestra los cambios
que debemos hacer en la firma y el cuerpo de `run`.

<Listing number="12-12" file-name="src/main.rs" caption="Cambiar la función `run` para que devuelva `Result`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-12/src/main.rs:here}}
```

</Listing>

Hemos hecho tres cambios importantes aquí. Primero, cambiamos el tipo de retorno
de la función `run` a `Result<(), Box<dyn Error>>`. Esta función antes devolvía
el tipo unitario, `()`, y lo mantenemos como el valor devuelto en el caso `Ok`.

Para el tipo de error, usamos el objeto trait `Box<dyn Error>` (y trajimos
`std::error::Error` al ámbito con una sentencia `use` al principio). Veremos los
objetos trait en el [capítulo 18][ch18]<!-- ignore -->. Por ahora, solo tienes
que saber que `Box<dyn Error>` significa que la función devolverá un tipo que
implementa el trait `Error`, pero no tenemos que especificar qué tipo concreto
será el valor de retorno. Esto nos da flexibilidad para devolver valores de
error que pueden ser de tipos distintos en diferentes casos de error. La palabra
clave `dyn` es la abreviatura de _dynamic_.

Segundo, hemos eliminado la llamada a `expect` en favor del operador `?`, como
comentamos en el [capítulo 9][ch9-question-mark]<!-- ignore -->. En lugar de
`panic!` ante un error, `?` devolverá el valor de error desde la función actual
para que quien la llamó lo maneje.

Tercero, la función `run` ahora devuelve un valor `Ok` en el caso de éxito.
Hemos declarado el tipo de éxito de la función `run` como `()` en la firma, lo
que significa que debemos envolver el valor del tipo unitario en el valor `Ok`.
La sintaxis `Ok(())` puede parecer un poco extraña al principio. Pero usar `()`
de esta forma es la manera idiomática de indicar que llamamos a `run` solo por
sus efectos secundarios; no devuelve un valor que necesitemos.

Cuando ejecutes este código, compilará, pero mostrará una advertencia:

```console
{{#include ../listings/ch12-an-io-project/listing-12-12/output.txt}}
```

Rust nos dice que nuestro código ignoró el valor `Result` y que el valor
`Result` podría indicar que se produjo un error. Pero no estamos comprobando si
hubo un error o no, ¡y el compilador nos recuerda que probablemente queríamos
tener aquí algo de código de manejo de errores! Vamos a corregir ese problema
ahora.

#### Manejar en `main` los errores devueltos por `run` {#handling-errors-returned-from-run-in-main}

Comprobaremos si hay errores y los manejaremos con una técnica similar a la que
usamos con `Config::build` en el listado 12-10, pero con una ligera diferencia:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/no-listing-01-handling-errors-in-main/src/main.rs:here}}
```

Usamos `if let` en lugar de `unwrap_or_else` para comprobar si `run` devuelve un
valor `Err` y para llamar a `process::exit(1)` si es así. La función `run` no
devuelve un valor que queramos `unwrap`, a diferencia de `Config::build`, que
devuelve la instancia de `Config`. Como `run` devuelve `()` en el caso de éxito,
solo nos interesa detectar un error, así que no necesitamos que `unwrap_or_else`
devuelva el valor desenvuelto, que solo sería `()`.

Los cuerpos del `if let` y de la función `unwrap_or_else` son iguales en ambos
casos: imprimimos el error y salimos.

### Dividir el código en un crate de biblioteca {#splitting-code-into-a-library-crate}

¡Nuestro proyecto `minigrep` va muy bien hasta ahora! Ahora vamos a dividir el
archivo _src/main.rs_ y poner parte del código en el archivo _src/lib.rs_. De
esa forma, podemos probar el código y tener un archivo _src/main.rs_ con menos
responsabilidades.

Vamos a definir en _src/lib.rs_, en lugar de en _src/main.rs_, el código
responsable de buscar texto, lo que nos permitirá a nosotros (o a cualquier otra
persona que use nuestra biblioteca `minigrep`) llamar a la función de búsqueda
desde más contextos que nuestro binario `minigrep`.

Primero, definamos la firma de la función `search` en _src/lib.rs_ como se
muestra en el listado 12-13, con un cuerpo que llama a la macro `unimplemented!`.
Explicaremos la firma con más detalle cuando completemos la implementación.

<Listing number="12-13" file-name="src/lib.rs" caption="Definir la función `search` en *src/lib.rs*">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-13/src/lib.rs}}
```

</Listing>

Hemos usado la palabra clave `pub` en la definición de la función para designar
`search` como parte de la API pública de nuestro crate de biblioteca. ¡Ahora
tenemos un crate de biblioteca que podemos usar desde nuestro crate binario y
que podemos probar!

Ahora debemos traer el código definido en _src/lib.rs_ al ámbito del crate
binario en _src/main.rs_ y llamarlo, como se muestra en el listado 12-14.

<Listing number="12-14" file-name="src/main.rs" caption="Usar la función `search` del crate de biblioteca `minigrep` en *src/main.rs*">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-14/src/main.rs:here}}
```

</Listing>

Añadimos una línea `use minigrep::search` para traer la función `search` del
crate de biblioteca al ámbito del crate binario. Después, en la función `run`,
en lugar de imprimir el contenido del archivo, llamamos a la función `search` y
pasamos el valor `config.query` y `contents` como argumentos. Luego, `run` usará
un bucle `for` para imprimir cada línea devuelta por `search` que coincida con
la consulta. Este también es un buen momento para eliminar las llamadas a
`println!` de la función `main` que mostraban la consulta y la ruta del archivo,
de modo que nuestro programa solo imprima los resultados de la búsqueda (si no
ocurre ningún error).

Ten en cuenta que la función de búsqueda recopilará todos los resultados en un
vector que devuelve antes de que se imprima nada. Esta implementación podría ser
lenta para mostrar resultados al buscar en archivos grandes, porque los
resultados no se imprimen a medida que se encuentran; en el capítulo 13
analizaremos una posible forma de solucionarlo usando iteradores.

¡Uf! Ha sido mucho trabajo, pero nos hemos preparado para tener éxito en el
futuro. Ahora es mucho más fácil manejar los errores y hemos hecho que el código
sea más modular. De aquí en adelante, casi todo nuestro trabajo se hará en
_src/lib.rs_.

Aprovechemos esta nueva modularidad para hacer algo que habría sido difícil con
el código anterior pero que es fácil con el nuevo: ¡vamos a escribir algunas
pruebas!

[ch13]: ch13-00-functional-features.html
[ch9-custom-types]: ch09-03-to-panic-or-not-to-panic.html#creating-custom-types-for-validation
[ch9-error-guidelines]: ch09-03-to-panic-or-not-to-panic.html#guidelines-for-error-handling
[ch9-result]: ch09-02-recoverable-errors-with-result.html
[ch18]: ch18-00-oop.html
[ch9-question-mark]: ch09-02-recoverable-errors-with-result.html#a-shortcut-for-propagating-errors-the--operator
