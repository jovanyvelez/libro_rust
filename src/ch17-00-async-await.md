# Fundamentos de la programación asíncrona: async, await, futures y streams {#fundamentals-of-asynchronous-programming-async-await-futures-and-streams}

Muchas operaciones que pedimos a la computadora pueden tardar un tiempo en
terminar. Sería útil poder hacer otra cosa mientras esperamos que esos procesos
de larga duración se completen. Las computadoras modernas ofrecen dos técnicas
para trabajar en más de una operación a la vez: paralelismo y concurrencia. Sin
embargo, la lógica de nuestros programas se escribe en su mayor parte de forma
lineal. Nos gustaría poder especificar las operaciones que un programa debe
realizar y los puntos en los que una función podría pausarse para que otra parte
del programa se ejecute en su lugar, sin necesidad de especificar de antemano
exactamente el orden y la forma en que debe ejecutarse cada fragmento de código.
La _programación asíncrona_ es una abstracción que nos permite expresar nuestro
código en términos de posibles puntos de pausa y resultados eventuales, y que se
ocupa por nosotros de los detalles de la coordinación.

Este capítulo se basa en el uso de hilos del capítulo 16 para el paralelismo y
la concurrencia, e introduce un enfoque alternativo para escribir código: los
futures (futuros), los streams (flujos) y la sintaxis `async` y `await` de Rust,
que nos permiten expresar cómo las operaciones podrían ser asíncronas, además
de los crates de terceros que implementan *runtimes* asíncronos (entornos de
ejecución): código que gestiona y coordina la ejecución de las operaciones
asíncronas.

Consideremos un ejemplo. Supongamos que estás exportando un video que creaste
de una celebración familiar, una operación que podría tardar desde minutos hasta
horas. La exportación del video usará toda la potencia de CPU y GPU que pueda.
Si tuvieras un solo núcleo de CPU y tu sistema operativo no pausara esa
exportación hasta que terminara—es decir, si ejecutara la exportación de forma
_síncrona_—, no podrías hacer nada más en tu computadora mientras esa tarea
estuviera en ejecución. Sería una experiencia bastante frustrante. Por suerte,
el sistema operativo de tu computadora puede interrumpir la exportación de forma
invisible, y lo hace, con la frecuencia suficiente para permitirte avanzar en
otro trabajo al mismo tiempo.

Ahora supongamos que estás descargando un video que compartió otra persona, lo
cual también puede tardar un rato, pero no consume tanto tiempo de CPU. En este
caso, la CPU tiene que esperar a que lleguen los datos de la red. Aunque puedes
empezar a leer los datos en cuanto empiezan a llegar, puede pasar un tiempo
hasta que estén todos. Incluso una vez que los datos están completos, si el
video es muy grande, podría tardar al menos uno o dos segundos en cargarlo
todo. Eso podría no parecer mucho, pero es muchísimo tiempo para un procesador
moderno, que puede realizar miles de millones de operaciones por segundo. De
nuevo, tu sistema operativo interrumpirá tu programa de forma invisible para que
la CPU pueda realizar otro trabajo mientras se espera a que termine la llamada
de red.

La exportación de video es un ejemplo de una operación _limitada por la CPU_
(*CPU-bound*) o _limitada por el cómputo_ (*compute-bound*). Está limitada por
la velocidad potencial de procesamiento de datos de la computadora dentro de la
CPU o la GPU, y por cuánta de esa velocidad puede dedicar a la operación. La
descarga de video es un ejemplo de una operación _limitada por E/S_
(*I/O-bound*), porque está limitada por la velocidad de _entrada y salida_ de
la computadora; solo puede ir tan rápido como los datos puedan enviarse por la
red.

En ambos ejemplos, las interrupciones invisibles del sistema operativo
proporcionan una forma de concurrencia. Sin embargo, esa concurrencia solo
ocurre a nivel de todo el programa: el sistema operativo interrumpe un programa
para que otros programas avancen en su trabajo. En muchos casos, como
entendemos nuestros programas con un nivel de detalle mucho mayor que el sistema
operativo, podemos detectar oportunidades de concurrencia que el sistema
operativo no ve.

Por ejemplo, si estamos creando una herramienta para gestionar descargas de
archivos, deberíamos poder escribir nuestro programa de modo que iniciar una
descarga no bloquee la interfaz de usuario, y los usuarios deberían poder
iniciar varias descargas al mismo tiempo. Sin embargo, muchas API del sistema
operativo para interactuar con la red son _bloqueantes_; es decir, bloquean el
avance del programa hasta que los datos que están procesando están
completamente listos.

> Nota: Así funcionan _la mayoría_ de las llamadas a funciones, si lo piensas
> bien. Sin embargo, el término _bloqueante_ suele reservarse para las
> llamadas a funciones que interactúan con archivos, la red u otros recursos de
> la computadora, porque esos son los casos en los que un programa individual se
> beneficiaría de que la operación fuera _no_ bloqueante.

Podríamos evitar bloquear nuestro hilo principal lanzando un hilo dedicado para
descargar cada archivo. Sin embargo, la sobrecarga de los recursos del sistema
que usarían esos hilos acabaría convirtiéndose en un problema. Sería preferible
que la llamada no bloqueara desde el principio y que, en su lugar, pudiéramos
definir una serie de tareas que quisiéramos que nuestro programa completara, y
permitir que el runtime eligiera el mejor orden y la mejor forma de ejecutarlas.

Eso es exactamente lo que nos ofrece la abstracción _async_ de Rust
(abreviatura de _asynchronous_, «asíncrona»). En este capítulo, aprenderás
todo sobre la asincronía mientras cubrimos los siguientes temas:

