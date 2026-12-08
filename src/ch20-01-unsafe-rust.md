## Rust `unsafe` {#unsafe-rust}

Todo el código que hemos analizado hasta ahora ha contado con las garantías de
seguridad de memoria de Rust, aplicadas en tiempo de compilación. Sin embargo,
Rust esconde en su interior un segundo lenguaje que no impone estas garantías de
seguridad de memoria: se llama _Rust `unsafe`_ y funciona igual que Rust normal,
pero nos concede superpoderes adicionales.

Rust `unsafe` existe porque, por naturaleza, el análisis estático es
conservador. Cuando el compilador intenta determinar si el código respeta o no
las garantías, prefiere rechazar algunos programas válidos antes que aceptar
programas no válidos. Aunque puede que el código _esté_ bien, si el compilador
de Rust no tiene suficiente información para estar seguro, lo rechazará. En
estos casos, puedes usar código `unsafe` para decirle al compilador: «Confía en
mí, sé lo que hago». No obstante, ten presente que usas Rust `unsafe` bajo tu
propia responsabilidad: si usas código `unsafe` de forma incorrecta, pueden
surgir problemas debido a la falta de seguridad de memoria, como desreferenciar
un puntero nulo.

Otra razón por la que Rust tiene un alter ego `unsafe` es que el hardware
subyacente de la computadora es intrínsecamente inseguro. Si Rust no te
permitiera realizar operaciones `unsafe`, no podrías llevar a cabo ciertas
tareas. Rust necesita permitirte hacer programación de sistemas de bajo nivel,
como interactuar directamente con el sistema operativo o incluso escribir tu
propio sistema operativo. La programación de sistemas de bajo nivel es uno de
los objetivos del lenguaje. Veamos qué podemos hacer con Rust `unsafe` y cómo
hacerlo.

<!-- Old headings. Do not remove or links may break. -->

<a id="unsafe-superpowers"></a>

### Ejercer los superpoderes de `unsafe` {#performing-unsafe-superpowers}

Para pasar a Rust `unsafe`, usa la palabra clave `unsafe` y abre un bloque nuevo
que contenga el código `unsafe`. En Rust `unsafe` puedes realizar cinco acciones
que no puedes hacer en Rust seguro, y que llamamos _superpoderes de
`unsafe`_. Estos superpoderes te permiten:

1. Desreferenciar un puntero crudo.
1. Llamar a una función o método `unsafe`.
1. Acceder a una variable estática mutable o modificarla.
1. Implementar un trait `unsafe`.
1. Acceder a los campos de `union`.

Es importante entender que `unsafe` no desactiva el *borrow checker*
(verificador de préstamos) ni ninguno de los demás mecanismos de comprobación de
seguridad de Rust: si usas una referencia en código `unsafe`, se seguirá
comprobando. La palabra clave `unsafe` solo te da acceso a estas cinco
características, que el compilador no comprueba en busca de problemas de
seguridad de memoria. Aun así, dentro de un bloque `unsafe` sigues teniendo
cierto grado de seguridad.

Además, `unsafe` no significa que el código del bloque sea necesariamente
peligroso ni que vaya a tener, sin duda, problemas de seguridad de memoria: la
intención es que, como programador, te asegures de que el código dentro de un
bloque `unsafe` acceda a la memoria de forma válida.

Las personas son falibles y los errores ocurren, pero al exigir que estas
cinco operaciones `unsafe` estén dentro de bloques anotados con `unsafe`, sabrás
que cualquier error relacionado con la seguridad de memoria debe estar dentro de
un bloque `unsafe`. Mantén los bloques `unsafe` pequeños; lo agradecerás más
adelante cuando investigues errores de memoria.

