## Errores recuperables con `Result` {#recoverable-errors-with-result}

La mayoría de los errores no son lo bastante graves como para exigir que el
programa se detenga por completo. A veces, cuando una función falla, es por un
motivo que puedes interpretar y al que puedes responder con facilidad. Por
ejemplo, si intentas abrir un archivo y esa operación falla porque el archivo no
existe, quizá quieras crear el archivo en lugar de terminar el proceso.

Recuerda lo que vimos en [«Manejar posibles fallos con `Result`»][handle_failure]<!--
ignore --> en el capítulo 2: la enumeración `Result` se define con dos variantes,
`Ok` y `Err`, de la siguiente manera:

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

`T` y `E` son parámetros de tipo genéricos: hablaremos de los genéricos con más
detalle en el capítulo 10. Lo que necesitas saber ahora es que `T` representa el
tipo del valor que se devolverá en un caso de éxito dentro de la variante `Ok`,
y `E` representa el tipo del error que se devolverá en un caso de fallo dentro
de la variante `Err`. Como `Result` tiene estos parámetros de tipo genéricos,
podemos usar el tipo `Result` y las funciones definidas sobre él en muchas
situaciones distintas en las que el valor de éxito y el valor de error que
queremos devolver pueden diferir.

Llamemos a una función que devuelve un valor `Result` porque la función podría
fallar. En el listado 9-3, intentamos abrir un archivo.

<Listing number="9-3" file-name="src/main.rs" caption="Abrir un archivo">

```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-03/src/main.rs}}
```

</Listing>

El tipo de retorno de `File::open` es un `Result<T, E>`. La implementación de
`File::open` ha rellenado el parámetro genérico `T` con el tipo del valor de
éxito, `std::fs::File`, que es un manejador de archivo. El tipo de `E` usado en
el valor de error es `std::io::Error`. Este tipo de retorno significa que la
llamada a `File::open` puede tener éxito y devolver un manejador de archivo desde
el que podemos leer o en el que podemos escribir. La llamada a la función
también puede fallar: por ejemplo, puede que el archivo no exista o que no
tengamos permiso para acceder a él. La función `File::open` necesita una forma de
indicarnos si tuvo éxito o falló y, al mismo tiempo, darnos el manejador de
archivo o la información del error. Esta información es exactamente lo que
comunica la enumeración `Result`.

En el caso de que `File::open` tenga éxito, el valor de la variable
`greeting_file_result` será una instancia de `Ok` que contiene un manejador de
archivo. En el caso de que falle, el valor de `greeting_file_result` será una
instancia de `Err` que contiene más información sobre el tipo de error que se
produjo.

Necesitamos añadir código al listado 9-3 para realizar acciones distintas según
el valor que devuelva `File::open`. El listado 9-4 muestra una forma de manejar
el `Result` con una herramienta básica, la expresión `match` que vimos en el
capítulo 6.

<Listing number="9-4" file-name="src/main.rs" caption="Usar una expresión `match` para manejar las variantes de `Result` que podrían devolverse">

```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-04/src/main.rs}}
```

</Listing>

Ten en cuenta que, al igual que la enumeración `Option`, la enumeración `Result`
y sus variantes se han traído al ámbito mediante el prelude, así que no
necesitamos especificar `Result::` antes de las variantes `Ok` y `Err` en las
ramas de `match`.

Cuando el resultado es `Ok`, este código devolverá el valor interno `file` de la
variante `Ok`, y luego asignamos ese valor de manejador de archivo a la variable
`greeting_file`. Después del `match`, podemos usar el manejador de archivo para
leer o escribir.

La otra rama del `match` maneja el caso en el que obtenemos un valor `Err` de
`File::open`. En este ejemplo, hemos optado por llamar a la macro `panic!`. Si no
hay ningún archivo llamado _hello.txt_ en nuestro directorio actual y ejecutamos
este código, veremos la siguiente salida de la macro `panic!`:

```console
{{#include ../listings/ch09-error-handling/listing-09-04/output.txt}}
```

Como de costumbre, esta salida nos dice exactamente qué ha salido mal.

### Coincidencia con distintos errores {#matching-on-different-errors}

