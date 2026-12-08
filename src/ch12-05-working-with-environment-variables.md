## Trabajar con variables de entorno {#working-with-environment-variables}

Mejoraremos el binario `minigrep` añadiendo una característica extra: una opción
de búsqueda insensible a mayúsculas que el usuario pueda activar mediante una
variable de entorno. Podríamos convertir esta característica en una opción de
línea de comandos y exigir que los usuarios la introduzcan cada vez que quieran
aplicarla, pero, si la convertimos en una variable de entorno, permitimos que
nuestros usuarios la establezcan una vez y que todas sus búsquedas sean
insensibles a mayúsculas en esa sesión de terminal.

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-a-failing-test-for-the-case-insensitive-search-function"></a>

### Escribir una prueba que falla para la búsqueda insensible a mayúsculas {#writing-a-failing-test-for-case-insensitive-search}

Primero añadimos una nueva función `search_case_insensitive` a la biblioteca
`minigrep` que se llamará cuando la variable de entorno tenga un valor.
Seguiremos el proceso TDD, así que el primer paso es de nuevo escribir una
prueba que falla. Añadiremos una nueva prueba para la nueva función
`search_case_insensitive` y cambiaremos el nombre de nuestra antigua prueba de
`one_result` a `case_sensitive` para aclarar las diferencias entre ambas
pruebas, como se muestra en el listado 12-20.