Para aislar el código `unsafe` tanto como sea posible, lo mejor es encerrarlo en
una abstracción segura y proporcionar una API segura, algo que veremos más
adelante en el capítulo, cuando examinemos las funciones y métodos `unsafe`.
Algunas partes de la biblioteca estándar están implementadas como abstracciones
seguras sobre código `unsafe` que ha sido auditado. Envolver código `unsafe` en
una abstracción segura impide que los usos de `unsafe` se filtren a todos los
lugares donde tú o tus usuarios podrían querer usar la funcionalidad implementada
con él, porque usar una abstracción segura es seguro.

Veamos uno por uno los cinco superpoderes de `unsafe`. También veremos algunas
abstracciones que proporcionan una interfaz segura para el código `unsafe`.

### Desreferenciar un puntero crudo {#dereferencing-a-raw-pointer}

En el capítulo 4, en la sección [«Referencias colgantes»][dangling-references]<!-- ignore
-->, mencionamos que el compilador garantiza que las referencias siempre sean
válidas. Rust `unsafe` tiene dos tipos nuevos llamados _punteros crudos_ (*raw
pointers*) que son similares a las referencias. Al igual que las referencias,
los punteros crudos pueden ser inmutables o mutables y se escriben como `*const
T` y `*mut T`, respectivamente. El asterisco no es el operador de desreferencia;
forma parte del nombre del tipo. En el contexto de los punteros crudos,
_inmutable_ significa que no se puede asignar directamente al valor apuntado
después de desreferenciar el puntero.

A diferencia de las referencias y los punteros inteligentes, los punteros
crudos:

- Pueden ignorar las reglas de préstamo y tener a la vez punteros inmutables y
  mutables, o varios punteros mutables, a la misma ubicación
- No se garantiza que apunten a memoria válida
- Pueden ser nulos
- No implementan ninguna limpieza automática

Al renunciar a que Rust aplique estas garantías, puedes sacrificar la seguridad
garantizada a cambio de un mayor rendimiento o de la capacidad de interactuar
con otro lenguaje o hardware donde las garantías de Rust no se aplican.

El listado 20-1 muestra cómo crear un puntero crudo inmutable y otro mutable.

<Listing number="20-1" caption="Crear punteros crudos con los operadores de préstamo crudo">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-01/src/main.rs:here}}
```

</Listing>

Observa que no incluimos la palabra clave `unsafe` en este código. Podemos crear
punteros crudos en código seguro; lo que no podemos hacer es desreferenciar
punteros crudos fuera de un bloque `unsafe`, como verás en un momento.

Hemos creado punteros crudos con los operadores de préstamo crudo: `&raw const
num` crea un puntero crudo inmutable `*const i32`, y `&raw mut num` crea un
puntero crudo mutable `*mut i32`. Como los creamos directamente a partir de una
variable local, sabemos que estos punteros crudos en concreto son válidos, pero
no podemos suponer lo mismo de cualquier puntero crudo.

Para demostrarlo, a continuación crearemos un puntero crudo de cuya validez no
podemos estar tan seguros, usando la palabra clave `as` para convertir un valor
en lugar del operador de préstamo crudo. El listado 20-2 muestra cómo crear un
puntero crudo a una ubicación arbitraria de la memoria. Intentar usar memoria
arbitraria es comportamiento indefinido: puede que haya datos en esa dirección o
puede que no; puede que el compilador optimice el código para que no haya ningún
acceso a memoria, o que el programa termine con un fallo de segmentación.
Normalmente, no hay ninguna buena razón para escribir código así, sobre todo
cuando en su lugar puedes usar un operador de préstamo crudo, pero es posible.

<Listing number="20-2" caption="Crear un puntero crudo a una dirección de memoria arbitraria">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-02/src/main.rs:here}}
```

</Listing>

Recuerda que podemos crear punteros crudos en código seguro, pero no podemos
desreferenciarlos ni leer los datos a los que apuntan. En el listado 20-3, usamos
el operador de desreferencia `*` sobre un puntero crudo, lo que requiere un
bloque `unsafe`.

