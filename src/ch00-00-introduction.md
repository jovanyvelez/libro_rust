# Introducción {#introduction}

> Nota: Esta edición del libro es la misma que [The Rust Programming
> Language][nsprust], disponible en formato impreso y de libro electrónico de
> [No Starch Press][nsp].

[nsprust]: https://nostarch.com/rust-programming-language-3rd-edition
[nsp]: https://nostarch.com/

Te damos la bienvenida a _El lenguaje de programación Rust_, un libro
introductorio sobre Rust. El lenguaje de programación Rust te ayuda a escribir
software más rápido y fiable. La ergonomía de alto nivel y el control de bajo
nivel suelen estar reñidos en el diseño de lenguajes de programación; Rust
plantea un desafío a ese conflicto. Al equilibrar una gran capacidad técnica con
una excelente experiencia de desarrollo, Rust te da la opción de controlar los
detalles de bajo nivel (como el uso de memoria) sin todas las complicaciones que
tradicionalmente se asocian con ese control.

## Para quién es Rust {#who-rust-is-for}

Rust es ideal para muchas personas por diversas razones. Veamos algunos de los
grupos más importantes.

### Equipos de desarrollo {#teams-of-developers}

Rust está demostrando ser una herramienta productiva para la colaboración entre
grandes equipos de desarrolladores con distintos niveles de conocimiento de
programación de sistemas. El código de bajo nivel es propenso a diversos errores
sutiles que, en la mayoría de los otros lenguajes, solo pueden detectarse
mediante pruebas exhaustivas y una cuidadosa revisión del código por parte de
desarrolladores experimentados. En Rust, el compilador desempeña el papel de
guardián y se niega a compilar código con estos errores escurridizos, incluidos
los errores de concurrencia. Al trabajar junto al compilador, el equipo puede
dedicar su tiempo a centrarse en la lógica del programa en lugar de perseguir
errores.

Rust también lleva al mundo de la programación de sistemas herramientas modernas
para desarrolladores:

- Cargo, el gestor de dependencias y herramienta de compilación incluido, hace
  que añadir, compilar y gestionar dependencias sea sencillo y coherente en todo
  el ecosistema de Rust.
- La herramienta de formato `rustfmt` garantiza un estilo de código coherente
  entre desarrolladores.
- El Rust Language Server impulsa la integración con entornos de desarrollo
  integrados (IDE) para la autocompletado de código y los mensajes de error
  directamente en el código.

Gracias a estas y otras herramientas del ecosistema de Rust, los desarrolladores
pueden ser productivos mientras escriben código de nivel de sistemas.

### Estudiantes {#students}

Rust es para estudiantes y para quienes están interesados en aprender conceptos
de sistemas. Con Rust, muchas personas han aprendido temas como el desarrollo de
sistemas operativos. La comunidad es muy acogedora y se alegra de responder a
las preguntas de los estudiantes. Mediante iniciativas como este libro, los
equipos de Rust quieren hacer que los conceptos de sistemas sean más accesibles
para más personas, especialmente para quienes se inician en la programación.

### Empresas {#companies}

Cientos de empresas, grandes y pequeñas, usan Rust en producción para diversas
tareas, como herramientas de línea de comandos, servicios web, herramientas de
DevOps, dispositivos embebidos, análisis y transcodificación de audio y vídeo,
criptomonedas, bioinformática, motores de búsqueda, aplicaciones de Internet de
las Cosas, aprendizaje automático e incluso partes importantes del navegador web
Firefox.

### Desarrolladores de código abierto {#open-source-developers}

Rust es para quienes quieren construir el lenguaje de programación Rust, su
comunidad, sus herramientas de desarrollo y sus bibliotecas. Nos encantaría que
contribuyeras al lenguaje Rust.

### Personas que valoran la velocidad y la estabilidad {#people-who-value-speed-and-stability}

