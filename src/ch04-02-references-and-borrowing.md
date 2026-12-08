## Referencias y préstamos {#references-and-borrowing}

El problema con el código de la tupla del listado 4-5 es que tenemos que
devolver el `String` a la función que llama para poder seguir usando
el `String` después de llamar a `calculate_length`, porque el `String` se movió
a `calculate_length`. En su lugar, podemos proporcionar una referencia al valor
de tipo `String`. Una referencia es como un puntero: es una dirección que
podemos seguir para acceder a los datos almacenados en esa dirección; esos datos
son propiedad de otra variable. A diferencia de un
puntero, se garantiza que una referencia apunta a un valor válido de un tipo
determinado durante todo el tiempo de vida de esa referencia.

Así es como definirías y usarías una función `calculate_length` que tiene una
referencia a un objeto como parámetro en lugar de tomar la propiedad del valor:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-07-reference/src/main.rs:all}}
```

</Listing>

Primero, observa que todo el código de la tupla en la declaración de la variable
y en el valor de retorno de la función ha desaparecido. Segundo, ten en cuenta
que pasamos `&s1` a `calculate_length` y que, en su definición, recibimos
`&String` en lugar de `String`. Estos signos representan referencias y te
permiten referirte a algún valor sin tomar su propiedad. La figura 4-6
representa este concepto.

<img alt="Tres tablas: la tabla de s contiene solo un puntero a la tabla de s1.
La tabla de s1 contiene los datos de la pila de s1 y apunta a los datos de la
cadena en el montículo." src="img/trpl04-06.svg" class="center" />

<span class="caption">Figura 4-6: Diagrama de `s`, de tipo `&String`,
apuntando a `s1`, de tipo `String`</span>

> Nota: Lo contrario de crear una referencia con `&` es la
> _desreferenciación_, que se realiza con el operador de desreferencia, `*`.
> Veremos algunos usos del operador de desreferencia en el capítulo 8 y
> analizaremos los detalles de la desreferenciación en el capítulo 15.

Veamos más de cerca la llamada a la función que aparece aquí:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-07-reference/src/main.rs:here}}
```

La sintaxis `&s1` nos permite crear una referencia que _se refiere_ al valor de
`s1` pero no lo posee. Como la referencia no lo posee, el valor al que apunta no
se liberará cuando la referencia deje de usarse.

Del mismo modo, la firma de la función usa `&` para indicar que el tipo del
parámetro `s` es una referencia. Añadamos algunas anotaciones explicativas:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-08-reference-with-annotations/src/main.rs:here}}
```

El ámbito en el que la variable `s` es válida es el mismo que el de cualquier
parámetro de función, pero el valor al que apunta la referencia no se libera
cuando `s` deja de usarse, porque `s` no tiene la propiedad. Cuando las
funciones tienen referencias como parámetros en lugar de los valores en sí, no
necesitamos devolver los valores para restituir la propiedad, porque nunca la
tuvimos.

La acción de crear una referencia se llama _préstamo_ (*borrowing*). Como en la
vida real, si una persona es propietaria de algo, puedes tomarlo prestado.
Cuando terminas, tienes que devolvérselo. No es tuyo.

Entonces, ¿qué ocurre si intentamos modificar algo que estamos tomando
prestado? Prueba el código del listado 4-6. Alerta de spoiler: ¡no funciona!

<Listing number="4-6" file-name="src/main.rs" caption="Intento de modificar un valor prestado">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-06/src/main.rs}}
```

</Listing>

Este es el error:

```console
{{#include ../listings/ch04-understanding-ownership/listing-04-06/output.txt}}
```

Así como las variables son inmutables de forma predeterminada, las referencias
también lo son. No se nos permite modificar algo a lo que tenemos una
referencia.

### Referencias mutables {#mutable-references}

Podemos corregir el código del listado 4-6 para poder modificar un valor
prestado con solo unos pequeños ajustes que usen, en su lugar, una _referencia
mutable_:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-09-fixes-listing-04-06/src/main.rs}}
```

</Listing>

Primero, cambiamos `s` para que sea `mut`. Luego, creamos una referencia mutable
con `&mut s` donde llamamos a la función `change` y actualizamos la firma de la
función para que acepte una referencia mutable con `some_string: &mut String`.
Esto deja muy claro que la función `change` mutará el valor que toma prestado.

Las referencias mutables tienen una restricción importante: si tienes una
referencia mutable a un valor, no puedes tener ninguna otra referencia a ese
valor. Este código, que intenta crear dos referencias mutables a `s`, fallará:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-10-multiple-mut-not-allowed/src/main.rs:here}}
```

</Listing>

