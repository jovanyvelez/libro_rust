<!-- Old headings. Do not remove or links may break. -->

<a id="using-message-passing-to-transfer-data-between-threads"></a>

## Transferir datos entre hilos con paso de mensajes {#transfer-data-between-threads-with-message-passing}

Un enfoque cada vez más popular para garantizar una concurrencia segura es el
paso de mensajes, en el que los hilos o actores se comunican enviándose
mensajes que contienen datos. Esta idea se resume en un eslogan de [la
documentación del lenguaje Go](https://golang.org/doc/effective_go.html#concurrency):
«No te comuniques compartiendo memoria; en cambio, comparte memoria
comunicándote».

Para lograr la concurrencia mediante el paso de mensajes, la biblioteca estándar
de Rust proporciona una implementación de canales. Un _canal_ es un concepto
general de programación mediante el cual se envían datos de un hilo a otro.

Puedes imaginar un canal en programación como un canal de agua de dirección
única, por ejemplo un arroyo o un río. Si pones algo como un patito de goma en
un río, viajará aguas abajo hasta el final del cauce.

Un canal tiene dos mitades: un transmisor y un receptor. La mitad del
transmisor es el lugar aguas arriba donde pones el patito de goma en el río, y
la mitad del receptor es donde el patito de goma acaba aguas abajo. Una parte
de tu código llama a métodos del transmisor con los datos que quieres enviar, y
otra parte comprueba si llegan mensajes al extremo de recepción. Se dice que un
canal está _cerrado_ si se libera la mitad del transmisor o la del receptor.

Aquí vamos a construir paso a paso un programa que tiene un hilo para generar
valores y enviarlos por un canal, y otro hilo que recibirá los valores y los
imprimirá. Enviaremos valores simples entre hilos usando un canal para ilustrar
esta funcionalidad. Una vez que estés familiarizado con la técnica, podrás usar
canales para cualquier grupo de hilos que necesite comunicarse entre sí,
como un sistema de chat o un sistema en el que muchos hilos realizan partes de
un cálculo y envían esas partes a un hilo que agrega los resultados.

Primero, en el listado 16-6, crearemos un canal, pero no haremos nada con él.
Ten en cuenta que esto aún no compilará porque Rust no puede saber qué tipo de
valores queremos enviar por el canal.

<Listing number="16-6" file-name="src/main.rs" caption="Crear un canal y asignar sus dos mitades a `tx` y `rx`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-06/src/main.rs}}
```

</Listing>

Creamos un canal nuevo con la función `mpsc::channel`; `mpsc` es el acrónimo de
_multiple producer, single consumer_ (varios productores, un solo consumidor).
En resumen, la biblioteca estándar de Rust implementa los canales de tal manera
que un canal puede tener varios extremos de _envío_ que producen valores, pero
solo un extremo de _recepción_ que consume esos valores. Imagina varios arroyos
que fluyen juntos hacia un gran río: todo lo que se envíe por cualquiera de los
arroyos acabará en un solo río al final. Por ahora empezaremos con un solo
productor, pero añadiremos varios productores cuando consigamos que este ejemplo
funcione.

La función `mpsc::channel` devuelve una tupla cuyo primer elemento es el extremo
de envío —el transmisor— y cuyo segundo elemento es el extremo de recepción —el
receptor—. Las abreviaturas `tx` y `rx` se usan tradicionalmente en muchos
ámbitos para _transmisor_ y _receptor_, respectivamente, así que nombramos
nuestras variables de ese modo para indicar cada extremo. Estamos usando una
sentencia `let` con un patrón que desestructura la tupla; hablaremos del uso
de patrones en sentencias `let` y de la desestructuración en el capítulo 19.
Por ahora, ten en cuenta que usar una sentencia `let` de esta manera es un
enfoque cómodo para extraer las partes de la tupla devuelta por `mpsc::channel`.

Movamos el extremo de envío a un hilo generado y hagamos que envíe una
cadena para que el hilo generado se comunique con el hilo principal, como se
muestra en el listado 16-7. Esto es como poner un patito de goma en un río
aguas arriba o enviar un mensaje de chat de un hilo a otro.

<Listing number="16-7" file-name="src/main.rs" caption='Mover `tx` a un hilo generado y enviar `"hi"`'>

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-07/src/main.rs}}
```

</Listing>

De nuevo, usamos `thread::spawn` para crear un hilo nuevo y después usamos
`move` para mover `tx` a la clausura, de modo que el hilo generado sea el
propietario de `tx`. El hilo generado necesita ser el propietario del
transmisor para poder enviar mensajes por el canal.

El transmisor tiene un método `send` que recibe el valor que queremos enviar. El
método `send` devuelve un tipo `Result<T, E>`, así que si el receptor ya se ha
liberado y no hay ningún lugar al que enviar un valor, la operación de envío
devolverá un error. En este ejemplo, llamamos a `unwrap` para provocar un panic
en caso de error. Pero en una aplicación real, lo trataríamos como corresponde:
vuelve al capítulo 9 para repasar las estrategias adecuadas de manejo de
errores.

En el listado 16-8, obtendremos el valor del receptor en el hilo principal. Esto
es como recuperar el patito de goma del agua al final del río o recibir un
mensaje de chat.

<Listing number="16-8" file-name="src/main.rs" caption='Recibir el valor `"hi"` en el hilo principal e imprimirlo'>

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-08/src/main.rs}}
```

</Listing>

El receptor tiene dos métodos útiles: `recv` y `try_recv`. Usamos `recv`,
abreviatura de _receive_, que bloqueará la ejecución del hilo principal y
esperará hasta que se envíe un valor por el canal. Una vez enviado un valor,
`recv` lo devolverá en un `Result<T, E>`. Cuando el transmisor se cierre, `recv`
devolverá un error para indicar que no llegarán más valores.

El método `try_recv` no bloquea, sino que devuelve un `Result<T, E>` de
inmediato: un valor `Ok` que contiene un mensaje si hay alguno disponible y un
valor `Err` si esta vez no hay mensajes. Usar `try_recv` es útil si este hilo
tiene otro trabajo que hacer mientras espera mensajes: podríamos escribir un
bucle que llame a `try_recv` cada cierto tiempo, gestione un mensaje si hay
alguno disponible y, de lo contrario, haga otro trabajo durante un rato antes de
volver a comprobar.

Hemos usado `recv` en este ejemplo por simplicidad; no tenemos ningún otro
trabajo que el hilo principal pueda hacer aparte de esperar mensajes, así que
bloquear el hilo principal es apropiado.

Cuando ejecutemos el código del listado 16-8, veremos el valor impreso desde el
hilo principal:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
```

