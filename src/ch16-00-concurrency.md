# Concurrencia sin miedo {#fearless-concurrency}

Gestionar la programación concurrente de forma segura y eficiente es otro de
los objetivos principales de Rust. La _programación concurrente_, en la que
distintas partes de un programa se ejecutan de forma independiente, y la
_programación paralela_, en la que distintas partes de un programa se ejecutan
al mismo tiempo, son cada vez más importantes a medida que más computadoras
aprovechan sus múltiples procesadores. Históricamente, la programación en estos
contextos ha sido difícil y propensa a errores. Rust aspira a cambiar eso.

Al principio, el equipo de Rust pensó que garantizar la seguridad de memoria y
prevenir los problemas de concurrencia eran dos desafíos separados que debían
resolverse con métodos distintos. Con el tiempo, el equipo descubrió que los
sistemas de propiedad y de tipos son un poderoso conjunto de herramientas para
ayudar a gestionar la seguridad de memoria _y_ los problemas de concurrencia.
Gracias a la propiedad y a la comprobación de tipos, muchos errores de
concurrencia son errores en tiempo de compilación en Rust en lugar de errores
en tiempo de ejecución. Por lo tanto, en lugar de hacerte pasar mucho tiempo
intentando reproducir las circunstancias exactas en las que se produce un error
de concurrencia en tiempo de ejecución, el código incorrecto se negará a
compilar y presentará un error que explique el problema. Como resultado, puedes
corregir tu código mientras trabajas en él, en lugar de tener que hacerlo,
posiblemente, después de que se haya enviado a producción. Hemos apodado este
aspecto de Rust _concurrencia sin miedo_. La concurrencia sin miedo te permite
escribir código libre de errores sutiles y fácil de refactorizar sin introducir
nuevos errores.

> Nota: Por simplicidad, nos referiremos a muchos de los problemas como
> _concurrentes_ en lugar de ser más precisos y decir _concurrentes o
> paralelos_. En este capítulo, sustituye mentalmente _concurrentes o paralelos_
> siempre que usemos _concurrentes_. En el próximo capítulo, donde la distinción
> importa más, seremos más específicos.

Muchos lenguajes son dogmáticos respecto a las soluciones que ofrecen para
abordar los problemas de concurrencia. Por ejemplo, Erlang tiene una
funcionalidad elegante para la concurrencia mediante paso de mensajes, pero solo
ofrece formas poco claras de compartir estado entre hilos. Soportar solo un
subconjunto de las soluciones posibles es una estrategia razonable para los
lenguajes de alto nivel, porque un lenguaje de alto nivel promete beneficios a
cambio de renunciar a parte del control para ganar abstracciones. Sin embargo,
se espera que los lenguajes de bajo nivel proporcionen la solución de mejor
rendimiento en cualquier situación concreta y que tengan menos abstracciones
sobre el hardware. Por lo tanto, Rust ofrece una variedad de herramientas para
modelar los problemas de la forma que resulte apropiada para tu situación y tus
requisitos.

Estos son los temas que veremos en este capítulo:

- Cómo crear hilos para ejecutar varias piezas de código al mismo tiempo
- Concurrencia mediante _paso de mensajes_, en la que los canales envían
  mensajes entre hilos
- Concurrencia con _estado compartido_, en la que varios hilos tienen acceso a
  alguna pieza de datos
- Los traits `Sync` y `Send`, que extienden las garantías de concurrencia de
  Rust a los tipos definidos por el usuario y también a los tipos
  proporcionados por la biblioteca estándar
