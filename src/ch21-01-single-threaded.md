## Construir un servidor web de un solo hilo {#building-a-single-threaded-web-server}

Empezaremos haciendo funcionar un servidor web de un solo hilo. Antes de
comenzar, veamos un rápido resumen de los protocolos que intervienen en la
construcción de servidores web. Los detalles de estos protocolos quedan fuera
del alcance de este libro, pero un breve resumen te dará la información que
necesitas.

Los dos protocolos principales de los servidores web son el _Protocolo de
transferencia de hipertexto_ _(HTTP)_ y el _Protocolo de control de transmisión_
_(TCP)_. Ambos son protocolos de _solicitud-respuesta_, lo que significa que un
_cliente_ inicia las solicitudes y un _servidor_ escucha las solicitudes y
proporciona una respuesta al cliente. El contenido de esas solicitudes y
respuestas lo definen los propios protocolos.

TCP es el protocolo de nivel inferior que describe los detalles de cómo llega la
información de un servidor a otro, pero no especifica cuál es esa información.
HTTP se construye sobre TCP definiendo el contenido de las solicitudes y las
respuestas. Técnicamente es posible usar HTTP con otros protocolos, pero en la
gran mayoría de los casos HTTP envía sus datos a través de TCP. Trabajaremos con
los bytes sin procesar de las solicitudes y respuestas TCP y HTTP.

### Escuchar la conexión TCP {#listening-to-the-tcp-connection}

Nuestro servidor web necesita escuchar una conexión TCP, así que esa será la
primera parte en la que trabajaremos. La biblioteca estándar ofrece un módulo
`std::net` que nos permite hacerlo. Creemos un nuevo proyecto de la forma
habitual:

```console
$ cargo new hello
     Created binary (application) `hello` project
$ cd hello
```

Ahora introduce el código del listado 21-1 en _src/main.rs_ para empezar. Este
código escuchará en la dirección local `127.0.0.1:7878` los flujos TCP entrantes.
Cuando reciba un flujo entrante, imprimirá `Connection established!`.

<Listing number="21-1" file-name="src/main.rs" caption="Escuchar flujos entrantes e imprimir un mensaje cuando recibimos un flujo">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-01/src/main.rs}}
```

</Listing>

Con `TcpListener`, podemos escuchar conexiones TCP en la dirección
`127.0.0.1:7878`. En la dirección, la sección anterior a los dos puntos es una
dirección IP que representa tu computadora (es la misma en todas las
computadoras y no representa específicamente la computadora de los autores), y
`7878` es el puerto. Hemos elegido este puerto por dos razones: HTTP no se suele
aceptar en este puerto, así que es poco probable que nuestro servidor entre en
conflicto con otro servidor web que tengas en ejecución en tu máquina, y 7878 es
_rust_ escrito en un teléfono.

La función `bind` en este contexto funciona como la función `new`, ya que
devuelve una nueva instancia de `TcpListener`. La función se llama `bind` porque,
en redes, conectarse a un puerto para escucharlo se conoce como «enlazarse a un
puerto».

La función `bind` devuelve un `Result<T, E>`, lo que indica que el enlace puede
fallar; por ejemplo, si ejecutáramos dos instancias de nuestro programa y, por
tanto, tuviéramos dos programas escuchando en el mismo puerto. Como escribimos un
servidor básico solo con fines de aprendizaje, no nos preocuparemos por manejar
este tipo de errores; en su lugar, usamos `unwrap` para detener el programa si
ocurre algún error.

El método `incoming` de `TcpListener` devuelve un iterador que nos da una
secuencia de flujos (más concretamente, flujos de tipo `TcpStream`). Un único
_flujo_ representa una conexión abierta entre el cliente y el servidor.
_Conexión_ es el nombre del proceso completo de solicitud y respuesta en el que
un cliente se conecta al servidor, el servidor genera una respuesta y el servidor
cierra la conexión. Por lo tanto, leeremos del `TcpStream` para ver qué envió el
cliente y luego escribiremos nuestra respuesta en el flujo para enviar datos de
vuelta al cliente. En conjunto, este bucle `for` procesará cada conexión por
turno y producirá una serie de flujos que deberemos manejar.

Por ahora, nuestro manejo del flujo consiste en llamar a `unwrap` para terminar
el programa si el flujo presenta algún error; si no hay errores, el programa
imprime un mensaje. Añadiremos más funcionalidad para el caso de éxito en el
siguiente listado. La razón por la que podríamos recibir errores del método
`incoming` cuando un cliente se conecta al servidor es que en realidad no
estamos iterando sobre conexiones, sino sobre _intentos de conexión_. La
conexión podría no tener éxito por varios motivos, muchos de ellos específicos
del sistema operativo. Por ejemplo, muchos sistemas operativos tienen un límite
en el número de conexiones abiertas simultáneas que pueden admitir; los nuevos
intentos de conexión que superen ese número producirán un error hasta que se
cierren algunas de las conexiones abiertas.

¡Probemos este código! Ejecuta `cargo run` en la terminal y luego carga
_127.0.0.1:7878_ en un navegador web. El navegador debería mostrar un mensaje de
error como «Connection reset» porque el servidor no está enviando ningún dato por
ahora. Pero, si miras tu terminal, ¡deberías ver varios mensajes que se
imprimieron cuando el navegador se conectó al servidor!

```text
     Running `target/debug/hello`