<Listing number="20-3" caption="Desreferenciar punteros crudos dentro de un bloque `unsafe`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-03/src/main.rs:here}}
```

</Listing>

Crear un puntero no hace ningún daño; solo cuando intentamos acceder al valor al
que apunta podemos acabar tratando con un valor no válido.

Ten en cuenta también que en los listados 20-1 y 20-3 creamos punteros crudos
`*const i32` y `*mut i32` que apuntaban ambos a la misma ubicación de memoria,
donde se almacena `num`. Si en su lugar intentáramos crear una referencia
inmutable y otra mutable a `num`, el código no compilaría, porque las reglas de
propiedad de Rust no permiten una referencia mutable al mismo tiempo que
cualquier referencia inmutable. Con los punteros crudos, podemos crear un
puntero mutable y un puntero inmutable a la misma ubicación y cambiar los datos
a través del puntero mutable, lo que podría crear una carrera de datos. ¡Ten
cuidado!

Con todos estos peligros, ¿por qué usarías punteros crudos? Un caso de uso
importante es la interacción con código C, como verás en la siguiente sección.
Otro caso es la creación de abstracciones seguras que el *borrow checker* no
comprende. Presentaremos las funciones `unsafe` y después veremos un ejemplo de
abstracción segura que usa código `unsafe`.

### Llamar a una función o método `unsafe` {#calling-an-unsafe-function-or-method}

El segundo tipo de operación que puedes realizar en un bloque `unsafe` es llamar
a funciones `unsafe`. Las funciones y métodos `unsafe` son exactamente iguales
que las funciones y métodos normales, pero tienen un `unsafe` adicional antes
del resto de la definición. La palabra clave `unsafe` en este contexto indica
que la función tiene requisitos que debemos cumplir cuando la llamamos, porque
Rust no puede garantizar que los hayamos cumplido. Al llamar a una función
`unsafe` dentro de un bloque `unsafe`, estamos diciendo que hemos leído la
documentación de la función y que asumimos la responsabilidad de cumplir sus
contratos.

Aquí tienes una función `unsafe` llamada `dangerous` que no hace nada en su
cuerpo:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-01-unsafe-fn/src/main.rs:here}}
```

Debemos llamar a la función `dangerous` dentro de un bloque `unsafe` aparte. Si
intentamos llamar a `dangerous` sin el bloque `unsafe`, obtendremos un error:

```console
{{#include ../listings/ch20-advanced-features/output-only-01-missing-unsafe/output.txt}}
```

Con el bloque `unsafe`, le aseguramos a Rust que hemos leído la documentación de
la función, que entendemos cómo usarla correctamente y que hemos verificado que
cumplimos su contrato.

Para realizar operaciones `unsafe` en el cuerpo de una función `unsafe`, sigues
necesitando un bloque `unsafe`, igual que dentro de una función normal, y el
compilador te avisará si lo olvidas. Esto nos ayuda a mantener los bloques
`unsafe` tan pequeños como sea posible, ya que puede que las operaciones
`unsafe` no sean necesarias en todo el cuerpo de la función.

#### Crear una abstracción segura sobre código `unsafe` {#creating-a-safe-abstraction-over-unsafe-code}

Que una función contenga código `unsafe` no significa que tengamos que marcarla
entera como `unsafe`. De hecho, envolver código `unsafe` en una función segura
es una abstracción habitual. Como ejemplo, estudiemos la función `split_at_mut`
de la biblioteca estándar, que requiere algo de código `unsafe`. Exploraremos
cómo podríamos implementarla. Este método seguro está definido para slices
mutables: toma un slice y lo convierte en dos dividiéndolo en el índice que se
pasa como argumento. El listado 20-4 muestra cómo usar `split_at_mut`.