<Listing number="12-20" file-name="src/lib.rs" caption="Añadir una nueva prueba que falla para la función insensible a mayúsculas que estamos a punto de añadir">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-20/src/lib.rs:here}}
```

</Listing>

Ten en cuenta que también hemos editado el `contents` de la prueba antigua.
Hemos añadido una nueva línea con el texto `"Duct tape."`, con una _D_ mayúscula
que no debería coincidir con la consulta `"duct"` cuando buscamos de forma
sensible a mayúsculas. Cambiar la prueba antigua de esta manera ayuda a asegurar
que no rompamos accidentalmente la funcionalidad de búsqueda sensible a
mayúsculas que ya hemos implementado. Esta prueba debería pasar ahora y debería
seguir pasando mientras trabajamos en la búsqueda insensible a mayúsculas.

La nueva prueba para la búsqueda _insensible_ a mayúsculas usa `"rUsT"` como
consulta. En la función `search_case_insensitive` que estamos a punto de añadir,
la consulta `"rUsT"` debería coincidir con la línea que contiene `"Rust:"`, con
una _R_ mayúscula, y con la línea `"Trust me."`, aunque ambas usan mayúsculas y
minúsculas distintas de las de la consulta. Esta es la prueba que falla, y
fallará al compilar porque todavía no hemos definido la función
`search_case_insensitive`. Si quieres, añade una implementación esqueleto que
siempre devuelva un vector vacío, similar a lo que hicimos con la función
`search` en el listado 12-16, para ver cómo compila y falla la prueba.

### Implementar la función `search_case_insensitive` {#implementing-the-search_case_insensitive-function}

La función `search_case_insensitive`, que se muestra en el listado 12-21, será
casi la misma que la función `search`. La única diferencia es que convertiremos
a minúsculas `query` y cada `line`, de modo que, sea cual sea el uso de
mayúsculas y minúsculas de los argumentos de entrada, ambos coincidan cuando
comprobemos si la línea contiene la consulta.

<Listing number="12-21" file-name="src/lib.rs" caption="Definir la función `search_case_insensitive` para convertir a minúsculas la consulta y la línea antes de compararlas">

```rust,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-21/src/lib.rs:here}}
```

</Listing>

Primero, convertimos a minúsculas la cadena `query` y la almacenamos en una
nueva variable con el mismo nombre, sombreando la `query` original. Llamar a
`to_lowercase` sobre la consulta es necesario para que, independientemente de si
la consulta del usuario es `"rust"`, `"RUST"`, `"Rust"` o `"rUsT"`, tratemos la
consulta como si fuera `"rust"` y seamos insensibles a las mayúsculas y
minúsculas. Aunque `to_lowercase` maneja Unicode básico, no será 100 % exacto.
Si estuviéramos escribiendo una aplicación real, querríamos hacer un poco más de
trabajo aquí, pero esta sección trata sobre variables de entorno, no sobre
Unicode, así que lo dejaremos así.

Ten en cuenta que `query` ahora es un `String` en lugar de un slice de cadena,
porque llamar a `to_lowercase` crea datos nuevos en lugar de referenciar datos
existentes. Supongamos que la consulta es `"rUsT"`, por ejemplo: ese slice de
cadena no contiene una `u` ni una `t` minúsculas que podamos usar, así que
tenemos que asignar un nuevo `String` que contenga `"rust"`. Cuando pasamos
`query` como argumento al método `contains` ahora, debemos añadir el operador
`&` porque la firma de `contains` está definida para recibir un slice de cadena.

A continuación, añadimos una llamada a `to_lowercase` en cada `line` para
convertir a minúsculas todos los caracteres. Ahora que hemos convertido `line` y
`query` a minúsculas, encontraremos coincidencias independientemente de las
mayúsculas y minúsculas de la consulta.

Veamos si esta implementación pasa las pruebas:

```console
{{#include ../listings/ch12-an-io-project/listing-12-21/output.txt}}
```

¡Genial! Pasaron. Ahora llamemos a la nueva función `search_case_insensitive`
desde la función `run`. Primero, añadiremos una opción de configuración a la
estructura `Config` para alternar entre búsqueda sensible e insensible a
mayúsculas. Añadir este campo provocará errores del compilador porque todavía no
inicializamos este campo en ningún sitio:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-22/src/main.rs:here}}
```

Añadimos el campo `ignore_case`, que contiene un booleano. A continuación,
necesitamos que la función `run` compruebe el valor del campo `ignore_case` y lo
use para decidir si llamar a la función `search` o a la función
`search_case_insensitive`, como se muestra en el listado 12-22. Esto todavía no
compilará.

<Listing number="12-22" file-name="src/main.rs" caption="Llamar a `search` o a `search_case_insensitive` según el valor de `config.ignore_case`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-22/src/main.rs:there}}
```

</Listing>

Por último, necesitamos comprobar la variable de entorno. Las funciones para
trabajar con variables de entorno están en el módulo `env` de la biblioteca
estándar, que ya está en el ámbito al principio de _src/main.rs_. Usaremos la
función `var` del módulo `env` para comprobar si se ha establecido algún valor
para una variable de entorno llamada `IGNORE_CASE`, como se muestra en el
listado 12-23.

<Listing number="12-23" file-name="src/main.rs" caption="Comprobar si hay algún valor en una variable de entorno llamada `IGNORE_CASE`">

```rust,ignore,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-23/src/main.rs:here}}
```

</Listing>

Aquí creamos una nueva variable, `ignore_case`. Para establecer su valor,
llamamos a la función `env::var` y le pasamos el nombre de la variable de entorno
`IGNORE_CASE`. La función `env::var` devuelve un `Result` que será la variante
`Ok` correcta, la cual contiene el valor de la variable de entorno, si esta está
establecida con cualquier valor. Devolverá la variante `Err` si la variable de
entorno no está establecida.

Estamos usando el método `is_ok` sobre el `Result` para comprobar si la variable
de entorno está establecida, lo que significa que el programa debería hacer una
búsqueda insensible a mayúsculas. Si la variable de entorno `IGNORE_CASE` no está
establecida con ningún valor, `is_ok` devolverá `false` y el programa realizará
una búsqueda sensible a mayúsculas. No nos importa el _valor_ de la variable de
entorno, solo si está establecida o no, así que comprobamos `is_ok` en lugar de
usar `unwrap`, `expect` o cualquiera de los otros métodos que hemos visto en
`Result`.

Pasamos el valor de la variable `ignore_case` a la instancia de `Config` para
que la función `run` pueda leerlo y decidir si llamar a
`search_case_insensitive` o a `search`, como implementamos en el listado 12-22.

¡Probémoslo! Primero, ejecutaremos nuestro programa sin la variable de entorno
establecida y con la consulta `to`, que debería coincidir con cualquier línea
que contenga la palabra _to_ en minúsculas:

```console
{{#include ../listings/ch12-an-io-project/listing-12-23/output.txt}}
```

¡Parece que sigue funcionando! Ahora ejecutemos el programa con `IGNORE_CASE`
establecida a `1`, pero con la misma consulta `to`:

```console
$ IGNORE_CASE=1 cargo run -- to poem.txt
```

Si usas PowerShell, tendrás que establecer la variable de entorno y ejecutar el
programa como comandos separados:

```console
PS> $Env:IGNORE_CASE=1; cargo run -- to poem.txt
```

Esto hará que `IGNORE_CASE` persista durante el resto de la sesión de tu shell.
Se puede quitar con el cmdlet `Remove-Item`:

```console
PS> Remove-Item Env:IGNORE_CASE
```

Deberíamos obtener líneas que contengan _to_ y que pueden tener letras
mayúsculas:

<!-- manual-regeneration
cd listings/ch12-an-io-project/listing-12-23
IGNORE_CASE=1 cargo run -- to poem.txt
can't extract because of the environment variable
-->

```console
Are you nobody, too?
How dreary to be somebody!
To tell your name the livelong day
To an admiring bog!
```

¡Excelente! También obtuvimos líneas que contienen _To_. Nuestro programa
`minigrep` ahora puede hacer búsquedas insensibles a mayúsculas controladas por
una variable de entorno. Ahora ya sabes cómo gestionar opciones establecidas
mediante argumentos de línea de comandos o variables de entorno.

Algunos programas permiten argumentos _y_ variables de entorno para la misma
configuración. En esos casos, los programas deciden que uno u otro tiene
prioridad. Como otro ejercicio por tu cuenta, intenta controlar la sensibilidad
a mayúsculas mediante un argumento de línea de comandos o una variable de
entorno. Decide si el argumento de línea de comandos o la variable de entorno
debe tener prioridad si el programa se ejecuta con uno configurado para
distinguir entre mayúsculas y minúsculas y otro configurado para ignorarlas.

El módulo `std::env` contiene muchas más características útiles para tratar con
variables de entorno: consulta su documentación para ver qué hay disponible.
