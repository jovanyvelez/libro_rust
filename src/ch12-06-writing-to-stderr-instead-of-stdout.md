<!-- Old headings. Do not remove or links may break. -->

<a id="writing-error-messages-to-standard-error-instead-of-standard-output"></a>

## Redirigir los errores al error estándar {#redirecting-errors-to-standard-error}

En este momento, escribimos toda nuestra salida en la terminal con la macro
`println!`. En la mayoría de las terminales existen dos tipos de salida: la
_salida estándar_ (`stdout`) para información general y el _error estándar_
(`stderr`) para los mensajes de error. Esta distinción permite que los usuarios
dirijan la salida exitosa de un programa a un archivo y sigan viendo los mensajes
de error en la pantalla.

La macro `println!` solo puede imprimir en la salida estándar, así que tenemos
que usar otra cosa para imprimir en el error estándar.

### Comprobar dónde se escriben los errores {#checking-where-errors-are-written}

Primero, observemos cómo el contenido que imprime `minigrep` se escribe
actualmente en la salida estándar, incluidos los mensajes de error que en su
lugar queremos escribir en el error estándar. Lo haremos redirigiendo el flujo de
salida estándar a un archivo mientras provocamos un error intencionadamente. No
redirigiremos el flujo de error estándar, así que cualquier contenido enviado al
error estándar seguirá mostrándose en la pantalla.

Se espera que los programas de línea de comandos envíen los mensajes de error al
flujo de error estándar, de modo que podamos seguir viéndolos en la pantalla
incluso si redirigimos el flujo de salida estándar a un archivo. Nuestro programa
no se comporta bien por ahora: ¡estamos a punto de ver que guarda la salida del
mensaje de error en un archivo!

Para demostrar este comportamiento, ejecutaremos el programa con `>` y la ruta
del archivo, _output.txt_, al que queremos redirigir el flujo de salida estándar.
No pasaremos ningún argumento, lo que debería provocar un error:

```console
$ cargo run > output.txt
```

La sintaxis `>` indica al shell que escriba el contenido de la salida estándar en
_output.txt_ en lugar de en la pantalla. No vimos en la pantalla el mensaje de
error que esperábamos, así que debió de acabar en el archivo. Esto es lo que
contiene _output.txt_:

```text
Problem parsing arguments: not enough arguments
```

Efectivamente, nuestro mensaje de error se imprime en la salida estándar. Es
mucho más útil que mensajes de error como este se impriman en el error estándar,
de modo que en el archivo solo acaben los datos de una ejecución exitosa. Vamos a
cambiarlo.

### Imprimir los errores en el error estándar {#printing-errors-to-standard-error}

Usaremos el código del listado 12-24 para cambiar la forma en que se imprimen los
mensajes de error. Gracias a la refactorización que hicimos antes en este
capítulo, todo el código que imprime mensajes de error está en una sola función,
`main`. La biblioteca estándar proporciona la macro `eprintln!`, que imprime en
el flujo de error estándar, así que cambiemos los dos lugares donde llamábamos a
`println!` para imprimir errores y usemos `eprintln!` en su lugar.

<Listing number="12-24" file-name="src/main.rs" caption="Escribir los mensajes de error en el error estándar en lugar de la salida estándar con `eprintln!`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-24/src/main.rs:here}}
```

</Listing>

Ahora ejecutemos de nuevo el programa de la misma manera, sin argumentos y
redirigiendo la salida estándar con `>`:

```console
$ cargo run > output.txt
Problem parsing arguments: not enough arguments
```

Ahora vemos el error en pantalla y _output.txt_ no contiene nada, que es el
comportamiento que esperamos de los programas de línea de comandos.

Ejecutemos de nuevo el programa con argumentos que no provoquen un error, pero
redirigiendo la salida estándar a un archivo, así:

```console
$ cargo run -- to poem.txt > output.txt
```

No veremos ninguna salida en la terminal, y _output.txt_ contendrá nuestros
resultados:

<span class="filename">Archivo: output.txt</span>

```text
Are you nobody, too?
How dreary to be somebody!
```

Esto demuestra que ahora usamos la salida estándar para la salida exitosa y el
error estándar para la salida de errores, según corresponda.

## Resumen {#summary}

Este capítulo repasó algunos de los conceptos más importantes que has aprendido
hasta ahora y explicó cómo realizar operaciones de E/S comunes en Rust. Al usar
argumentos de línea de comandos, archivos, variables de entorno y la macro
`eprintln!` para imprimir errores, ya estás preparado para escribir aplicaciones
de línea de comandos. Junto con los conceptos de los capítulos anteriores, tu
código estará bien organizado, almacenará los datos de forma eficaz en las
estructuras adecuadas, manejará bien los errores y estará bien probado.

A continuación, exploraremos algunas características de Rust influidas por los
lenguajes funcionales: las clausuras y los iteradores.