¡Perfecto!

<!-- Old headings. Do not remove or links may break. -->

<a id="channels-and-ownership-transference"></a>

### Transferencia de la propiedad a través de canales {#transferring-ownership-through-channels}

Las reglas de propiedad desempeñan un papel vital en el envío de mensajes,
porque te ayudan a escribir código concurrente seguro. Prevenir errores en la
programación concurrente es la ventaja de pensar en la propiedad a lo largo de
tus programas Rust. Hagamos un experimento para mostrar cómo los canales y la
propiedad trabajan juntos para prevenir problemas: intentaremos usar un valor
`val` en el hilo generado _después_ de haberlo enviado por el canal. Intenta
compilar el código del listado 16-9 para ver por qué no se permite este código.

<Listing number="16-9" file-name="src/main.rs" caption="Intentar usar `val` después de haberlo enviado por el canal">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-09/src/main.rs}}
```

</Listing>

Aquí intentamos imprimir `val` después de haberlo enviado por el canal mediante
`tx.send`. Permitirlo sería una mala idea: una vez que el valor se ha enviado a
otro hilo, ese hilo podría modificarlo o liberarlo antes de que intentemos usar
el valor de nuevo. Es posible que las modificaciones del otro hilo causen
errores o resultados inesperados debido a datos inconsistentes o inexistentes.
Sin embargo, Rust nos da un error si intentamos compilar el código del listado
16-9:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-09/output.txt}}
```

Nuestro fallo de concurrencia ha provocado un error en tiempo de compilación.
La función `send` toma la propiedad de su parámetro y, cuando el valor se mueve,
el receptor toma la propiedad de él. Esto nos impide usar el valor de nuevo
accidentalmente después de enviarlo; el sistema de propiedad comprueba que todo
esté bien.

<!-- Old headings. Do not remove or links may break. -->

<a id="sending-multiple-values-and-seeing-the-receiver-waiting"></a>

### Envío de varios valores {#sending-multiple-values}

El código del listado 16-8 se compiló y se ejecutó, pero no nos mostraba
claramente que dos hilos separados estuvieran comunicándose a través del canal.

En el listado 16-10, hemos hecho algunas modificaciones que demostrarán que el
código del listado 16-8 se ejecuta de forma concurrente: ahora el hilo generado
enviará varios mensajes y hará una pausa de un segundo entre cada mensaje.

<Listing number="16-10" file-name="src/main.rs" caption="Enviar varios mensajes y hacer una pausa entre cada uno">

```rust,noplayground
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-10/src/main.rs}}
```

</Listing>

Esta vez, el hilo generado tiene un vector de cadenas que queremos enviar al
hilo principal. Iteramos sobre ellas, enviamos cada una individualmente y
hacemos una pausa entre cada una llamando a la función `thread::sleep` con un
valor `Duration` de un segundo.

En el hilo principal, ya no llamamos explícitamente a la función `recv`: en su
lugar, tratamos `rx` como un iterador. Por cada valor recibido, lo imprimimos.
Cuando el canal se cierre, la iteración terminará.

Al ejecutar el código del listado 16-10, deberías ver la siguiente salida con
una pausa de un segundo entre cada línea:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
Got: from
Got: the
Got: thread
```

Como no tenemos ningún código que haga pausas o retrasos en el bucle `for` del
hilo principal, podemos deducir que el hilo principal está esperando recibir
valores del hilo generado.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-multiple-producers-by-cloning-the-transmitter"></a>

### Creación de varios productores {#creating-multiple-producers}

Antes mencionamos que `mpsc` era un acrónimo de _multiple producer, single
consumer_. Aprovechemos `mpsc` y ampliemos el código del listado 16-10
para crear varios hilos que envíen valores al mismo receptor. Podemos hacerlo
clonando el transmisor, como se muestra en el listado 16-11.

<Listing number="16-11" file-name="src/main.rs" caption="Enviar varios mensajes desde varios productores">

```rust,noplayground
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-11/src/main.rs:here}}
```

</Listing>

Esta vez, antes de crear el primer hilo generado, llamamos a `clone` sobre el
transmisor. Esto nos dará un transmisor nuevo que podemos pasar al primer hilo
generado. Pasamos el transmisor original a un segundo hilo generado. Esto nos
da dos hilos, cada uno enviando mensajes distintos al único receptor.

Cuando ejecutes el código, tu salida debería parecerse a esta:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
Got: more
Got: from
Got: messages
Got: for
Got: the
Got: thread
Got: you
```

Es posible que veas los valores en otro orden, según tu sistema. Esto es lo que
hace que la concurrencia sea interesante y, a la vez, difícil. Si experimentas
con `thread::sleep` y le das valores distintos en los diferentes hilos, cada
ejecución será más no determinista y producirá una salida distinta cada vez.

Ahora que hemos visto cómo funcionan los canales, veamos otro método de
concurrencia.