<Listing number="20-4" caption="Usar la función segura `split_at_mut`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-04/src/main.rs:here}}
```

</Listing>

No podemos implementar esta función usando solo Rust seguro. Un intento podría
parecerse al listado 20-5, que no compilará. Por simplicidad, implementaremos
`split_at_mut` como una función en lugar de un método, y solo para slices de
valores `i32`, no para un tipo genérico `T`.

<Listing number="20-5" caption="Un intento de implementación de `split_at_mut` usando solo Rust seguro">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-05/src/main.rs:here}}
```

</Listing>

Esta función primero obtiene la longitud total del slice. Después, comprueba con
una aserción que el índice recibido como parámetro esté dentro del slice,
verificando que sea menor o igual que la longitud. La aserción significa que, si
le pasamos un índice mayor que la longitud para dividir el slice, la función
provocará un *panic* (pánico) antes de intentar usar ese índice.

Luego devolvemos dos slices mutables en una tupla: uno desde el inicio del slice
original hasta el índice `mid`, y otro desde `mid` hasta el final del slice.

Cuando intentamos compilar el código del listado 20-5, obtenemos un error:

```console
{{#include ../listings/ch20-advanced-features/listing-20-05/output.txt}}
```

El *borrow checker* de Rust no puede entender que estamos tomando prestadas
partes distintas del slice; solo sabe que tomamos prestado del mismo slice dos
veces. Tomar prestadas partes distintas de un slice es fundamentalmente
correcto, porque los dos slices no se solapan, pero Rust no es lo bastante
inteligente para saberlo. Cuando sabemos que el código es correcto pero Rust no,
es el momento de recurrir al código `unsafe`.

El listado 20-6 muestra cómo usar un bloque `unsafe`, un puntero crudo y algunas
llamadas a funciones `unsafe` para hacer que funcione la implementación de
`split_at_mut`.

<Listing number="20-6" caption="Usar código `unsafe` en la implementación de la función `split_at_mut`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-06/src/main.rs:here}}
```

</Listing>

Recuerda que, en la sección [«El tipo slice»][the-slice-type]<!-- ignore -->
del capítulo 4, dijimos que un slice es un puntero a unos datos junto con la
longitud del slice. Usamos el método `len` para obtener la longitud de un slice y
el método `as_mut_ptr` para acceder al puntero crudo de un slice. En este caso, como
tenemos un slice mutable de valores `i32`, `as_mut_ptr` devuelve un puntero
crudo de tipo `*mut i32`, que hemos guardado en la variable `ptr`.

Mantenemos la aserción de que el índice `mid` está dentro del slice. Después
llegamos al código `unsafe`: la función `slice::from_raw_parts_mut` toma un
puntero crudo y una longitud, y crea un slice. Usamos esta función para crear un
slice que empieza en `ptr` y tiene una longitud de `mid` elementos. Luego llamamos
al método `add` sobre `ptr` con `mid` como argumento para obtener un puntero
crudo que empieza en `mid`, y creamos un slice usando ese puntero y el número
restante de elementos después de `mid` como longitud.

La función `slice::from_raw_parts_mut` es `unsafe` porque recibe un puntero crudo
y debe confiar en que ese puntero es válido. El método `add` de los punteros
crudos también es `unsafe`, porque debe confiar en que la ubicación desplazada
también es un puntero válido. Por lo tanto, tuvimos que envolver nuestras
llamadas a `slice::from_raw_parts_mut` y `add` en un bloque `unsafe` para poder
llamarlas. Al examinar el código y añadir la aserción de que `mid` debe ser
menor o igual que `len`, podemos ver que todos los punteros crudos usados dentro
del bloque `unsafe` serán punteros válidos a datos dentro del slice. Este es un
uso aceptable y apropiado de `unsafe`.

Ten en cuenta que no necesitamos marcar como `unsafe` la función `split_at_mut`
resultante, y podemos llamarla desde Rust seguro. Hemos creado una abstracción
segura sobre el código `unsafe` con una implementación de la función que usa
código `unsafe` de forma segura, porque solo crea punteros válidos a partir de
los datos a los que la función tiene acceso.

En cambio, el uso de `slice::from_raw_parts_mut` del listado 20-7 probablemente
provocaría un fallo cuando se usara el slice. Este código toma una ubicación de
memoria arbitraria y crea un slice de 10 000 elementos.

<Listing number="20-7" caption="Crear un slice a partir de una ubicación de memoria arbitraria">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-07/src/main.rs:here}}
```

