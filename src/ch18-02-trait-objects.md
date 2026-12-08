<!-- Old headings. Do not remove or links may break. -->

<a id="using-trait-objects-that-allow-for-values-of-different-types"></a>

## Usar objetos trait para abstraer el comportamiento compartido {#using-trait-objects-to-abstract-over-shared-behavior}

En el capítulo 8 mencionamos que una limitación de los vectores es que solo
pueden almacenar elementos de un mismo tipo. Creamos una solución alternativa en
el listado 8-9, donde definimos una enumeración `SpreadsheetCell` con variantes
para contener enteros, números de coma flotante y texto. Esto nos permitía
almacenar distintos tipos de datos en cada celda y, aun así, tener un vector que
representara una fila de celdas. Es una solución perfectamente válida cuando
nuestros elementos intercambiables son un conjunto fijo de tipos que conocemos
cuando se compila el código.

Sin embargo, a veces queremos que quien use nuestra biblioteca pueda ampliar el
conjunto de tipos válidos en una situación concreta. Para mostrar cómo podríamos
lograrlo, crearemos una herramienta de ejemplo con una interfaz gráfica de
usuario (GUI) que recorre una lista de elementos y llama a un método `draw` en
cada uno para dibujarlo en la pantalla, una técnica habitual en las herramientas
con GUI. Crearemos un crate de biblioteca llamado `gui` que contenga la
estructura de una biblioteca de GUI. Este crate podría incluir algunos tipos
para que la gente los use, como `Button` o `TextField`. Además, quienes usen
`gui` querrán crear sus propios tipos que se puedan dibujar: por ejemplo, un
programador podría añadir un `Image` y otro podría añadir un `SelectBox`.

Cuando escribimos la biblioteca, no podemos conocer ni definir todos los tipos
que otros programadores podrían querer crear. Pero sí sabemos que `gui` necesita
hacer un seguimiento de muchos valores de distintos tipos y llamar a un método
`draw` en cada uno de esos valores con tipos diferentes. No necesita saber
exactamente qué ocurrirá cuando llamemos al método `draw`, solo que el valor
tendrá ese método disponible para que lo llamemos.

Para hacer esto en un lenguaje con herencia, podríamos definir una clase
llamada `Component` que tenga un método llamado `draw`. Las demás clases, como
`Button`, `Image` y `SelectBox`, heredarían de `Component` y, por lo tanto,
heredarían el método `draw`. Cada una podría sobrescribir el método `draw` para
definir su comportamiento personalizado, pero la biblioteca podría tratar todos
los tipos como si fueran instancias de `Component` y llamar a `draw` en ellos.
Pero como Rust no tiene herencia, necesitamos otra forma de estructurar la
biblioteca `gui` que permita a quienes la usen crear nuevos tipos compatibles
con ella.

### Definir un trait para el comportamiento común {#defining-a-trait-for-common-behavior}

Para implementar el comportamiento que queremos que tenga `gui`, definiremos un
trait llamado `Draw` que tendrá un método llamado `draw`. Después, podemos
definir un vector que acepte un objeto trait. Un _objeto trait_ (*trait object*)
apunta tanto a una instancia de un tipo que implementa el trait que hemos
especificado como a una tabla que se usa para buscar los métodos del trait en
ese tipo en tiempo de ejecución. Creamos un objeto trait especificando algún
tipo de puntero, como una referencia o un puntero inteligente `Box<T>`, luego la
palabra clave `dyn` y, a continuación, el trait correspondiente. (Hablaremos de
por qué los objetos trait deben usar un puntero en [«Tipos de tamaño dinámico y
el trait `Sized`»][dynamically-sized]<!-- ignore --> del capítulo 20.) Podemos
usar objetos trait en lugar de un tipo genérico o concreto. Siempre que usemos
un objeto trait, el sistema de tipos de Rust garantizará en tiempo de
compilación que cualquier valor usado en ese contexto implemente el trait del
objeto trait. En consecuencia, no necesitamos conocer todos los tipos posibles
en tiempo de compilación.

Hemos mencionado que, en Rust, evitamos llamar «objetos» a las estructuras y
enumeraciones para distinguirlas de los objetos de otros lenguajes. En una
estructura o enumeración, los datos de los campos y el comportamiento de los
bloques `impl` están separados, mientras que en otros lenguajes los datos y el
comportamiento combinados en un solo concepto suelen etiquetarse como objeto.
Los objetos trait se diferencian de los objetos de otros lenguajes en que no
podemos añadir datos a un objeto trait. Los objetos trait no son tan útiles en
general como los objetos de otros lenguajes: su propósito específico es permitir
la abstracción sobre un comportamiento común.

