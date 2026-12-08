# Proyecto final: construir un servidor web multihilo {#final-project-building-a-multithreaded-web-server}

Ha sido un viaje largo, pero hemos llegado al final del libro. En este capítulo,
construiremos juntos un proyecto más para demostrar algunos de los conceptos que
vimos en los capítulos finales y repasar algunas lecciones anteriores.

Para nuestro proyecto final, crearemos un servidor web que diga «Hello!» y que
se vea como la figura 21-1 en un navegador web.

Este es nuestro plan para construir el servidor web:

1. Aprender un poco sobre TCP y HTTP.
2. Escuchar conexiones TCP en un socket.
3. Analizar sintácticamente unas pocas solicitudes HTTP.
4. Crear una respuesta HTTP adecuada.
5. Mejorar el rendimiento de nuestro servidor con un grupo de hilos
   (*thread pool*).

<img alt="Captura de pantalla de un navegador web que visita la dirección 127.0.0.1:8080 y muestra una página web con el texto «Hello! Hi from Rust»" src="img/trpl21-01.png" class="center" style="width: 50%;" />

<span class="caption">Figura 21-1: Nuestro proyecto final compartido</span>

Antes de empezar, deberíamos mencionar dos detalles. Primero, el método que
usaremos no será la mejor forma de construir un servidor web con Rust. Miembros
de la comunidad han publicado varios crates listos para producción, disponibles
en [crates.io](https://crates.io/), que ofrecen implementaciones de servidores
web y grupos de hilos más completas que las que construiremos. Sin embargo,
nuestra intención en este capítulo es ayudarte a aprender, no tomar el camino
fácil. Como Rust es un lenguaje de programación de sistemas, podemos elegir el
nivel de abstracción con el que queremos trabajar y descender a un nivel más
bajo del que es posible o práctico en otros lenguajes.

Segundo, no usaremos `async` ni `await` aquí. Construir un grupo de hilos es un
desafío bastante grande por sí solo, ¡como para añadir además la construcción de
un *runtime* (entorno de ejecución) asíncrono! Sin embargo, señalaremos cómo
`async` y `await` podrían aplicarse a algunos de los mismos problemas que
veremos en este capítulo. En última instancia, como señalamos en el capítulo 17,
muchos runtimes asíncronos usan grupos de hilos para gestionar su trabajo.

Por lo tanto, escribiremos manualmente el servidor HTTP básico y el grupo de
hilos para que puedas aprender las ideas generales y las técnicas que hay detrás
de los crates que podrías usar en el futuro.
