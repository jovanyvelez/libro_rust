## Funciones {#functions}

Las funciones son muy comunes en el código Rust. Ya has visto una de las
funciones más importantes del lenguaje: la función `main`, que es el punto de
entrada de muchos programas. También has visto la palabra clave `fn`, que te
permite declarar funciones nuevas.

El código Rust usa _snake case_ como estilo convencional para los nombres de
funciones y variables, en el que todas las letras van en minúscula y los guiones
bajos separan las palabras. Aquí tienes un programa con un ejemplo de definición
de función:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-16-functions/src/main.rs}}
```

En Rust definimos una función escribiendo `fn` seguido del nombre de la función
y un par de paréntesis. Las llaves indican al compilador dónde empieza y dónde
termina el cuerpo de la función.

Podemos llamar a cualquier función que hayamos definido escribiendo su nombre
seguido de un par de paréntesis. Como `another_function` está definida en el
programa, puede llamarse desde dentro de la función `main`. Ten en cuenta que
definimos `another_function` _después_ de la función `main` en el código fuente;
también podríamos haberla definido antes. A Rust no le importa dónde definas tus
funciones, solo que estén definidas en algún ámbito que el llamador pueda ver.

Vamos a crear un proyecto binario nuevo llamado _functions_ para explorar las
funciones con más detalle. Coloca el ejemplo de `another_function` en
_src/main.rs_ y ejecútalo. Deberías ver la siguiente salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-16-functions/output.txt}}
```

Las líneas se ejecutan en el orden en que aparecen en la función `main`. Primero
se imprime el mensaje «Hello, world!» y después se llama a `another_function` y
se imprime su mensaje.

### Parámetros {#parameters}

Podemos definir funciones con _parámetros_, que son variables especiales que
forman parte de la firma de una función. Cuando una función tiene parámetros,
puedes proporcionarle valores concretos para esos parámetros. Técnicamente, los
valores concretos se llaman _argumentos_, pero en el habla informal se tiende a
usar las palabras _parámetro_ y _argumento_ de forma intercambiable, tanto para
las variables de la definición de una función como para los valores concretos
que se pasan al llamarla.

En esta versión de `another_function` añadimos un parámetro:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-17-functions-with-parameters/src/main.rs}}
```

Prueba a ejecutar este programa; deberías obtener la siguiente salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-17-functions-with-parameters/output.txt}}
```

La declaración de `another_function` tiene un parámetro llamado `x`. El tipo de
`x` se especifica como `i32`. Cuando pasamos `5` a `another_function`, la macro
`println!` coloca `5` donde estaba el par de llaves que contiene `x` en la
cadena de formato.

En las firmas de funciones, _debes_ declarar el tipo de cada parámetro. Esta es
una decisión deliberada en el diseño de Rust: exigir anotaciones de tipo en las
definiciones de funciones significa que el compilador casi nunca necesita que
las uses en otras partes del código para deducir qué tipo quieres decir. El
compilador también puede dar mensajes de error más útiles si sabe qué tipos
espera la función.

Al definir varios parámetros, separa las declaraciones de parámetros con comas,
así:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-18-functions-with-multiple-parameters/src/main.rs}}
```

Este ejemplo crea una función llamada `print_labeled_measurement` con dos
parámetros. El primero se llama `value` y es un `i32`. El segundo se llama
`unit_label` y es de tipo `char`. Después, la función imprime texto que contiene
tanto `value` como `unit_label`.

Probemos a ejecutar este código. Reemplaza el programa que hay actualmente en el
archivo _src/main.rs_ de tu proyecto _functions_ por el ejemplo anterior y
ejecútalo con `cargo run`:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-18-functions-with-multiple-parameters/output.txt}}
```

Como llamamos a la función con `5` como valor de `value` y `'h'` como valor de
`unit_label`, la salida del programa contiene esos valores.

### Sentencias y expresiones {#statements-and-expressions}

Los cuerpos de las funciones están formados por una serie de sentencias que,
opcionalmente, terminan en una expresión. Hasta ahora, las funciones que hemos
visto no incluían una expresión final, pero ya has visto una expresión como
parte de una sentencia. Como Rust es un lenguaje basado en expresiones, es
importante entender esta distinción. Otros lenguajes no tienen las mismas
distinciones, así que veamos qué son las sentencias y las expresiones y cómo sus
diferencias afectan a los cuerpos de las funciones.

- Las _sentencias_ son instrucciones que realizan alguna acción y no devuelven
  un valor.
- Las _expresiones_ se evalúan y producen un valor.

Veamos algunos ejemplos.

En realidad, ya hemos usado sentencias y expresiones. Crear una variable y
asignarle un valor con la palabra clave `let` es una sentencia. En el listado
3-1, `let y = 6;` es una sentencia.