Rust es para quienes anhelan velocidad y estabilidad en un lenguaje. Por
velocidad nos referimos tanto a la rapidez con la que puede ejecutarse el código
Rust como a la rapidez con la que Rust te permite escribir programas. Las
comprobaciones del compilador de Rust garantizan la estabilidad mientras se
añaden características y se refactoriza. Esto contrasta con el código heredado y
frágil de los lenguajes sin estas comprobaciones, que los desarrolladores a
menudo tienen miedo de modificar. Al esforzarse por ofrecer abstracciones de
coste cero —características de alto nivel que se compilan a código de bajo nivel
tan rápido como el código escrito a mano—, Rust procura que el código seguro sea
también código rápido.

El lenguaje Rust también espera dar soporte a muchos otros usuarios; los
mencionados aquí son solo algunos de los grupos de interés más importantes. En
general, la mayor ambición de Rust es eliminar los compromisos que los
programadores han aceptado durante décadas, ofreciendo seguridad _y_
productividad, velocidad _y_ ergonomía. Prueba Rust y comprueba si sus
decisiones funcionan para ti.

## Para quién es este libro {#who-this-book-is-for}

Este libro presupone que has escrito código en otro lenguaje de programación,
pero no da por sentado cuál. Hemos intentado que el material sea ampliamente
accesible para personas con antecedentes de programación muy variados. No
dedicamos mucho tiempo a hablar de qué _es_ la programación ni de cómo pensar en
ella. Si eres completamente nuevo en la programación, te resultará más útil leer
un libro que ofrezca específicamente una introducción a la programación.

## Cómo usar este libro {#how-to-use-this-book}

En general, este libro supone que lo lees en orden, de principio a fin. Los
capítulos posteriores se basan en los conceptos de los anteriores, y puede que
los primeros no profundicen en un tema concreto, pero lo retomarán en un
capítulo posterior.

Encontrarás dos tipos de capítulos en este libro: capítulos de conceptos y
capítulos de proyectos. En los capítulos de conceptos aprenderás sobre algún
aspecto de Rust. En los capítulos de proyectos construiremos pequeños programas
juntos, aplicando lo que hayas aprendido hasta el momento. El capítulo 2, el
capítulo 12 y el capítulo 21 son capítulos de proyectos; el resto son capítulos
de conceptos.

El **capítulo 1** explica cómo instalar Rust, cómo escribir un programa «Hello,
world!» y cómo usar Cargo, el gestor de paquetes y herramienta de compilación de
Rust. El **capítulo 2** es una introducción práctica a la escritura de programas
en Rust, en la que construirás un juego de adivinanzas. Aquí tratamos
los conceptos a alto nivel, y los capítulos posteriores proporcionarán más
detalles. Si quieres ponerte manos a la obra de inmediato, el capítulo 2 es el
lugar indicado. Si eres una persona especialmente meticulosa que prefiere
aprender cada detalle antes de pasar al siguiente, puede que quieras saltarte el
capítulo 2 e ir directamente al **capítulo 3**, que cubre características de
Rust similares a las de otros lenguajes de programación; después podrás volver
al capítulo 2 cuando quieras trabajar en un proyecto aplicando los detalles que
hayas aprendido.

En el **capítulo 4** aprenderás sobre el sistema de propiedad de Rust. El
**capítulo 5** trata las estructuras y los métodos. El **capítulo 6** cubre las
enumeraciones, las expresiones `match` y las construcciones de control de flujo
`if let` y `let...else`. Usarás estructuras y enumeraciones para crear tipos
personalizados.

En el **capítulo 7** aprenderás sobre el sistema de módulos de Rust y sobre las
reglas de privacidad para organizar tu código y su interfaz de programación de
aplicaciones (API) pública. El **capítulo 8** trata algunas estructuras de datos
de colecciones comunes que proporciona la biblioteca estándar: vectores, cadenas
de texto y mapas hash. El **capítulo 9** explora la filosofía y las técnicas de
manejo de errores de Rust.

El **capítulo 10** profundiza en los genéricos, los traits y los tiempos de
vida, que te dan el poder de definir código aplicable a varios tipos. El
**capítulo 11** está dedicado por completo a las pruebas, que incluso con las
garantías de seguridad de Rust son necesarias para asegurar que la lógica de tu
programa es correcta. En el **capítulo 12** construiremos nuestra propia
implementación de un subconjunto de la funcionalidad de la herramienta de línea
de comandos `grep`, que busca texto dentro de archivos. Para ello usaremos muchos
de los conceptos tratados en los capítulos anteriores.