</Listing>

No somos propietarios de la memoria de esa ubicación arbitraria, y no hay
garantía de que el slice que crea este código contenga valores `i32` válidos.
Intentar usar `values` como si fuera un slice válido provoca comportamiento
indefinido.

#### Usar funciones `extern` para llamar a código externo {#using-extern-functions-to-call-external-code}

A veces tu código Rust puede necesitar interactuar con código escrito en otro
lenguaje. Para ello, Rust tiene la palabra clave `extern`, que facilita la
creación y el uso de una _interfaz de función externa_ (*Foreign Function
Interface*, FFI), una forma de que un lenguaje de programación defina funciones
y permita que otro lenguaje de programación distinto (externo) las llame.

El listado 20-8 muestra cómo establecer una integración con la función `abs` de
la biblioteca estándar de C. Por lo general, no es seguro llamar desde código
Rust a las funciones declaradas dentro de bloques `extern`, así que los bloques
`extern` también deben marcarse como `unsafe`. La razón es que otros lenguajes
no imponen las reglas y garantías de Rust, y Rust no puede comprobarlas, por lo
que la responsabilidad de garantizar la seguridad recae en quien programa.

<Listing number="20-8" file-name="src/main.rs" caption="Declarar y llamar a una función `extern` definida en otro lenguaje">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-08/src/main.rs}}
```

</Listing>

Dentro del bloque `unsafe extern "C"`, enumeramos los nombres y las firmas de
las funciones externas de otro lenguaje que queremos llamar. La parte `"C"`
define qué _interfaz binaria de aplicación_ (*application binary interface*, ABI)
usa la función externa: la ABI define cómo llamar a la función en el nivel de
código ensamblador. La ABI `"C"` es la más común y sigue la ABI del lenguaje de
programación C. Hay información sobre todas las ABIs que admite Rust en [la
referencia de Rust][ABI].

Todo elemento declarado dentro de un bloque `unsafe extern` es implícitamente
`unsafe`. Sin embargo, algunas funciones FFI *sí* son seguras de llamar. Por
ejemplo, la función `abs` de la biblioteca estándar de C no plantea ningún
problema de seguridad de memoria y sabemos que se puede llamar con cualquier
`i32`. En casos como este, podemos usar la palabra clave `safe` para indicar que
esta función en concreto es segura de llamar aunque esté en un bloque
`unsafe extern`. Una vez hecho ese cambio, llamarla ya no requiere un
bloque `unsafe`, como muestra el listado 20-9.

<Listing number="20-9" file-name="src/main.rs" caption="Marcar explícitamente una función como `safe` dentro de un bloque `unsafe extern` y llamarla de forma segura">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-09/src/main.rs}}
```

</Listing>

¡El mero hecho de marcar una función como `safe` no la hace segura! Más bien es
como una promesa que le haces a Rust de que es segura. ¡Sigue siendo tu
responsabilidad asegurarte de que esa promesa se cumpla!

#### Llamar a funciones Rust desde otros lenguajes {#calling-rust-functions-from-other-languages}