<Listing number="3-1" file-name="src/main.rs" caption="Una declaración de la función `main` que contiene una sentencia">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-01/src/main.rs}}
```

</Listing>

Las definiciones de funciones también son sentencias; todo el ejemplo anterior
es una sentencia en sí mismo. (Sin embargo, como veremos en breve, llamar a una
función no es una sentencia).

Las sentencias no devuelven valores. Por lo tanto, no puedes asignar una
sentencia `let` a otra variable, como intenta hacer el siguiente código;
obtendrás un error:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-19-statements-vs-expressions/src/main.rs}}
```

Cuando ejecutes este programa, el error que obtendrás se parecerá a esto:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-19-statements-vs-expressions/output.txt}}
```

La sentencia `let y = 6` no devuelve un valor, así que no hay nada a lo que `x`
pueda vincularse. Esto es distinto de lo que ocurre en otros lenguajes, como C y
Ruby, donde la asignación devuelve el valor asignado. En esos lenguajes, puedes
escribir `x = y = 6` y hacer que tanto `x` como `y` tengan el valor `6`; en Rust
no es así.

Las expresiones producen un valor y constituyen la mayor parte del resto del
código que escribirás en Rust. Considera una operación matemática como `5 + 6`,
que es una expresión que produce el valor `11`. Las expresiones pueden formar
parte de sentencias: en el listado 3-1, el `6` de la sentencia `let y = 6;` es
una expresión que produce el valor `6`. Llamar a una función es una expresión.
Llamar a una macro es una expresión. Un bloque de ámbito nuevo creado con llaves
es una expresión, por ejemplo:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-20-blocks-are-expressions/src/main.rs}}
```

Esta expresión:

```rust,ignore
{
    let x = 3;
    x + 1
}
```

es un bloque que, en este caso, produce `4`. Ese valor se vincula a `y` como
parte de la sentencia `let`. Fíjate en la línea `x + 1` sin punto y coma al
final, lo que no ocurre en la mayoría de las líneas que has visto hasta ahora.
Las expresiones no incluyen punto y coma final. Si añades un punto y coma al
final de una expresión, la conviertes en una sentencia y entonces no devolverá
un valor. Ten esto en cuenta cuando exploremos a continuación los valores de
retorno y las expresiones de las funciones.

### Funciones con valores de retorno {#functions-with-return-values}

Las funciones pueden devolver valores al código que las llama. No damos nombre a
los valores de retorno, pero debemos declarar su tipo después de una flecha
(`->`). En Rust, el valor de retorno de la función es sinónimo del valor de la
última expresión del bloque que forma el cuerpo de la función. Puedes salir de
una función antes de tiempo usando la palabra clave `return` y especificando un
valor, pero la mayoría de las funciones devuelven la última expresión de forma
implícita. Aquí tienes un ejemplo de una función que devuelve un valor:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-21-function-return-values/src/main.rs}}
```

En la función `five` no hay llamadas a funciones, macros ni siquiera sentencias
`let`: solo el número `5`, sin nada más. Esa es una función perfectamente válida
en Rust. Ten en cuenta que también se especifica el tipo de retorno de la
función, como `-> i32`. Prueba a ejecutar este código; la salida debería
parecerse a esta:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-21-function-return-values/output.txt}}
```

El `5` de `five` es el valor de retorno de la función, y por eso el tipo de
retorno es `i32`. Examinemos esto con más detalle. Hay dos detalles importantes:
primero, la línea `let x = five();` muestra que estamos usando el valor de
retorno de una función para inicializar una variable. Como la función `five`
devuelve un `5`, esa línea es equivalente a la siguiente:

```rust
let x = 5;
```

Segundo, la función `five` no tiene parámetros y define el tipo del valor de
retorno, pero el cuerpo de la función es un `5` solitario sin punto y coma,
porque es una expresión cuyo valor queremos devolver.

Veamos otro ejemplo:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-22-function-parameter-and-return/src/main.rs}}
```

Ejecutar este código imprimirá `The value of x is: 6`. Pero, ¿qué ocurre si
colocamos un punto y coma al final de la línea que contiene `x + 1`,
convirtiéndola de expresión en sentencia?

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-23-statements-dont-return-values/src/main.rs}}
```

Compilar este código producirá un error, como sigue:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-23-statements-dont-return-values/output.txt}}
```

El mensaje de error principal, `mismatched types`, revela el problema central de
este código. La definición de la función `plus_one` dice que devolverá un `i32`,
pero las sentencias no producen un valor, lo que se expresa con `()`, el tipo
unitario. Por lo tanto, no se devuelve nada, lo que contradice la definición de
la función y da lugar a un error. En esta salida, Rust proporciona un mensaje
que puede ayudar a corregir el problema: sugiere eliminar el punto y coma, lo
que resolvería el error.