El **capítulo 13** explora las clausuras y los iteradores: características de
Rust que provienen de lenguajes de programación funcional. En el **capítulo 14**
examinaremos Cargo con más profundidad y hablaremos de las buenas prácticas para
compartir tus bibliotecas con otras personas. El **capítulo 15** trata los
punteros inteligentes que proporciona la biblioteca estándar y los traits que
hacen posible su funcionalidad.

En el **capítulo 16** recorreremos distintos modelos de programación concurrente
y hablaremos de cómo Rust te ayuda a programar con varios hilos sin miedo. En el
**capítulo 17** profundizaremos en ello explorando la sintaxis `async` y `await`
de Rust, junto con las tareas, los *futures* (futuros) y los *streams* (flujos),
y el modelo de concurrencia ligera que permiten.

El **capítulo 18** analiza cómo se comparan los modismos de Rust con los
principios de la programación orientada a objetos que quizá conozcas. El
**capítulo 19** es una referencia sobre patrones y coincidencia de patrones, que
son formas poderosas de expresar ideas en los programas Rust. El **capítulo 20**
contiene una variada selección de temas avanzados de interés, como Rust
`unsafe`, macros y más información sobre tiempos de vida, traits, tipos,
funciones y clausuras.

En el **capítulo 21** completaremos un proyecto: ¡implementaremos un servidor
web multihilo de bajo nivel!

Por último, algunos apéndices contienen información útil sobre el lenguaje en un
formato más parecido a una referencia. El **apéndice A** cubre las palabras
clave de Rust, el **apéndice B** cubre los operadores y símbolos de Rust, el
**apéndice C** cubre los traits derivables que proporciona la biblioteca
estándar, el **apéndice D** cubre algunas herramientas de desarrollo útiles y el
**apéndice E** explica las ediciones de Rust. En el **apéndice F** encontrarás
traducciones del libro, y en el **apéndice G** veremos cómo se crea Rust y qué
es el Rust _nightly_.

No hay una forma incorrecta de leer este libro: si quieres saltar hacia
adelante, ¡adelante! Puede que tengas que volver a capítulos anteriores si
encuentras alguna confusión. Pero haz lo que mejor te funcione.

<span id="ferris"></span>

Una parte importante del proceso de aprender Rust es aprender a leer los
mensajes de error que muestra el compilador: te guiarán hacia código que
funciona. Por ello, incluiremos muchos ejemplos que no compilan junto con el
mensaje de error que el compilador te mostrará en cada situación. Ten en cuenta
que, si introduces y ejecutas un ejemplo al azar, ¡puede que no compile!
Asegúrate de leer el texto que lo rodea para ver si el ejemplo que intentas
ejecutar está pensado para producir un error. En la mayoría de las situaciones,
te guiaremos hacia la versión correcta de cualquier código que no compile.
Ferris también te ayudará a distinguir el código que no está pensado para
funcionar:

| Ferris                                                                                                           | Significado                                      |
| ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| <img src="img/ferris/does_not_compile.svg" class="ferris-explain" alt="Ferris con un signo de interrogación"/>   | ¡Este código no compila!                         |
| <img src="img/ferris/panics.svg" class="ferris-explain" alt="Ferris con las manos levantadas"/>                  | ¡Este código provoca un *panic* (pánico)!        |
| <img src="img/ferris/not_desired_behavior.svg" class="ferris-explain" alt="Ferris con una pinza levantada, encogiéndose de hombros"/> | Este código no produce el comportamiento deseado. |

En la mayoría de las situaciones, te guiaremos hacia la versión correcta de
cualquier código que no compile.

## Código fuente {#source-code}

Los archivos fuente a partir de los cuales se genera este libro se encuentran en
[GitHub][book].

[book]: https://github.com/rust-lang/book/tree/main/src