Connection established!
Connection established!
Connection established!
```

A veces verás varios mensajes impresos para una sola solicitud del navegador;
puede deberse a que el navegador hace una solicitud de la página y también
solicitudes de otros recursos, como el icono _favicon.ico_ que aparece en la
pestaña del navegador.

También podría ser que el navegador intente conectarse al servidor varias veces
porque el servidor no responde con ningún dato. Cuando `stream` sale del ámbito y
se libera al final del bucle, la conexión se cierra como parte de la
implementación de `drop`. A veces los navegadores manejan las conexiones cerradas
reintentando, porque el problema podría ser temporal.

Además, a veces los navegadores abren varias conexiones al servidor sin enviar
ninguna solicitud, de modo que si *luego* envían solicitudes, estas puedan
realizarse más rápido. Cuando esto ocurre, nuestro servidor verá cada conexión,
independientemente de si hay solicitudes en ella. Muchas versiones de navegadores
basados en Chrome hacen esto, por ejemplo; puedes desactivar esa optimización
usando el modo de navegación privada o un navegador diferente.

¡Lo importante es que hemos conseguido un manejador para una conexión TCP!

Recuerda detener el programa pulsando <kbd>ctrl</kbd>-<kbd>C</kbd> cuando
termines de ejecutar una versión concreta del código. Después, reinicia el
programa ejecutando el comando `cargo run` tras cada conjunto de cambios para
asegurarte de que ejecutas el código más reciente.

### Leer la solicitud {#reading-the-request}

¡Implementemos la funcionalidad para leer la solicitud del navegador! Para
separar las responsabilidades de obtener primero una conexión y luego realizar
alguna acción con ella, crearemos una nueva función para procesar las conexiones.
En esta nueva función `handle_connection`, leeremos datos del flujo TCP y los
imprimiremos para ver los datos que envía el navegador. Cambia el código para que
se parezca al listado 21-2.

<Listing number="21-2" file-name="src/main.rs" caption="Leer del `TcpStream` e imprimir los datos">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-02/src/main.rs}}
```

</Listing>

Traemos `std::io::BufReader` y `std::io::prelude` al ámbito para acceder a los
traits y tipos que nos permiten leer y escribir en el flujo. En el bucle `for` de
la función `main`, en lugar de imprimir un mensaje que indique que establecimos
una conexión, ahora llamamos a la nueva función `handle_connection` y le pasamos
`stream`.

En la función `handle_connection`, creamos una nueva instancia de `BufReader` que
envuelve una referencia a `stream`. `BufReader` añade almacenamiento en búfer
gestionando por nosotros las llamadas a los métodos del trait `std::io::Read`.

Creamos una variable llamada `http_request` para recopilar las líneas de la
solicitud que el navegador envía a nuestro servidor. Indicamos que queremos
recopilar esas líneas en un vector añadiendo la anotación de tipo `Vec<_>`.

`BufReader` implementa el trait `std::io::BufRead`, que proporciona el método
`lines`. El método `lines` devuelve un iterador de `Result<String,
std::io::Error>` dividiendo el flujo de datos cada vez que encuentra un byte de
salto de línea. Para obtener cada `String`, aplicamos `map` y `unwrap` a cada
`Result`. El `Result` podría ser un error si los datos no son UTF-8 válido o si
hubo un problema al leer del flujo. De nuevo, un programa de producción debería
manejar estos errores con más elegancia, pero por simplicidad elegimos detener el
programa en el caso de error.

El navegador indica el final de una solicitud HTTP enviando dos caracteres de
salto de línea consecutivos, así que, para obtener una solicitud del flujo,
tomamos líneas hasta llegar a una línea que sea la cadena vacía. Una vez que
hemos recopilado las líneas en el vector, las imprimimos usando el formato
`Debug` legible para poder examinar las instrucciones que el navegador web envía
a nuestro servidor.