El código del listado 9-4 hará `panic!` independientemente de por qué falló
`File::open`. Sin embargo, queremos realizar acciones distintas para distintos
motivos de fallo. Si `File::open` falló porque el archivo no existe, queremos
crear el archivo y devolver el manejador del nuevo archivo. Si `File::open` falló
por cualquier otro motivo —por ejemplo, porque no teníamos permiso para abrir el
archivo—, seguimos queriendo que el código haga `panic!` de la misma manera que
en el listado 9-4. Para esto, añadimos una expresión `match` interna, que se
muestra en el listado 9-5.

<Listing number="9-5" file-name="src/main.rs" caption="Manejar distintos tipos de errores de distintas maneras">

<!-- ignore this test because otherwise it creates hello.txt which causes other
tests to fail lol -->

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-05/src/main.rs}}
```

</Listing>

El tipo del valor que `File::open` devuelve dentro de la variante `Err` es
`io::Error`, que es una estructura proporcionada por la biblioteca estándar.
Esta estructura tiene un método, `kind`, que podemos llamar para obtener un valor
`io::ErrorKind`. La enumeración `io::ErrorKind` la proporciona la biblioteca
estándar y tiene variantes que representan los distintos tipos de errores que
pueden resultar de una operación de `io`. La variante que queremos usar es
`ErrorKind::NotFound`, que indica que el archivo que estamos intentando abrir
todavía no existe. Así que hacemos `match` sobre `greeting_file_result`, pero
también tenemos un `match` interno sobre `error.kind()`.

La condición que queremos comprobar en el `match` interno es si el valor devuelto
por `error.kind()` es la variante `NotFound` de la enumeración `ErrorKind`. Si lo
es, intentamos crear el archivo con `File::create`. Sin embargo, como
`File::create` también podría fallar, necesitamos una segunda rama en la
expresión `match` interna. Cuando no se puede crear el archivo, se imprime un
mensaje de error distinto. La segunda rama del `match` externo sigue igual, así
que el programa entra en panic ante cualquier error que no sea el de archivo no
encontrado.

> #### Alternativas a usar `match` con `Result<T, E>` {#alternatives-to-using-match-with-resultt-e}
>
> ¡Eso es mucho `match`! La expresión `match` es muy útil, pero también es algo
> muy primitivo. En el capítulo 13, aprenderás sobre las clausuras (*closure*),
> que se usan con muchos de los métodos definidos en `Result<T, E>`. Estos
> métodos pueden ser más concisos que usar `match` al manejar valores
> `Result<T, E>` en tu código.
>
> Por ejemplo, aquí tienes otra forma de escribir la misma lógica que se muestra
> en el listado 9-5, esta vez usando clausuras y el método `unwrap_or_else`:
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore
> use std::fs::File;
> use std::io::ErrorKind;
>
> fn main() {
>     let greeting_file = File::open("hello.txt").unwrap_or_else(|error| {
>         if error.kind() == ErrorKind::NotFound {
>             File::create("hello.txt").unwrap_or_else(|error| {
>                 panic!("Problem creating the file: {error:?}");
>             })
>         } else {
>             panic!("Problem opening the file: {error:?}");
>         }
>     });
> }
> ```
>
> Aunque este código tiene el mismo comportamiento que el listado 9-5, no
> contiene ninguna expresión `match` y es más limpio de leer. Vuelve a este
> ejemplo después de leer el capítulo 13 y consulta el método `unwrap_or_else` en
> la documentación de la biblioteca estándar. Muchos más de estos métodos pueden
> limpiar enormes expresiones `match` anidadas cuando trabajas con errores.

<!-- Old headings. Do not remove or links may break. -->

<a id="shortcuts-for-panic-on-error-unwrap-and-expect"></a>

#### Atajos para provocar un panic ante un error {#shortcuts-for-panic-on-error}

Usar `match` funciona lo bastante bien, pero puede ser algo verboso y no siempre
comunica bien la intención. El tipo `Result<T, E>` tiene muchos métodos
auxiliares definidos para realizar diversas tareas más específicas. El método
`unwrap` es un método abreviado implementado igual que la expresión `match` que
escribimos en el listado 9-4. Si el valor `Result` es la variante `Ok`, `unwrap`
devolverá el valor que hay dentro de `Ok`. Si el `Result` es la variante `Err`,
`unwrap` llamará a la macro `panic!` por nosotros. Aquí tienes un ejemplo de
`unwrap` en acción:

<Listing file-name="src/main.rs">

```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-04-unwrap/src/main.rs}}
```

