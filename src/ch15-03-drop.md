## Ejecutar código al limpiar con el trait `Drop` {#running-code-on-cleanup-with-the-drop-trait}

El segundo trait importante para el patrón de puntero inteligente es `Drop`, que
te permite personalizar lo que ocurre cuando un valor está a punto de salir del
ámbito. Puedes proporcionar una implementación del trait `Drop` para cualquier
tipo, y ese código puede usarse para liberar recursos como archivos o conexiones
de red.

Presentamos `Drop` en el contexto de los punteros inteligentes porque la
funcionalidad del trait `Drop` se usa casi siempre al implementar un puntero
inteligente. Por ejemplo, cuando se libera un `Box<T>`, se devuelve al asignador
el espacio del montículo al que apunta la caja.

En algunos lenguajes, para ciertos tipos, quien programa debe llamar a código que
libere memoria o recursos cada vez que termina de usar una instancia de esos
tipos. Algunos ejemplos son los manejadores de archivo, los sockets y los
bloqueos. Si quien programa lo olvida, el sistema podría sobrecargarse y fallar.
En Rust, puedes especificar que se ejecute un fragmento de código concreto cada
vez que un valor salga del ámbito, y el compilador insertará ese código
automáticamente. Como resultado, no tienes que preocuparte por colocar código de
limpieza en cada lugar del programa donde se termina de usar una instancia de un
tipo determinado: ¡y aun así no se producirán fugas de recursos!

Al implementar el trait `Drop`, especificas el código que se ejecutará cuando un
valor salga del ámbito. El trait `Drop` requiere que implementes un método
llamado `drop` que recibe una referencia mutable a `self`. Para ver cuándo llama
Rust a `drop`, por ahora implementemos `drop` con sentencias `println!`.

El listado 15-14 muestra una estructura `CustomSmartPointer` cuya única
funcionalidad personalizada es que imprimirá `Dropping CustomSmartPointer!`
cuando la instancia salga del ámbito, para mostrar cuándo ejecuta Rust el método
`drop`.

<Listing number="15-14" file-name="src/main.rs" caption="Una estructura `CustomSmartPointer` que implementa el trait `Drop` donde colocaríamos nuestro código de limpieza">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-14/src/main.rs}}
```

</Listing>

El trait `Drop` está incluido en el prelude, así que no necesitamos traerlo al
ámbito. Implementamos el trait `Drop` en `CustomSmartPointer` y proporcionamos
una implementación del método `drop` que llama a `println!`. El cuerpo del
método `drop` es donde colocarías cualquier lógica que quisieras ejecutar cuando
una instancia de tu tipo salga del ámbito. Aquí imprimimos algo de texto para
demostrar visualmente cuándo llamará Rust a `drop`.

En `main`, creamos dos instancias de `CustomSmartPointer` y después imprimimos
`CustomSmartPointers created`. Al final de `main`, nuestras instancias de
`CustomSmartPointer` saldrán del ámbito y Rust llamará al código que colocamos
en el método `drop`, imprimiendo nuestro mensaje final. Ten en cuenta que no
necesitábamos llamar al método `drop` explícitamente.

Cuando ejecutemos este programa, veremos la siguiente salida:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-14/output.txt}}
```

Rust llamó automáticamente a `drop` por nosotros cuando nuestras instancias
salieron del ámbito, ejecutando el código que especificamos. Las variables se
liberan en el orden inverso a su creación, así que `d` se liberó antes que `c`.
El propósito de este ejemplo es darte una guía visual de cómo funciona el método
`drop`; normalmente especificarías el código de limpieza que tu tipo necesita
ejecutar en lugar de un mensaje impreso.

<!-- Old headings. Do not remove or links may break. -->

<a id="dropping-a-value-early-with-std-mem-drop"></a>

Por desgracia, desactivar la funcionalidad automática de `drop` no es sencillo.
Desactivar `drop` no suele ser necesario; lo fundamental del trait `Drop` es que
se encarga de ello automáticamente. Sin embargo, en ocasiones puedes querer
limpiar un valor antes de tiempo. Un ejemplo es cuando usas punteros inteligentes que
gestionan bloqueos: podrías querer forzar el método `drop` que libera el bloqueo
para que otro código del mismo ámbito pueda adquirir el bloqueo. Rust no te
permite llamar manualmente al método `drop` del trait `Drop`; en su lugar,
tienes que llamar a la función `std::mem::drop` que proporciona la biblioteca
estándar si quieres forzar que un valor se libere antes del final de su ámbito.

Intentar llamar manualmente al método `drop` del trait `Drop` modificando la
función `main` del listado 15-14 no funcionará, como se muestra en el listado
15-15.

<Listing number="15-15" file-name="src/main.rs" caption="Intento de llamar manualmente al método `drop` del trait `Drop` para limpiar antes de tiempo">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-15/src/main.rs:here}}
```

</Listing>

Cuando intentemos compilar este código, obtendremos este error:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-15/output.txt}}
```

Este mensaje de error indica que no se nos permite llamar explícitamente a
`drop`. El mensaje de error usa el término _destructor_, que es el término
general de programación para una función que limpia una instancia. Un
_destructor_ es análogo a un _constructor_, que crea una instancia. La función
`drop` de Rust es un destructor concreto.

Rust no nos permite llamar a `drop` explícitamente, porque Rust seguiría
llamando automáticamente a `drop` sobre el valor al final de `main`. Esto
causaría un error de doble liberación porque Rust estaría intentando limpiar el
mismo valor dos veces.

No podemos desactivar la inserción automática de `drop` cuando un valor sale del
ámbito, ni podemos llamar explícitamente al método `drop`. Así que si
necesitamos forzar que un valor se limpie antes de tiempo, usamos la función
`std::mem::drop`.

La función `std::mem::drop` es distinta del método `drop` del trait `Drop`. La
llamamos pasando como argumento el valor cuya liberación queremos forzar. La
función está en el prelude, así que podemos modificar `main` en el listado 15-15
para llamar a la función `drop`, como se muestra en el listado 15-16.

<Listing number="15-16" file-name="src/main.rs" caption="Llamar a `std::mem::drop` para liberar explícitamente un valor antes de que salga del ámbito">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-16/src/main.rs:here}}
```

</Listing>

Al ejecutar este código se imprimirá lo siguiente:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-16/output.txt}}
```

El texto ``Dropping CustomSmartPointer with data `some data`!`` aparece entre
`CustomSmartPointer created` y `CustomSmartPointer dropped before the end of
main`, lo que muestra que el código del método `drop` se ejecuta para liberar
`c` en ese momento.

Puedes usar el código especificado en una implementación del trait `Drop` de
muchas maneras para que la limpieza sea cómoda y segura: por ejemplo, ¡podrías
usarlo para crear tu propio asignador de memoria! Con el trait `Drop` y el
sistema de propiedad de Rust, no tienes que acordarte de limpiar, porque Rust lo
hace automáticamente.

Tampoco tienes que preocuparte por los problemas que resultan de limpiar por
accidente valores que aún se están usando: el sistema de propiedad que garantiza
que las referencias siempre sean válidas también asegura que se llame a `drop`
solo una vez, cuando el valor ya no se esté usando.

Ahora que hemos examinado `Box<T>` y algunas de las características de los
punteros inteligentes, veamos otros punteros inteligentes definidos en la
biblioteca estándar.