El listado 18-3 muestra cómo definir un trait llamado `Draw` con un método
llamado `draw`.

<Listing number="18-3" file-name="src/lib.rs" caption="Definición del trait `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-03/src/lib.rs}}
```

</Listing>

Esta sintaxis debería resultarte familiar por lo que comentamos sobre cómo
definir traits en el capítulo 10. A continuación aparece una sintaxis nueva: el
listado 18-4 define una estructura llamada `Screen` que contiene un vector
llamado `components`. Este vector es de tipo `Box<dyn Draw>`, que es un objeto
trait; es un sustituto de cualquier tipo dentro de un `Box` que implemente el
trait `Draw`.

<Listing number="18-4" file-name="src/lib.rs" caption="Definición de la estructura `Screen` con un campo `components` que contiene un vector de objetos trait que implementan el trait `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-04/src/lib.rs:here}}
```

</Listing>

En la estructura `Screen` definiremos un método llamado `run` que llamará al
método `draw` de cada uno de sus `components`, como se muestra en el listado
18-5.

<Listing number="18-5" file-name="src/lib.rs" caption="Un método `run` en `Screen` que llama al método `draw` de cada componente">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-05/src/lib.rs:here}}
```

</Listing>

Esto funciona de manera distinta a definir una estructura que use un parámetro
de tipo genérico con restricciones de trait. Un parámetro de tipo genérico solo
puede sustituirse por un tipo concreto a la vez, mientras que los objetos trait
permiten que varios tipos concretos ocupen el lugar del objeto trait en tiempo
de ejecución. Por ejemplo, podríamos haber definido la estructura `Screen` con
un tipo genérico y una restricción de trait, como en el listado 18-6.

<Listing number="18-6" file-name="src/lib.rs" caption="Una implementación alternativa de la estructura `Screen` y su método `run` con genéricos y restricciones de trait">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-06/src/lib.rs:here}}
```

</Listing>

Esto nos restringe a una instancia de `Screen` que tenga una lista de
componentes todos del tipo `Button` o todos del tipo `TextField`. Si solo vas a
tener colecciones homogéneas, es preferible usar genéricos y restricciones de
trait, porque las definiciones se monomorfizarán en tiempo de compilación para
usar los tipos concretos.

Por otro lado, con el método que usa objetos trait, una instancia de `Screen`
puede contener un `Vec<T>` que incluya tanto un `Box<Button>` como un
`Box<TextField>`. Veamos cómo funciona y después hablaremos de las implicaciones
para el rendimiento en tiempo de ejecución.

### Implementar el trait {#implementing-the-trait}

Ahora añadiremos algunos tipos que implementan el trait `Draw`. Proporcionaremos
el tipo `Button`. De nuevo, implementar una biblioteca de GUI de verdad queda
fuera del alcance de este libro, así que el método `draw` no tendrá ninguna
implementación útil en su cuerpo. Para imaginar cómo podría ser la
implementación, una estructura `Button` podría tener campos para `width`,
`height` y `label`, como se muestra en el listado 18-7.

<Listing number="18-7" file-name="src/lib.rs" caption="Una estructura `Button` que implementa el trait `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-07/src/lib.rs:here}}
```

</Listing>

Los campos `width`, `height` y `label` de `Button` serán distintos de los campos
de otros componentes; por ejemplo, un tipo `TextField` podría tener esos mismos
campos y además un campo `placeholder`. Cada uno de los tipos que queremos
dibujar en la pantalla implementará el trait `Draw`, pero usará código distinto
en el método `draw` para definir cómo dibujar ese tipo concreto, como hace aquí
`Button` (sin el código real de la GUI, como hemos mencionado). El tipo
`Button`, por ejemplo, podría tener un bloque `impl` adicional con métodos
relacionados con lo que ocurre cuando un usuario hace clic en el botón. Este
tipo de métodos no se aplicará a tipos como `TextField`.

Si alguien que usa nuestra biblioteca decide implementar una estructura
`SelectBox` con campos `width`, `height` y `options`, también implementará el
trait `Draw` en el tipo `SelectBox`, como se muestra en el listado 18-8.

<Listing number="18-8" file-name="src/main.rs" caption="Otro crate que usa `gui` e implementa el trait `Draw` en una estructura `SelectBox`">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-08/src/main.rs:here}}
```

</Listing>

Quien use nuestra biblioteca ya puede escribir su función `main` para crear una
instancia de `Screen`. A esa instancia de `Screen` puede añadirle un `SelectBox`
y un `Button` colocando cada uno en un `Box<T>` para convertirlo en un objeto
trait. Después puede llamar al método `run` de la instancia de `Screen`, que
llamará a `draw` en cada uno de los componentes. El listado 18-9 muestra esta
implementación.

