# Un proyecto de E/S: crear un programa de línea de comandos {#an-io-project-building-a-command-line-program}

Este capítulo repasa muchas de las habilidades que has aprendido hasta ahora y
explora algunas características más de la biblioteca estándar. Crearemos una
herramienta de línea de comandos que interactúa con la entrada y la salida de
archivos y de la línea de comandos para practicar algunos de los conceptos de
Rust que ya dominas.

La velocidad, la seguridad, la salida en un único binario y el soporte
multiplataforma de Rust lo convierten en un lenguaje ideal para crear
herramientas de línea de comandos, así que para nuestro proyecto crearemos
nuestra propia versión de la clásica herramienta de búsqueda de línea de comandos
`grep` (**g**lobally search a **r**egular **e**xpression and **p**rint). En el
caso de uso más simple, `grep` busca una cadena de texto determinada en un
archivo concreto. Para ello, `grep` recibe como argumentos una ruta de archivo y
una cadena de texto. Después, lee el archivo, encuentra las líneas que contienen
la cadena del argumento e imprime esas líneas.

A lo largo del camino, mostraremos cómo hacer que nuestra herramienta de línea de
comandos use las características de la terminal que utilizan muchas otras
herramientas de este tipo. Leeremos el valor de una variable de entorno para
permitir que el usuario configure el comportamiento de la herramienta. También
imprimiremos los mensajes de error en el flujo de error estándar de la consola
(`stderr`) en lugar de la salida estándar (`stdout`) para que, por ejemplo, el
usuario pueda redirigir la salida exitosa a un archivo y seguir viendo los
mensajes de error en pantalla.

Un miembro de la comunidad de Rust, Andrew Gallant, ya ha creado una versión muy
rápida y con todas las funciones de `grep`, llamada `ripgrep`. En comparación,
nuestra versión será bastante sencilla, pero este capítulo te proporcionará
algunos de los conocimientos básicos que necesitas para entender un proyecto del
mundo real como `ripgrep`.

Nuestro proyecto `grep` combinará varios conceptos que has aprendido hasta ahora:

- Organizar el código ([capítulo 7][ch7]<!-- ignore -->)
- Usar vectores y cadenas de texto ([capítulo 8][ch8]<!-- ignore -->)
- Manejar errores ([capítulo 9][ch9]<!-- ignore -->)
- Usar traits y tiempos de vida cuando corresponda
  ([capítulo 10][ch10]<!-- ignore -->)
- Escribir pruebas ([capítulo 11][ch11]<!-- ignore -->)

También presentaremos brevemente las clausuras, los iteradores y los objetos
trait, que el [capítulo 13][ch13]<!-- ignore --> y el [capítulo
18][ch18]<!-- ignore --> tratarán en detalle.

[ch7]: ch07-00-managing-growing-projects-with-packages-crates-and-modules.html
[ch8]: ch08-00-common-collections.html
[ch9]: ch09-00-error-handling.html
[ch10]: ch10-00-generics.html
[ch11]: ch11-00-testing.html
[ch13]: ch13-00-functional-features.html
[ch18]: ch18-00-oop.html