Este es el error:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-10-multiple-mut-not-allowed/output.txt}}
```

Este error indica que el código no es válido porque no podemos tomar prestado
`s` como mutable más de una vez al mismo tiempo. El primer préstamo mutable está
en `r1` y debe durar hasta que se use en el `println!`, pero entre la creación de
esa referencia mutable y su uso, intentamos crear otra referencia mutable en
`r2` que toma prestados los mismos datos que `r1`.

La restricción que impide tener varias referencias mutables a los mismos datos
al mismo tiempo permite la mutación, pero de forma muy controlada. Es algo que
a los nuevos Rustaceans les cuesta, porque la mayoría de los lenguajes te
permiten mutar cuando quieras. La ventaja de esta restricción es
que Rust puede prevenir las carreras de datos en tiempo de compilación. Una
_carrera de datos_ (*data race*) es similar a una condición de carrera y ocurre
cuando se dan estas tres circunstancias:

- Dos o más punteros acceden a los mismos datos al mismo tiempo.
- Al menos uno de los punteros se usa para escribir en los datos.
- No se está usando ningún mecanismo para sincronizar el acceso a los datos.

Las carreras de datos provocan comportamiento indefinido y pueden ser difíciles
de diagnosticar y corregir cuando intentas localizarlas en tiempo de ejecución;
¡Rust previene este problema al negarse a compilar código que tenga carreras de
datos!

Como siempre, podemos usar llaves para crear un nuevo ámbito, lo que permite
tener varias referencias mutables, aunque no _simultáneas_:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-11-muts-in-separate-scopes/src/main.rs:here}}
```

Rust aplica una regla similar para combinar referencias mutables e inmutables.
Este código produce un error:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-12-immutable-and-mutable-not-allowed/src/main.rs:here}}
```

Este es el error:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-12-immutable-and-mutable-not-allowed/output.txt}}
```

¡Uf! _Tampoco_ podemos tener una referencia mutable mientras tenemos una
inmutable al mismo valor.

¡Quienes usan una referencia inmutable no esperan que el valor cambie de
repente bajo sus pies! Sin embargo, se permiten varias referencias inmutables
porque nadie que solo esté leyendo los datos puede afectar a la lectura que
hacen los demás.

Ten en cuenta que el ámbito de una referencia comienza en el punto en que se
introduce y continúa hasta la última vez que se usa esa referencia. Por ejemplo,
este código compilará porque el último uso de las referencias inmutables se
produce en el `println!`, antes de que se introduzca la referencia mutable:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-13-reference-scope-ends/src/main.rs:here}}
```

Los ámbitos de las referencias inmutables `r1` y `r2` terminan después del
`println!` donde se usan por última vez, lo cual ocurre antes de que se cree la
referencia mutable `r3`. Estos ámbitos no se solapan, así que este código está
permitido: el compilador puede determinar que la referencia ya no se está usando
en un punto anterior al final del ámbito.

Aunque los errores de préstamo pueden resultar frustrantes a veces, recuerda
que es el compilador de Rust el que señala un posible error de forma temprana
(en tiempo de compilación en lugar de en tiempo de ejecución) y te muestra
exactamente dónde está el problema. Así, no tienes que investigar por qué tus
datos no son lo que pensabas que eran.

### Referencias colgantes {#dangling-references}

En los lenguajes con punteros, es fácil crear por error un _puntero colgante_
—un puntero que apunta a una ubicación de memoria que puede haber sido cedida a
otro— al liberar memoria mientras se conserva un puntero a esa memoria. En Rust,
en cambio, el compilador garantiza que las referencias nunca serán _referencias
colgantes_ (*dangling references*): si tienes una referencia a unos datos, el
compilador se asegurará de que los datos no salgan del ámbito antes que la
referencia a ellos.

Intentemos crear una referencia colgante para ver cómo Rust las impide con un
error en tiempo de compilación:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-14-dangling-reference/src/main.rs}}
```

</Listing>

Este es el error:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-14-dangling-reference/output.txt}}
```

Este mensaje de error hace referencia a una característica que aún no hemos
visto: los tiempos de vida (*lifetimes*). Analizaremos los tiempos de vida en
detalle en el capítulo 10. Pero, si pasas por alto las partes sobre los tiempos
de vida, el mensaje sí contiene la clave de por qué este código es un problema:

```text
this function's return type contains a borrowed value, but there is no value
for it to be borrowed from
```

Veamos con más detalle qué ocurre exactamente en cada etapa de nuestro código
`dangle`:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-15-dangling-reference-annotated/src/main.rs:here}}
```

</Listing>

Como `s` se crea dentro de `dangle`, cuando el código de `dangle` termine, se
liberará `s`. Pero intentamos devolver una referencia a esa variable. Eso
significa que esta referencia apuntaría a un `String` no válido. ¡Eso no sirve!
Rust no nos dejará hacerlo.

La solución aquí es devolver el `String` directamente:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-16-no-dangle/src/main.rs:here}}
```

Esto funciona sin problemas. La propiedad se mueve fuera y no se libera nada.

### Las reglas de las referencias {#the-rules-of-references}

Recapitulemos lo que hemos visto sobre las referencias:

- En cualquier momento, puedes tener _o bien_ una referencia mutable _o_
  cualquier número de referencias inmutables.
- Las referencias siempre deben ser válidas.

A continuación, veremos otro tipo de referencia: los slices.