<Listing number="18-9" file-name="src/main.rs" caption="Usar objetos trait para almacenar valores de distintos tipos que implementan el mismo trait">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-09/src/main.rs:here}}
```

</Listing>

Cuando escribimos la biblioteca, no sabíamos que alguien podría añadir el tipo
`SelectBox`, pero nuestra implementación de `Screen` pudo operar sobre el nuevo
tipo y dibujarlo porque `SelectBox` implementa el trait `Draw`, lo que significa
que implementa el método `draw`.

Este concepto —preocuparse solo por los mensajes a los que responde un valor, y
no por el tipo concreto del valor— es similar al concepto de _duck typing_
(tipado pato) en los lenguajes de tipado dinámico: si camina como un pato y
grazna como un pato, ¡entonces tiene que ser un pato! En la implementación de
`run` en `Screen` del listado 18-5, `run` no necesita saber cuál es el tipo
concreto de cada componente. No comprueba si un componente es una instancia de
`Button` o de `SelectBox`; simplemente llama al método `draw` del componente. Al
especificar `Box<dyn Draw>` como el tipo de los valores del vector `components`,
hemos definido `Screen` para que necesite valores sobre los que podamos llamar
al método `draw`.

La ventaja de usar objetos trait y el sistema de tipos de Rust para escribir
código similar al que usa _duck typing_ es que nunca tenemos que comprobar en
tiempo de ejecución si un valor implementa un método concreto ni preocuparnos
por obtener errores si un valor no implementa un método pero lo llamamos de
todos modos. Rust no compilará nuestro código si los valores no implementan los
traits que necesitan los objetos trait.

Por ejemplo, el listado 18-10 muestra qué ocurre si intentamos crear un
`Screen` con un `String` como componente.

<Listing number="18-10" file-name="src/main.rs" caption="Intentar usar un tipo que no implementa el trait del objeto trait">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-10/src/main.rs}}
```

</Listing>

Obtendremos este error porque `String` no implementa el trait `Draw`:

```console
{{#include ../listings/ch18-oop/listing-18-10/output.txt}}
```

Este error nos indica que o bien estamos pasando a `Screen` algo que no
pretendíamos pasar y deberíamos pasar un tipo distinto, o bien deberíamos
implementar `Draw` en `String` para que `Screen` pueda llamar a `draw` en él.

<!-- Old headings. Do not remove or links may break. -->

<a id="trait-objects-perform-dynamic-dispatch"></a>

### Realizar despacho dinámico {#performing-dynamic-dispatch}

Recuerda que en [«Rendimiento del código que usa
genéricos»][performance-of-code-using-generics]<!-- ignore --> del capítulo 10
analizamos el proceso de monomorfización que el compilador aplica a los
genéricos: el compilador genera implementaciones no genéricas de funciones y
métodos para cada tipo concreto que usamos en lugar de un parámetro de tipo
genérico. El código resultante de la monomorfización realiza _despacho
estático_, que es cuando el compilador sabe qué método estás llamando en tiempo
de compilación. Esto se opone al _despacho dinámico_, que es cuando el
compilador no puede saber en tiempo de compilación qué método estás llamando. En
los casos de despacho dinámico, el compilador emite código que en tiempo de
ejecución sabrá qué método llamar.

Cuando usamos objetos trait, Rust debe usar despacho dinámico. El compilador no
conoce todos los tipos que podrían usarse con el código que emplea objetos
trait, así que no sabe qué método implementado en qué tipo debe llamar. En su
lugar, en tiempo de ejecución, Rust usa los punteros dentro del objeto trait para
saber qué método llamar. Esta búsqueda conlleva un coste en tiempo de ejecución
que no se produce con el despacho estático. El despacho dinámico también impide
que el compilador elija insertar en línea el código de un método, lo que a su
vez impide algunas optimizaciones. Además, Rust tiene algunas reglas sobre dónde
se puede y dónde no se puede usar el despacho dinámico, denominadas
_compatibilidad con `dyn`_. Esas reglas quedan fuera del alcance de este
análisis, pero puedes leer más sobre ellas
[en la referencia][dyn-compatibility]<!-- ignore -->. Sin embargo, el código que
escribimos en el listado 18-5 sí obtuvo flexibilidad adicional y nos permitió
admitir el código del listado 18-9, así que es un compromiso que conviene
considerar.

[performance-of-code-using-generics]: ch10-01-syntax.html#performance-of-code-using-generics
[dynamically-sized]: ch20-03-advanced-types.html#dynamically-sized-types-and-the-sized-trait
[dyn-compatibility]: https://doc.rust-lang.org/reference/items/traits.html#dyn-compatibility