También podemos usar `extern` para crear una interfaz que permita a otros
lenguajes llamar a funciones Rust. En lugar de crear un bloque `extern`
completo, añadimos la palabra clave `extern` y especificamos la ABI que se usará
justo antes de la palabra clave `fn` de la función correspondiente. También
debemos añadir la anotación `#[unsafe(no_mangle)]` para decirle al compilador de
Rust que no altere el nombre de esta función. La _alteración de nombres_
(*mangling*) es el proceso por el cual un compilador cambia el nombre que hemos
dado a una función por otro que contiene más información para que la consuman
otras partes del proceso de compilación, pero que es menos legible para las
personas.
Cada compilador de lenguaje de programación altera los nombres de forma
ligeramente distinta, así que, para que otros lenguajes puedan referirse a una
función Rust por su nombre, debemos desactivar la alteración de nombres del
compilador de Rust. Esto es `unsafe` porque puede haber colisiones de nombres
entre bibliotecas sin la alteración integrada, así que es nuestra
responsabilidad asegurarnos de que el nombre que elegimos es seguro de exportar
sin alteración.

En el siguiente ejemplo, hacemos que la función `call_from_c` sea accesible desde
código C, después de compilarla como biblioteca compartida y enlazarla desde C:

```
#[unsafe(no_mangle)]
pub extern "C" fn call_from_c() {
    println!("Just called a Rust function from C!");
}
```

Este uso de `extern` requiere `unsafe` solo en el atributo, no en el bloque
`extern`.

### Acceder a una variable estática mutable o modificarla {#accessing-or-modifying-a-mutable-static-variable}

En este libro todavía no hemos hablado de las variables globales, que Rust
admite pero que pueden ser problemáticas con las reglas de propiedad de Rust. Si
dos hilos acceden a la misma variable global mutable, se puede producir una
carrera de datos.

En Rust, las variables globales se llaman variables _estáticas_. El listado
20-10 muestra un ejemplo de declaración y uso de una variable estática con un
slice de cadena como valor.

<Listing number="20-10" file-name="src/main.rs" caption="Definir y usar una variable estática inmutable">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-10/src/main.rs}}
```

</Listing>

Las variables estáticas son similares a las constantes, que vimos en la sección
[«Declaración de constantes»][constants]<!-- ignore --> del capítulo 3. Por
convención, los nombres de las variables estáticas se escriben en
`SCREAMING_SNAKE_CASE`. Las variables estáticas solo pueden almacenar referencias
con el tiempo de vida `'static`, lo que significa que el compilador de Rust
puede deducir el tiempo de vida y no es necesario anotarlo explícitamente.
Acceder a una variable estática inmutable es seguro.

Una diferencia sutil entre las constantes y las variables estáticas inmutables es
que los valores de una variable estática tienen una dirección fija en memoria.
Usar el valor siempre accederá a los mismos datos. Las constantes, en cambio,
pueden duplicar sus datos cada vez que se usan. Otra diferencia es que las
variables estáticas pueden ser mutables. Acceder a una variable estática mutable
y modificarla es `unsafe`. El listado 20-11 muestra cómo declarar, acceder y
modificar una variable estática mutable llamada `COUNTER`.

<Listing number="20-11" file-name="src/main.rs" caption="Leer o escribir en una variable estática mutable es `unsafe`.">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-11/src/main.rs}}
```

</Listing>

Como con las variables normales, especificamos la mutabilidad con la palabra
clave `mut`. Cualquier código que lea o escriba en `COUNTER` debe estar dentro
de un bloque `unsafe`. El código del listado 20-11 compila e imprime
`COUNTER: 3` como cabría esperar, porque el programa es de un solo hilo. Que
varios hilos accedan a `COUNTER` probablemente daría lugar a carreras de datos,
así que es comportamiento indefinido. Por lo tanto, debemos marcar toda la
función como `unsafe` y documentar la limitación de seguridad para que cualquiera
que llame a la función sepa qué puede y qué no puede hacer de forma segura.

Siempre que escribimos una función `unsafe`, es idiomático escribir un
comentario que empiece por `SAFETY` y explique qué debe hacer quien llama para
invocar la función de forma segura. Del mismo modo, siempre que realizamos una
operación `unsafe`, es idiomático escribir un comentario que empiece por `SAFETY`
para explicar cómo se respetan las reglas de seguridad.

Además, el compilador rechazará de forma predeterminada cualquier intento de
crear referencias a una variable estática mutable mediante un *lint* (aviso de
análisis estático). Debes renunciar explícitamente a las protecciones de ese
*lint* añadiendo la anotación `#[allow(static_mut_refs)]`, o acceder a la
variable estática mutable a través de un puntero crudo creado con uno de los
operadores de préstamo crudo. Esto incluye los casos en los que la referencia se
crea de forma implícita, como cuando se usa en el `println!` de este listado de
código. Exigir que las referencias a variables estáticas mutables se creen
mediante punteros crudos ayuda a que los requisitos de seguridad para usarlas
sean más evidentes.