</Listing>

Si ejecutamos este código sin un archivo _hello.txt_, veremos un mensaje de error
de la llamada a `panic!` que hace el método `unwrap`:

<!-- manual-regeneration
cd listings/ch09-error-handling/no-listing-04-unwrap
cargo run
copy and paste relevant text
-->

```text
thread 'main' panicked at src/main.rs:4:49:
called `Result::unwrap()` on an `Err` value: Os { code: 2, kind: NotFound, message: "No such file or directory" }
```

De forma similar, el método `expect` también nos permite elegir el mensaje de
error de `panic!`. Usar `expect` en lugar de `unwrap` y proporcionar buenos
mensajes de error puede comunicar tu intención y facilitar la localización del
origen de un panic. La sintaxis de `expect` es así:

<Listing file-name="src/main.rs">

```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-05-expect/src/main.rs}}
```

</Listing>

Usamos `expect` de la misma manera que `unwrap`: para devolver el manejador de
archivo o llamar a la macro `panic!`. El mensaje de error que usa `expect` en su
llamada a `panic!` será el parámetro que le pasamos a `expect`, en lugar del
mensaje predeterminado de `panic!` que usa `unwrap`. Tiene este aspecto:

<!-- manual-regeneration
cd listings/ch09-error-handling/no-listing-05-expect
cargo run
copy and paste relevant text
-->

```text
thread 'main' panicked at src/main.rs:5:10:
hello.txt should be included in this project: Os { code: 2, kind: NotFound, message: "No such file or directory" }
```

En código de calidad de producción, la mayoría de los Rustaceans eligen `expect`
en lugar de `unwrap` y dan más contexto sobre por qué se espera que la operación
siempre tenga éxito. De ese modo, si tus suposiciones alguna vez resultan
equivocadas, tienes más información para usar al depurar.

### Propagar errores {#propagating-errors}

Cuando la implementación de una función llama a algo que podría fallar, en lugar
de manejar el error dentro de la propia función, puedes devolver el error al
código que hace la llamada para que decida qué hacer. Esto se conoce como
_propagar_ el error y da más control al código que llama, donde puede haber más
información o lógica que determine cómo debe manejarse el error de la que tienes
disponible en el contexto de tu código.

Por ejemplo, el listado 9-6 muestra una función que lee un nombre de usuario de
un archivo. Si el archivo no existe o no se puede leer, esta función devolverá
esos errores al código que llamó a la función.

