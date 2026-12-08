## Aceptar argumentos de la línea de comandos {#accepting-command-line-arguments}

Como siempre, vamos a crear un proyecto nuevo con `cargo new`. Llamaremos a
nuestro proyecto `minigrep` para distinguirlo de la herramienta `grep` que quizá
ya tengas en tu sistema:

```console
$ cargo new minigrep
     Created binary (application) `minigrep` project
$ cd minigrep
```

La primera tarea consiste en hacer que `minigrep` acepte sus dos argumentos de
línea de comandos: la ruta del archivo y una cadena de texto que buscar. Es
decir, queremos poder ejecutar nuestro programa con `cargo run`, dos guiones para
indicar que los siguientes argumentos son para nuestro programa y no para
`cargo`, una cadena de texto que buscar y una ruta al archivo en el que buscar,
así:

```console
$ cargo run -- searchstring example-filename.txt
```

Ahora mismo, el programa generado por `cargo new` no puede procesar los
argumentos que le pasamos. Algunas bibliotecas existentes en
[crates.io](https://crates.io/) pueden ayudarte a escribir un programa que acepte
argumentos de línea de comandos, pero como acabas de aprender este concepto,
vamos a implementar esta capacidad nosotros mismos.

### Leer los valores de los argumentos {#reading-the-argument-values}

Para que `minigrep` pueda leer los valores de los argumentos de línea de comandos
que le pasamos, necesitaremos la función `std::env::args` de la biblioteca
estándar de Rust. Esta función devuelve un iterador de los argumentos de línea de
comandos pasados a `minigrep`. Veremos los iteradores en detalle en el [capítulo
13][ch13]<!-- ignore -->. Por ahora, solo necesitas saber dos cosas sobre ellos:
los iteradores producen una serie de valores y podemos llamar al método `collect`
sobre un iterador para convertirlo en una colección, como un vector, que contiene
todos los elementos que produce el iterador.

El código del listado 12-1 permite que tu programa `minigrep` lea cualquier
argumento de línea de comandos que reciba y después recopile los valores en un
vector.

<Listing number="12-1" file-name="src/main.rs" caption="Recopilar los argumentos de línea de comandos en un vector e imprimirlos">

```rust
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-01/src/main.rs}}
```

</Listing>

Primero, traemos el módulo `std::env` al ámbito con una sentencia `use` para
poder usar su función `args`. Observa que la función `std::env::args` está
anidada en dos niveles de módulos. Como comentamos en el [capítulo
7][ch7-idiomatic-use]<!-- ignore -->, cuando la función deseada está anidada en
más de un módulo, hemos optado por traer el módulo padre al ámbito en lugar de la
función. Así podemos usar fácilmente otras funciones de `std::env`. También es
menos ambiguo que añadir `use std::env::args` y luego llamar a la función solo
con `args`, porque `args` podría confundirse fácilmente con una función definida
en el módulo actual.

> ### La función `args` y el Unicode no válido {#the-args-function-and-invalid-unicode}
>
> Ten en cuenta que `std::env::args` provocará un panic si algún argumento
> contiene Unicode no válido. Si tu programa necesita aceptar argumentos con
> Unicode no válido, usa `std::env::args_os` en su lugar. Esa función devuelve un
> iterador que produce valores `OsString` en lugar de valores `String`. Aquí
> hemos elegido `std::env::args` por simplicidad, porque los valores `OsString`
> varían según la plataforma y son más complejos de usar que los valores
> `String`.

En la primera línea de `main`, llamamos a `env::args` y usamos `collect`
inmediatamente para convertir el iterador en un vector que contiene todos los
valores que produce. Podemos usar la función `collect` para crear muchos tipos de
colecciones, así que anotamos explícitamente el tipo de `args` para especificar
que queremos un vector de cadenas de texto. Aunque rara vez necesitas anotar
tipos en Rust, `collect` es una función en la que a menudo sí debes hacerlo,
porque Rust no puede inferir el tipo de colección que quieres.

Por último, imprimimos el vector con la macro de depuración. Probemos a ejecutar
el código primero sin argumentos y después con dos argumentos:

```console
{{#include ../listings/ch12-an-io-project/listing-12-01/output.txt}}
```

```console
{{#include ../listings/ch12-an-io-project/output-only-01-with-args/output.txt}}
```

Observa que el primer valor del vector es `"target/debug/minigrep"`, el nombre de
nuestro binario. Esto coincide con el comportamiento de la lista de argumentos en
C, que permite a los programas usar el nombre con el que se invocaron. A menudo
resulta útil tener acceso al nombre del programa por si quieres imprimirlo en
mensajes o cambiar su comportamiento según el alias de línea de comandos con el
que se invocó. Pero para los fines de este capítulo, lo ignoraremos y guardaremos
solo los dos argumentos que necesitamos.

### Guardar los valores de los argumentos en variables {#saving-the-argument-values-in-variables}

El programa ya puede acceder a los valores especificados como argumentos de línea
de comandos. Ahora necesitamos guardar los valores de los dos argumentos en
variables para poder usarlos durante el resto del programa. Lo hacemos en el
listado 12-2.

<Listing number="12-2" file-name="src/main.rs" caption="Crear variables para contener el argumento de búsqueda y el argumento de la ruta del archivo">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-02/src/main.rs}}
```

</Listing>

Como vimos al imprimir el vector, el nombre del programa ocupa el primer valor
del vector, en `args[0]`, así que empezamos los argumentos en el índice 1. El
primer argumento que recibe `minigrep` es la cadena que estamos buscando, así que
ponemos una referencia al primer argumento en la variable `query`. El segundo
argumento será la ruta del archivo, así que ponemos una referencia al segundo
argumento en la variable `file_path`.

Imprimimos temporalmente los valores de estas variables para comprobar que el
código funciona como pretendemos. Ejecutemos de nuevo el programa con los
argumentos `test` y `sample.txt`:

```console
{{#include ../listings/ch12-an-io-project/listing-12-02/output.txt}}
```

¡Genial, el programa funciona! Los valores de los argumentos que necesitamos se
guardan en las variables correctas. Más adelante añadiremos manejo de errores
para afrontar ciertas situaciones erróneas potenciales, como cuando el usuario no
proporciona ningún argumento; por ahora, ignoraremos esa situación y nos
centraremos en añadir la capacidad de leer archivos.

[ch13]: ch13-00-functional-features.html
[ch7-idiomatic-use]: ch07-04-bringing-paths-into-scope-with-the-use-keyword.html#creating-idiomatic-use-paths