Con datos mutables accesibles globalmente, es difícil garantizar que no haya
carreras de datos, y por eso Rust considera que las variables estáticas mutables
son `unsafe`. Cuando sea posible, es preferible usar las técnicas de concurrencia
y los punteros inteligentes seguros entre hilos que vimos en el capítulo 16,
para que el compilador compruebe que el acceso a los datos desde distintos hilos
se realiza de forma segura.

### Implementar un trait `unsafe` {#implementing-an-unsafe-trait}

Podemos usar `unsafe` para implementar un trait `unsafe`. Un trait es `unsafe`
cuando al menos uno de sus métodos tiene algún invariante que el compilador no
puede verificar. Declaramos que un trait es `unsafe` añadiendo la palabra clave
`unsafe` antes de `trait` y marcando también como `unsafe` la implementación del
trait, como muestra el listado 20-12.

<Listing number="20-12" caption="Definir e implementar un trait `unsafe`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-12/src/main.rs:here}}
```

</Listing>

Al usar `unsafe impl`, prometemos que mantendremos los invariantes que el
compilador no puede verificar.

Como ejemplo, recuerda los traits marcadores `Send` y `Sync` que vimos en la
sección [«Concurrencia extensible con `Send` y `Sync`»][send-and-sync]<!-- ignore -->
del capítulo 16: el compilador implementa estos traits automáticamente si
nuestros tipos están compuestos enteramente por otros tipos que implementan
`Send` y `Sync`. Si implementamos un tipo que contiene un tipo que no implementa
`Send` o `Sync`, como los punteros crudos, y queremos marcar ese tipo como
`Send` o `Sync`, debemos usar `unsafe`. Rust no puede verificar que nuestro tipo
ofrezca las garantías necesarias para enviarlo de forma segura entre hilos o
acceder a él desde varios hilos; por lo tanto, debemos hacer esas comprobaciones
manualmente e indicarlo con `unsafe`.

### Acceder a los campos de una unión {#accessing-fields-of-a-union}

La última acción que solo funciona con `unsafe` es acceder a los campos de una
unión. Una *unión* es similar a una `struct`, pero en una instancia concreta
solo se usa un campo declarado a la vez. Las uniones se usan principalmente para
interactuar con uniones de código C. Acceder a los campos de una unión es
`unsafe` porque Rust no puede garantizar el tipo de los datos que se almacenan
actualmente en la instancia de la unión. Puedes obtener más información sobre
las uniones en [la referencia de Rust][unions].

### Usar Miri para comprobar código `unsafe` {#using-miri-to-check-unsafe-code}

Cuando escribes código `unsafe`, puede que quieras comprobar que lo que has
escrito es realmente seguro y correcto. Una de las mejores formas de hacerlo es
usar Miri, una herramienta oficial de Rust para detectar comportamiento
indefinido. Mientras que el *borrow checker* es una herramienta _estática_ que
trabaja en tiempo de compilación, Miri es una herramienta _dinámica_ que trabaja
en tiempo de ejecución. Comprueba tu código ejecutando tu programa, o su
conjunto de pruebas, y detectando cuándo infringes las reglas que conoce sobre
cómo debería funcionar Rust.

Usar Miri requiere una compilación *nightly* de Rust (de la que hablamos con más
detalle en el [Apéndice G: Cómo se crea Rust y el «Rust
nightly»][nightly]<!-- ignore -->). Puedes instalar tanto una versión *nightly*
de Rust como la herramienta Miri escribiendo
`rustup +nightly component add miri`. Esto no cambia la versión de Rust que usa
tu proyecto; solo añade la herramienta a tu sistema para que puedas usarla
cuando quieras. Puedes ejecutar Miri en un proyecto escribiendo
`cargo +nightly miri run` o `cargo +nightly miri test`.

Para ver un ejemplo de lo útil que puede ser, considera qué ocurre cuando la
ejecutamos sobre el listado 20-7.

```console
{{#include ../listings/ch20-advanced-features/listing-20-07/output.txt}}
```

Miri nos advierte correctamente de que estamos convirtiendo un entero en un
puntero, lo que podría ser un problema, pero Miri no puede determinar si existe
un problema porque no sabe cómo se originó el puntero. Después, Miri devuelve un
error allí donde el listado 20-7 tiene comportamiento indefinido porque tenemos
un puntero colgante. Gracias a Miri, ahora sabemos que hay riesgo de
comportamiento indefinido y podemos pensar en cómo hacer que el código sea
seguro. En algunos casos, Miri incluso puede hacer recomendaciones sobre cómo
corregir errores.

Miri no detecta todo lo que puedes hacer mal al escribir código `unsafe`. Miri
es una herramienta de análisis dinámico, así que solo detecta problemas en el
código que realmente se ejecuta. Eso significa que tendrás que usarla junto con
buenas técnicas de prueba para aumentar tu confianza en el código `unsafe` que
has escrito. Miri tampoco cubre todas las formas posibles en que tu código puede
ser poco sólido.

Dicho de otro modo: si Miri _sí_ detecta un problema, sabes que hay un error,
pero que Miri _no_ lo detecte no significa que no haya un problema. Aun así,
puede detectar muchas cosas. ¡Prueba a ejecutarla sobre los demás ejemplos de
código `unsafe` de este capítulo y mira qué dice!

Puedes obtener más información sobre Miri en [su repositorio de
GitHub][miri].

<!-- Old headings. Do not remove or links may break. -->

<a id="when-to-use-unsafe-code"></a>

### Usar código `unsafe` correctamente {#using-unsafe-code-correctly}

Usar `unsafe` para ejercer uno de los cinco superpoderes que acabamos de
comentar no está mal ni se considera mal visto; sin embargo, es más difícil
hacer que el código `unsafe` sea correcto, porque el compilador no puede ayudar
a mantener la seguridad de memoria. Cuando tengas una razón para usar código
`unsafe`, puedes hacerlo, y contar con la anotación explícita `unsafe` facilita
localizar el origen de los problemas cuando aparecen. Siempre que escribas
código `unsafe`, puedes usar Miri para tener más confianza en que el código que
has escrito respeta las reglas de Rust.

Para una exploración mucho más profunda de cómo trabajar de forma eficaz con
Rust `unsafe`, lee la guía oficial de Rust sobre `unsafe`, [«The
Rustonomicon»][nomicon].

[dangling-references]: ch04-02-references-and-borrowing.html#dangling-references
[ABI]: ../reference/items/external-blocks.html#abi
[constants]: ch03-01-variables-and-mutability.html#declaring-constants
[send-and-sync]: ch16-04-extensible-concurrency-sync-and-send.html
[the-slice-type]: ch04-03-slices.html#the-slice-type
[unions]: ../reference/items/unions.html
[miri]: https://github.com/rust-lang/miri
[editions]: appendix-05-editions.html
[nightly]: appendix-07-nightly-rust.html
[nomicon]: https://doc.rust-lang.org/nomicon/