- Cómo usar la sintaxis `async` y `await` de Rust y ejecutar funciones
  asíncronas con un runtime
- Cómo usar el modelo asíncrono para resolver algunos de los mismos desafíos
  que vimos en el capítulo 16
- Cómo el multihilo y la asincronía proporcionan soluciones complementarias que
  puedes combinar en muchos casos

Sin embargo, antes de ver cómo funciona la asincronía en la práctica, necesitamos
hacer un breve desvío para analizar las diferencias entre paralelismo y
concurrencia.

## Paralelismo y concurrencia {#parallelism-and-concurrency}

Hasta ahora hemos tratado el paralelismo y la concurrencia como términos en gran
medida intercambiables. Ahora debemos distinguirlos con más precisión, porque
las diferencias se harán evidentes a medida que empecemos a trabajar.

Considera las distintas formas en que un equipo podría repartir el trabajo de un
proyecto de software. Podrías asignar varias tareas a un solo miembro, una tarea
a cada miembro, o usar una combinación de ambos enfoques.

Cuando una persona trabaja en varias tareas diferentes antes de completar
ninguna, eso es _concurrencia_. Una forma de implementar la concurrencia es
similar a tener dos proyectos distintos con los que estás trabajando en tu
computadora y, cuando te aburres o te atascas con uno, cambiar al otro. Eres una
sola persona, así que no puedes avanzar en ambas tareas exactamente al mismo
tiempo, pero puedes alternar entre ellas y avanzar en una cada vez (consulta la
figura 17-1).

<figure>

<img src="img/trpl17-01.svg" class="center" alt="Un diagrama con cajas apiladas etiquetadas «Tarea A» y «Tarea B», con rombos dentro que representan subtareas. Unas flechas apuntan de A1 a B1, de B1 a A2, de A2 a B2, de B2 a A3, de A3 a A4 y de A4 a B3. Las flechas entre las subtareas cruzan las cajas entre la Tarea A y la Tarea B." />

<figcaption>Figura 17-1: Un flujo de trabajo concurrente, alternando entre la tarea A y la tarea B</figcaption>

</figure>

Cuando el equipo reparte un grupo de tareas haciendo que cada miembro tome una
tarea y trabaje en ella por su cuenta, eso es _paralelismo_. Cada persona del
equipo puede avanzar exactamente al mismo tiempo (consulta la figura 17-2).

<figure>

<img src="img/trpl17-02.svg" class="center" alt="Un diagrama con cajas apiladas etiquetadas «Tarea A» y «Tarea B», con rombos dentro que representan subtareas. Unas flechas apuntan de A1 a A2, de A2 a A3, de A3 a A4, de B1 a B2 y de B2 a B3. Ninguna flecha cruza entre las cajas de la Tarea A y la Tarea B." />

<figcaption>Figura 17-2: Un flujo de trabajo paralelo, donde el trabajo ocurre en la tarea A y la tarea B de forma independiente</figcaption>

</figure>

En ambos flujos de trabajo, es posible que tengas que coordinar distintas
tareas. Tal vez pensaste que la tarea asignada a una persona era totalmente
independiente del trabajo de los demás, pero en realidad requiere que otra
persona del equipo termine su tarea primero. Parte del trabajo podría hacerse en
paralelo, pero otra parte era en realidad _serial_: solo podía ocurrir en serie,
una tarea tras otra, como en la figura 17-3.

<figure>

<img src="img/trpl17-03.svg" class="center" alt="Un diagrama con cajas apiladas etiquetadas «Tarea A» y «Tarea B», con rombos dentro que representan subtareas. En la Tarea A, unas flechas apuntan de A1 a A2, de A2 a un par de líneas verticales gruesas a modo de símbolo de «pausa», y de ese símbolo a A3. En la tarea B, unas flechas apuntan de B1 a B2, de B2 a B3, de B3 a A3 y de B3 a B4." />

<figcaption>Figura 17-3: Un flujo de trabajo parcialmente paralelo, donde el trabajo ocurre en la tarea A y la tarea B de forma independiente hasta que la tarea A3 queda bloqueada a la espera de los resultados de la tarea B3.</figcaption>

</figure>

Del mismo modo, podrías darte cuenta de que una de tus propias tareas depende de
otra de tus tareas. Ahora tu trabajo concurrente también se ha vuelto serial.

El paralelismo y la concurrencia también pueden entrecruzarse. Si te enteras de
que un colega está bloqueado hasta que termines una de tus tareas, probablemente
concentrarás todos tus esfuerzos en esa tarea para «desbloquear» a tu colega. Ya
no podrás trabajar en paralelo con tu colega, ni seguir trabajando de forma
concurrente en tus propias tareas.

Las mismas dinámicas básicas entran en juego con el software y el hardware. En
una máquina con un solo núcleo de CPU, la CPU solo puede realizar una operación
a la vez, pero aun así puede trabajar de forma concurrente. Usando herramientas
como hilos, procesos y asincronía, la computadora puede pausar una actividad y
cambiar a otras antes de volver finalmente a esa primera actividad. En una
máquina con varios núcleos de CPU, también puede trabajar en paralelo. Un núcleo
puede estar realizando una tarea mientras otro realiza una completamente
distinta, y esas operaciones ocurren realmente al mismo tiempo.

La ejecución de código asíncrono en Rust suele ser concurrente. Según el
hardware, el sistema operativo y el runtime asíncrono que estemos usando
(hablaremos de los runtimes asíncronos en breve), esa concurrencia también puede
usar paralelismo internamente.

Ahora, sumerjámonos en cómo funciona realmente la programación asíncrona en
Rust.