¡Probemos este código! Inicia el programa y vuelve a hacer una solicitud en un
navegador web. Ten en cuenta que seguiremos recibiendo una página de error en el
navegador, pero la salida de nuestro programa en la terminal se parecerá ahora a
esta:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-02
cargo run
make a request to 127.0.0.1:7878
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.42s
     Running `target/debug/hello`
Request: [
    "GET / HTTP/1.1",
    "Host: 127.0.0.1:7878",
    "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:99.0) Gecko/20100101 Firefox/99.0",
    "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language: en-US,en;q=0.5",
    "Accept-Encoding: gzip, deflate, br",
    "DNT: 1",
    "Connection: keep-alive",
    "Upgrade-Insecure-Requests: 1",
    "Sec-Fetch-Dest: document",
    "Sec-Fetch-Mode: navigate",
    "Sec-Fetch-Site: none",
    "Sec-Fetch-User: ?1",
    "Cache-Control: max-age=0",
]
```

Según tu navegador, es posible que obtengas una salida algo distinta. Ahora que
imprimimos los datos de la solicitud, podemos ver por qué recibimos varias
conexiones de una sola solicitud del navegador observando la ruta que sigue a
`GET` en la primera línea de la solicitud. Si las conexiones repetidas solicitan
todas _/_, sabemos que el navegador intenta obtener _/_ repetidamente porque no
recibe respuesta de nuestro programa.

Desglosemos estos datos de la solicitud para entender qué le está pidiendo el
navegador a nuestro programa.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-closer-look-at-an-http-request"></a>
<a id="looking-closer-at-an-http-request"></a>

### Un vistazo más de cerca a una solicitud HTTP {#looking-more-closely-at-an-http-request}

HTTP es un protocolo basado en texto, y una solicitud tiene este formato:

```text
Method Request-URI HTTP-Version CRLF
headers CRLF
message-body
```

La primera línea es la _línea de solicitud_, que contiene información sobre lo
que el cliente está solicitando. La primera parte de la línea de solicitud indica
el método utilizado, como `GET` o `POST`, que describe cómo el cliente realiza
esta solicitud. Nuestro cliente usó una solicitud `GET`, lo que significa que
está pidiendo información.

La siguiente parte de la línea de solicitud es _/_, que indica el _identificador
uniforme de recursos_ _(URI)_ que el cliente solicita: un URI es casi, pero no
del todo, lo mismo que un _localizador uniforme de recursos_ _(URL)_. La
diferencia entre URI y URL no es importante para nuestros propósitos en este
capítulo, pero la especificación HTTP usa el término _URI_, así que aquí podemos
sustituir mentalmente _URL_ por _URI_.

La última parte es la versión de HTTP que usa el cliente, y luego la línea de
solicitud termina con una secuencia CRLF. (_CRLF_ son las siglas de _carriage
return_ y _line feed_, ¡términos de la época de las máquinas de escribir!) La
secuencia CRLF también puede escribirse como `\r\n`, donde `\r` es un retorno de
carro y `\n` un avance de línea. La _secuencia CRLF_ separa la línea de solicitud
del resto de los datos de la solicitud. Ten en cuenta que, cuando se imprime el
CRLF, vemos comenzar una nueva línea en lugar de `\r\n`.

Si observamos los datos de la línea de solicitud que recibimos al ejecutar nuestro
programa hasta ahora, vemos que `GET` es el método, _/_ es el URI de la solicitud
y `HTTP/1.1` es la versión.

Después de la línea de solicitud, las líneas restantes a partir de `Host:` son
encabezados. Las solicitudes `GET` no tienen cuerpo.

Prueba a hacer una solicitud desde un navegador diferente o a pedir una dirección
distinta, como _127.0.0.1:7878/test_, para ver cómo cambian los datos de la
solicitud.

Ahora que sabemos qué pide el navegador, ¡enviemos algunos datos!

### Escribir una respuesta {#writing-a-response}

Vamos a implementar el envío de datos en respuesta a una solicitud del cliente.
Las respuestas tienen el siguiente formato:

```text
HTTP-Version Status-Code Reason-Phrase CRLF
headers CRLF
message-body
```

La primera línea es una _línea de estado_ que contiene la versión de HTTP usada
en la respuesta, un código de estado numérico que resume el resultado de la
solicitud y una frase de motivo que ofrece una descripción textual del código de
estado. Después de la secuencia CRLF vienen los encabezados, si los hay, otra secuencia
CRLF y el cuerpo de la respuesta.

Aquí hay una respuesta de ejemplo que usa la versión HTTP 1.1 y tiene el código
de estado 200, la frase de motivo OK, ningún encabezado y ningún cuerpo:

```text
HTTP/1.1 200 OK\r\n\r\n
```

El código de estado 200 es la respuesta de éxito estándar. El texto es una
pequeña respuesta HTTP exitosa. ¡Escribamos esto en el flujo como respuesta a una
solicitud exitosa! En la función `handle_connection`, elimina el `println!` que
imprimía los datos de la solicitud y reemplázalo por el código del listado 21-3.

<Listing number="21-3" file-name="src/main.rs" caption="Escribir una pequeña respuesta HTTP exitosa en el flujo">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-03/src/main.rs:here}}
```