<Listing number="9-6" file-name="src/main.rs" caption="Una función que devuelve errores al código que llama usando `match`">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-06/src/main.rs:here}}
```

</Listing>

Esta función se puede escribir de una forma mucho más corta, pero vamos a
empezar haciendo gran parte a mano para explorar el manejo de errores; al final,
mostraremos la forma más corta. Veamos primero el tipo de retorno de la función:
`Result<String, io::Error>`. Esto significa que la función devuelve un valor del
tipo `Result<T, E>`, donde el parámetro genérico `T` se ha rellenado con el tipo
concreto `String` y el tipo genérico `E` se ha rellenado con el tipo concreto
`io::Error`.

Si esta función tiene éxito sin ningún problema, el código que llama a esta
función recibirá un valor `Ok` que contiene un `String`: el `username` que esta
función leyó del archivo. Si esta función encuentra algún problema, el código que
la llama recibirá un valor `Err` que contiene una instancia de `io::Error` con
más información sobre cuáles fueron los problemas. Elegimos `io::Error` como
tipo de retorno de esta función porque resulta ser el tipo del valor de error
devuelto por ambas operaciones que llamamos en el cuerpo de esta función y que
podrían fallar: la función `File::open` y el método `read_to_string`.

El cuerpo de la función empieza llamando a la función `File::open`. Después,
manejamos el valor `Result` con un `match` similar al del listado 9-4. Si
`File::open` tiene éxito, el manejador de archivo de la variable de patrón `file`
se convierte en el valor de la variable mutable `username_file` y la función
continúa. En el caso `Err`, en lugar de llamar a `panic!`, usamos la palabra
clave `return` para salir anticipadamente de la función por completo y pasar el
valor de error de `File::open`, ahora en la variable de patrón `e`, de vuelta al
código que llama como valor de error de esta función.

Así que, si tenemos un manejador de archivo en `username_file`, la función crea
entonces un nuevo `String` en la variable `username` y llama al método
`read_to_string` sobre el manejador de archivo de `username_file` para leer el
contenido del archivo en `username`. El método `read_to_string` también devuelve
un `Result` porque podría fallar, aunque `File::open` haya tenido éxito. Por lo
tanto, necesitamos otro `match` para manejar ese `Result`: si `read_to_string`
tiene éxito, entonces nuestra función ha tenido éxito y devolvemos el nombre de
usuario del archivo, que ahora está en `username`, envuelto en un `Ok`. Si
`read_to_string` falla, devolvemos el valor de error de la misma manera en que
devolvimos el valor de error en el `match` que manejaba el valor de retorno de
`File::open`. Sin embargo, no necesitamos decir explícitamente `return`, porque
esta es la última expresión de la función.

El código que llama a esta función se encontrará entonces con un valor `Ok` que
contiene un nombre de usuario o con un valor `Err` que contiene un `io::Error`.
Quien llama decide qué hacer con esos valores. Si el código que
llama recibe un valor `Err`, podría llamar a `panic!` y hacer que el programa
termine de forma abrupta, usar un nombre de usuario predeterminado o buscar el
nombre de usuario en otro lugar que no sea un archivo, por ejemplo. No tenemos
suficiente información sobre lo que el código que llama está intentando hacer en
realidad, así que propagamos toda la información de éxito o error hacia arriba
para que la maneje como corresponda.

Este patrón de propagar errores es tan común en Rust que Rust proporciona el
operador de signo de interrogación `?` para facilitarlo.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-shortcut-for-propagating-errors-the--operator"></a>

#### El atajo del operador `?` {#the--operator-shortcut}

El listado 9-7 muestra una implementación de `read_username_from_file` que tiene
la misma funcionalidad que la del listado 9-6, pero esta implementación usa el
operador `?`.

<Listing number="9-7" file-name="src/main.rs" caption="Una función que devuelve errores al código que llama usando el operador `?`">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-07/src/main.rs:here}}
```

</Listing>

El `?` colocado después de un valor `Result` se define para funcionar casi de la
misma manera que las expresiones `match` que definimos para manejar los valores
`Result` en el listado 9-6. Si el valor del `Result` es un `Ok`, el valor dentro
del `Ok` se devolverá desde esta expresión y el programa continuará. Si el valor
es un `Err`, el `Err` se devolverá desde toda la función como si hubiéramos usado
la palabra clave `return`, de modo que el valor de error se propague al código
que llama.

Hay una diferencia entre lo que hace la expresión `match` del listado 9-6 y lo
que hace el operador `?`: los valores de error sobre los que se llama al operador
`?` pasan por la función `from`, definida en el trait `From` de la biblioteca
estándar, que se usa para convertir valores de un tipo en otro. Cuando el
operador `?` llama a la función `from`, el tipo de error recibido se convierte en
el tipo de error definido en el tipo de retorno de la función actual. Esto es
útil cuando una función devuelve un tipo de error para representar todas las
formas en que una función podría fallar, aunque partes puedan fallar por motivos
muy distintos.

Por ejemplo, podríamos cambiar la función `read_username_from_file` del listado
9-7 para que devuelva un tipo de error personalizado llamado `OurError` que
definamos nosotros. Si además definimos `impl From<io::Error> for OurError` para
construir una instancia de `OurError` a partir de un `io::Error`, entonces las
llamadas al operador `?` en el cuerpo de `read_username_from_file` llamarán a
`from` y convertirán los tipos de error sin necesidad de añadir más código a la
función.

En el contexto del listado 9-7, el `?` al final de la llamada a `File::open`
devolverá el valor dentro de un `Ok` a la variable `username_file`. Si se produce
un error, el operador `?` saldrá anticipadamente de toda la función y dará
cualquier valor `Err` al código que llama. Lo mismo se aplica al `?` al final de
la llamada a `read_to_string`.

El operador `?` elimina mucho código repetitivo y hace que la implementación de
esta función sea más sencilla. Incluso podríamos acortar aún más este código
encadenando llamadas a métodos inmediatamente después del `?`, como se muestra
en el listado 9-8.

