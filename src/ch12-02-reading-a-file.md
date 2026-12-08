## Leer un archivo {#reading-a-file}

Ahora añadiremos la funcionalidad para leer el archivo especificado en el
argumento `file_path`. Primero necesitamos un archivo de ejemplo con el que
probarla: usaremos un archivo con una pequeña cantidad de texto repartido en
varias líneas y con algunas palabras repetidas. El listado 12-3 contiene un poema
de Emily Dickinson que funcionará bien. Crea un archivo llamado _poem.txt_ en la
raíz de tu proyecto e introduce el poema «I’m Nobody! Who are you?».

<Listing number="12-3" file-name="poem.txt" caption="Un poema de Emily Dickinson es un buen caso de prueba.">

```text
{{#include ../listings/ch12-an-io-project/listing-12-03/poem.txt}}
```

</Listing>

Con el texto en su lugar, edita _src/main.rs_ y añade el código para leer el
archivo, como se muestra en el listado 12-4.

<Listing number="12-4" file-name="src/main.rs" caption="Leer el contenido del archivo especificado por el segundo argumento">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-04/src/main.rs:here}}
```

</Listing>

Primero traemos una parte relevante de la biblioteca estándar con una sentencia
`use`: necesitamos `std::fs` para manejar archivos.

En `main`, la nueva sentencia `fs::read_to_string` recibe `file_path`, abre ese
archivo y devuelve un valor de tipo `std::io::Result<String>` que contiene el
contenido del archivo.

Después, volvemos a añadir una sentencia `println!` temporal que imprime el valor
de `contents` una vez leído el archivo, para comprobar que el programa funciona
hasta este punto.

Ejecutemos este código con cualquier cadena como primer argumento de línea de
comandos (porque todavía no hemos implementado la parte de búsqueda) y el archivo
_poem.txt_ como segundo argumento:

```console
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-04/output.txt}}
```

¡Genial! El código leyó y luego imprimió el contenido del archivo. Pero tiene
algunos defectos. En este momento, la función `main` tiene varias
responsabilidades: en general, las funciones son más claras y fáciles de mantener
si cada una se encarga de una sola idea. El otro problema es que no estamos
manejando los errores tan bien como podríamos. El programa aún es pequeño, así
que estos defectos no suponen un gran problema, pero a medida que crezca será más
difícil corregirlos de forma limpia. Es una buena práctica empezar a refactorizar
pronto al desarrollar un programa, porque es mucho más fácil refactorizar
cantidades pequeñas de código. Eso haremos a continuación.