</Listing>

La primera línea añadida define la variable `response`, que contiene los datos
del mensaje de éxito. Después, llamamos a `as_bytes` sobre `response` para
convertir los datos de cadena en bytes. El método `write_all` de `stream` recibe
un `&[u8]` y envía esos bytes directamente por la conexión. Como la operación
`write_all` podría fallar, usamos `unwrap` sobre cualquier resultado de error,
como antes. De nuevo, en una aplicación real añadirías manejo de errores aquí.

Con estos cambios, ejecutemos el código y hagamos una solicitud. Ya no imprimimos
datos en la terminal, así que no veremos más salida que la de Cargo. Cuando
cargues _127.0.0.1:7878_ en un navegador web, deberías obtener una página en
blanco en lugar de un error. ¡Acabas de programar a mano la recepción de una
solicitud HTTP y el envío de una respuesta!

### Devolver HTML real {#returning-real-html}

Implementemos la funcionalidad para devolver algo más que una página en blanco.
Crea el nuevo archivo _hello.html_ en la raíz del directorio de tu proyecto, no
en el directorio _src_. Puedes escribir el HTML que quieras; el listado 21-4
muestra una posibilidad.

<Listing number="21-4" file-name="hello.html" caption="Un archivo HTML de ejemplo para devolver en una respuesta">

```html
{{#include ../listings/ch21-web-server/listing-21-05/hello.html}}
```

</Listing>

Este es un documento HTML5 mínimo con un encabezado y algo de texto. Para
devolverlo desde el servidor cuando se reciba una solicitud, modificaremos
`handle_connection` como se muestra en el listado 21-5 para leer el archivo HTML,
añadirlo al cuerpo de la respuesta y enviarlo.

<Listing number="21-5" file-name="src/main.rs" caption="Enviar el contenido de *hello.html* como cuerpo de la respuesta">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-05/src/main.rs:here}}
```

</Listing>

Hemos añadido `fs` a la sentencia `use` para traer al ámbito el módulo del
sistema de archivos de la biblioteca estándar. El código para leer el contenido
de un archivo en una cadena debería resultarte familiar; lo usamos cuando leímos
el contenido de un archivo para nuestro proyecto de E/S en el listado 12-4.

A continuación, usamos `format!` para añadir el contenido del archivo como cuerpo
de la respuesta de éxito. Para garantizar una respuesta HTTP válida, añadimos el
encabezado `Content-Length`, que se establece al tamaño del cuerpo de nuestra
respuesta—en este caso, el tamaño de `hello.html`—.

Ejecuta este código con `cargo run` y carga _127.0.0.1:7878_ en tu navegador;
¡deberías ver tu HTML renderizado!

Actualmente, ignoramos los datos de la solicitud en `http_request` y nos
limitamos a devolver el contenido del archivo HTML sin condiciones. Eso
significa que, si intentas solicitar _127.0.0.1:7878/something-else_ en tu
navegador, seguirás recibiendo esta misma respuesta HTML. Por ahora, nuestro
servidor es muy limitado y no hace lo que hacen la mayoría de los servidores web.
Queremos personalizar nuestras respuestas según la solicitud y enviar el archivo
HTML solo cuando la solicitud a _/_ esté bien formada.

### Validar la solicitud y responder de forma selectiva {#validating-the-request-and-selectively-responding}

Ahora mismo, nuestro servidor web devolverá el HTML del archivo
independientemente de lo que haya solicitado el cliente. Añadamos funcionalidad
para comprobar que el navegador solicita _/_ antes de devolver el archivo HTML y
para devolver un error si el navegador solicita cualquier otra cosa. Para ello
debemos modificar `handle_connection`, como se muestra en el listado 21-6. Este
nuevo código compara el contenido de la solicitud recibida con lo que sabemos
que es una solicitud a _/_ y añade bloques `if` y `else` para tratar las
solicitudes de forma diferente.

<Listing number="21-6" file-name="src/main.rs" caption="Manejar las solicitudes a */* de forma distinta a las demás solicitudes">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-06/src/main.rs:here}}
```