<Listing number="9-8" file-name="src/main.rs" caption="Encadenar llamadas a métodos después del operador `?`">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-08/src/main.rs:here}}
```

</Listing>

Hemos movido la creación del nuevo `String` en `username` al principio de la
función; esa parte no ha cambiado. En lugar de crear una variable
`username_file`, hemos encadenado la llamada a `read_to_string` directamente
sobre el resultado de `File::open("hello.txt")?`. Seguimos teniendo un `?` al
final de la llamada a `read_to_string`, y seguimos devolviendo un valor `Ok` que
contiene `username` cuando tanto `File::open` como `read_to_string` tienen éxito,
en lugar de devolver errores. La funcionalidad vuelve a ser la misma que en los
listados 9-6 y 9-7; esta es simplemente otra forma distinta y más ergonómica de
escribirlo.

El listado 9-9 muestra una forma de acortar esto aún más usando
`fs::read_to_string`.

<Listing number="9-9" file-name="src/main.rs" caption="Usar `fs::read_to_string` en lugar de abrir y luego leer el archivo">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-09/src/main.rs:here}}
```

</Listing>

Leer un archivo en una cadena es una operación bastante común, así que la
biblioteca estándar proporciona la práctica función `fs::read_to_string`, que
abre el archivo, crea un nuevo `String`, lee el contenido del archivo, coloca el
contenido en ese `String` y lo devuelve. Por supuesto, usar `fs::read_to_string`
no nos da la oportunidad de explicar todo el manejo de errores, así que lo
hicimos primero de la forma más larga.

<!-- Old headings. Do not remove or links may break. -->

<a id="where-the--operator-can-be-used"></a>

#### Dónde usar el operador `?` {#where-to-use-the--operator}

El operador `?` solo se puede usar en funciones cuyo tipo de retorno sea
compatible con el valor sobre el que se usa el `?`. Esto se debe a que el
operador `?` está definido para realizar un retorno anticipado de un valor fuera
de la función, de la misma manera que la expresión `match` que definimos en el
listado 9-6. En el listado 9-6, el `match` usaba un valor `Result`, y la rama de
retorno anticipado devolvía un valor `Err(e)`. El tipo de retorno de la función
tiene que ser un `Result` para que sea compatible con este `return`.

En el listado 9-10, veamos el error que obtendremos si usamos el operador `?` en
una función `main` con un tipo de retorno incompatible con el tipo del valor
sobre el que usamos `?`.

<Listing number="9-10" file-name="src/main.rs" caption="Intentar usar el `?` en la función `main` que devuelve `()` no compilará.">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-10/src/main.rs}}
```

</Listing>

Este código abre un archivo, lo que podría fallar. El operador `?` sigue al
valor `Result` devuelto por `File::open`, pero esta función `main` tiene el tipo
de retorno `()`, no `Result`. Cuando compilamos este código, obtenemos el
siguiente mensaje de error:

```console
{{#include ../listings/ch09-error-handling/listing-09-10/output.txt}}
```

Este error señala que solo se nos permite usar el operador `?` en una función que
devuelva `Result`, `Option` u otro tipo que implemente `FromResidual`.

Para corregir el error, tienes dos opciones. Una opción es cambiar el tipo de
retorno de tu función para que sea compatible con el valor sobre el que usas el
operador `?`, siempre que no tengas restricciones que lo impidan. La otra opción
es usar un `match` o uno de los métodos de `Result<T, E>` para manejar el
`Result<T, E>` de la forma que sea adecuada.

El mensaje de error también mencionaba que `?` se puede usar con valores
`Option<T>`. Al igual que cuando se usa `?` con `Result`, solo puedes usar `?`
con `Option` en una función que devuelva un `Option`. El comportamiento del
operador `?` cuando se llama sobre un `Option<T>` es similar a su comportamiento
cuando se llama sobre un `Result<T, E>`: si el valor es `None`, el `None` se
devolverá anticipadamente desde la función en ese punto. Si el valor es `Some`,
el valor dentro del `Some` es el valor resultante de la expresión y la función
continúa. El listado 9-11 tiene un ejemplo de una función que encuentra el último
carácter de la primera línea del texto dado.

<Listing number="9-11" caption="Usar el operador `?` con un valor `Option<T>`">

```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-11/src/main.rs:here}}
```

</Listing>

Esta función devuelve `Option<char>` porque es posible que haya un carácter ahí,
pero también es posible que no lo haya. Este código toma el argumento de slice de
cadena `text` y llama al método `lines` sobre él, que devuelve un iterador sobre
las líneas de la cadena. Como esta función quiere examinar la primera línea,
llama a `next` sobre el iterador para obtener su primer valor. Si `text` es la
cadena vacía, esta llamada a `next` devolverá `None`, en cuyo caso
usamos `?` para detenernos y devolver `None` desde `last_char_of_first_line`. Si
`text` no es la cadena vacía, `next` devolverá un valor `Some` que contiene un
slice de cadena de la primera línea de `text`.

El `?` extrae el slice de cadena, y podemos llamar a `chars` sobre ese slice de
cadena para obtener un iterador de sus caracteres. Nos interesa el último carácter
de esta primera línea, así que llamamos a `last` para devolver el último elemento
del iterador. Esto es un `Option` porque es posible que la primera línea sea la
cadena vacía; por ejemplo, si `text` comienza con una línea en blanco pero tiene
caracteres en otras líneas, como en `"\nhi"`. Sin embargo, si hay un último
carácter en la primera línea, se devolverá en la variante `Some`. El operador `?`
en el medio nos da una forma concisa de expresar esta lógica, lo que nos permite
implementar la función en una sola línea. Si no pudiéramos usar el operador `?`
con `Option`, tendríamos que implementar esta lógica usando más llamadas a
métodos o una expresión `match`.

Ten en cuenta que puedes usar el operador `?` con un `Result` en una función que
devuelva `Result`, y puedes usar el operador `?` con un `Option` en una función
que devuelva `Option`, pero no puedes mezclarlos. El operador `?` no convertirá
automáticamente un `Result` en un `Option` ni viceversa; en esos casos, puedes
usar métodos como el método `ok` de `Result` o el método `ok_or` de `Option` para
hacer la conversión explícita.

Hasta ahora, todas las funciones `main` que hemos usado devuelven `()`. La
función `main` es especial porque es el punto de entrada y de salida de un
programa ejecutable, y hay restricciones sobre cuál puede ser su tipo de retorno
para que el programa se comporte como se espera.

Por suerte, `main` también puede devolver un `Result<(), E>`. El listado 9-12
contiene el código del listado 9-10, pero hemos cambiado el tipo de retorno de
`main` a `Result<(), Box<dyn Error>>` y hemos añadido un valor de retorno `Ok(())`
al final. Ahora este código compilará.

<Listing number="9-12" file-name="src/main.rs" caption="Cambiar `main` para que devuelva `Result<(), E>` permite usar el operador `?` con valores `Result`.">

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-12/src/main.rs}}
```

</Listing>

El tipo `Box<dyn Error>` es un objeto trait, del que hablaremos en [«Usar
objetos trait para abstraer el comportamiento compartido»][trait-objects]<!-- ignore -->
en el capítulo 18. Por ahora, puedes interpretar `Box<dyn Error>` como
«cualquier tipo de error». Se permite usar `?` con un valor `Result` en una
función `main` con el tipo de error `Box<dyn Error>` porque permite devolver
anticipadamente cualquier valor `Err`. Aunque el cuerpo de esta función `main`
solo devolverá errores de tipo `std::io::Error`, al especificar
`Box<dyn Error>`, esta firma seguirá siendo correcta incluso si se añade al
cuerpo de `main` más código que devuelva otros errores.

Cuando una función `main` devuelve un `Result<(), E>`, el ejecutable saldrá con
un valor `0` si `main` devuelve `Ok(())` y saldrá con un valor distinto de cero
si `main` devuelve un valor `Err`. Los ejecutables escritos en C devuelven enteros
cuando terminan: los programas que terminan con éxito devuelven el entero `0`, y
los programas que tienen errores devuelven algún entero distinto de `0`. Rust
también devuelve enteros desde los ejecutables para ser compatible con esta
convención.

La función `main` puede devolver cualquier tipo que implemente [el trait
`std::process::Termination`][termination]<!-- ignore -->, que contiene una
función `report` que devuelve un `ExitCode`. Consulta la documentación de la
biblioteca estándar para obtener más información sobre cómo implementar el trait
`Termination` para tus propios tipos.

Ahora que hemos analizado los detalles de llamar a `panic!` o devolver `Result`,
volvamos al tema de cómo decidir cuál es apropiado usar en cada caso.

[handle_failure]: ch02-00-guessing-game-tutorial.html#handling-potential-failure-with-result
[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[termination]: ../std/process/trait.Termination.html