</Listing>

Solo vamos a examinar la primera línea de la solicitud HTTP, así que, en lugar de
leer toda la solicitud en un vector, llamamos a `next` para obtener el primer
elemento del iterador. El primer `unwrap` se ocupa del `Option` y detiene el
programa si el iterador no tiene elementos. El segundo `unwrap` maneja el
`Result` y tiene el mismo efecto que el `unwrap` que estaba en el `map` añadido
en el listado 21-2.

A continuación, comprobamos si `request_line` es igual a la línea de solicitud de
una solicitud GET a la ruta _/_. Si lo es, el bloque `if` devuelve el contenido
de nuestro archivo HTML.

Si `request_line` _no_ es igual a la solicitud GET a la ruta _/_, significa que
hemos recibido otra solicitud. En un momento añadiremos código al bloque `else`
para responder a todas las demás solicitudes.

Ejecuta este código ahora y solicita _127.0.0.1:7878_; deberías obtener el HTML
de _hello.html_. Si haces cualquier otra solicitud, como
_127.0.0.1:7878/something-else_, obtendrás un error de conexión como los que
viste al ejecutar el código de los listados 21-1 y 21-2.

Ahora añadamos el código del listado 21-7 al bloque `else` para devolver una
respuesta con el código de estado 404, que indica que no se encontró el contenido
solicitado. También devolveremos algo de HTML para que el navegador muestre una
página que indique al usuario final cuál fue la respuesta.

<Listing number="21-7" file-name="src/main.rs" caption="Responder con el código de estado 404 y una página de error si se solicitó algo distinto de */*">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-07/src/main.rs:here}}
```

</Listing>

Aquí, nuestra respuesta tiene una línea de estado con el código 404 y la frase de
motivo `NOT FOUND`. El cuerpo de la respuesta será el HTML del archivo _404.html_.
Tendrás que crear un archivo _404.html_ junto a _hello.html_ para la página de
error; de nuevo, puedes usar el HTML que quieras o el HTML de ejemplo del listado
21-8.

<Listing number="21-8" file-name="404.html" caption="Contenido de ejemplo para la página que se enviará con cualquier respuesta 404">

```html
{{#include ../listings/ch21-web-server/listing-21-07/404.html}}
```

</Listing>

Con estos cambios, vuelve a ejecutar el servidor. Solicitar _127.0.0.1:7878_
debería devolver el contenido de _hello.html_, y cualquier otra solicitud, como
_127.0.0.1:7878/foo_, debería devolver el HTML de error de _404.html_.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-touch-of-refactoring"></a>

### Refactorizar {#refactoring}

Por el momento, los bloques `if` y `else` tienen mucha repetición: ambos leen
archivos y escriben el contenido de esos archivos en el flujo. Las únicas
diferencias son la línea de estado y el nombre de archivo. Hagamos el código más
conciso extrayendo esas diferencias en líneas `if` y `else` separadas que asignen
los valores de la línea de estado y del nombre de archivo a variables; después
podremos usar esas variables sin condiciones en el código que lee el archivo y
escribe la respuesta. El listado 21-9 muestra el código resultante tras
reemplazar los grandes bloques `if` y `else`.

<Listing number="21-9" file-name="src/main.rs" caption="Refactorizar los bloques `if` y `else` para que solo contengan el código que difiere entre los dos casos">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-09/src/main.rs:here}}
```

</Listing>

Ahora los bloques `if` y `else` solo devuelven los valores adecuados para la
línea de estado y el nombre de archivo en una tupla; después usamos la
desestructuración para asignar esos dos valores a `status_line` y `filename`
mediante un patrón en la sentencia `let`, como vimos en el capítulo 19.

El código que antes estaba duplicado ahora está fuera de los bloques `if` y
`else` y usa las variables `status_line` y `filename`. Esto facilita ver la
diferencia entre los dos casos y significa que solo tenemos un lugar donde
actualizar el código si queremos cambiar cómo funcionan la lectura de archivos y
la escritura de respuestas. El comportamiento del código del listado 21-9 será
el mismo que el del listado 21-7.

¡Genial! Ahora tenemos un servidor web sencillo en aproximadamente 40 líneas de
código Rust que responde a una solicitud con una página de contenido y responde a
todas las demás solicitudes con una respuesta 404.

Actualmente, nuestro servidor se ejecuta en un solo hilo, lo que significa que
solo puede atender una solicitud a la vez. Veamos cómo eso puede ser un problema
simulando algunas solicitudes lentas. Después, lo corregiremos para que nuestro
servidor pueda manejar varias solicitudes a la vez.
