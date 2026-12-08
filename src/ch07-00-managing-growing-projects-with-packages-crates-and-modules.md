<!-- Old headings. Do not remove or links may break. -->

<a id="managing-growing-projects-with-packages-crates-and-modules"></a>

# Paquetes, crates y módulos {#packages-crates-and-modules}

A medida que escribas programas grandes, organizar tu código será cada vez más
importante. Al agrupar funcionalidad relacionada y separar el código según sus
características, aclararás dónde encontrar el código que implementa una
determinada característica y a dónde acudir para cambiar su funcionamiento.

Los programas que hemos escrito hasta ahora han estado en un solo módulo dentro
de un solo archivo. Cuando un proyecto crece, deberías organizar el código
dividiéndolo en varios módulos y, después, en varios archivos. Un paquete puede
contener varios crates binarios y, opcionalmente, un crate de biblioteca. A
medida que un paquete crece, puedes extraer partes en crates separados que se
convierten en dependencias externas. Este capítulo abarca todas estas técnicas.
Para proyectos muy grandes que constan de un conjunto de paquetes
interrelacionados que evolucionan juntos, Cargo proporciona los espacios de
trabajo (*workspaces*), de los que hablaremos en [«Espacios de trabajo de
Cargo»][workspaces]<!-- ignore --> en el capítulo 14.

También hablaremos de encapsular los detalles de implementación, lo que te
permite reutilizar código en un nivel superior: una vez que hayas implementado
una operación, otro código puede llamar a tu código a través de su interfaz
pública sin tener que saber cómo funciona la implementación. La forma en que
escribes el código define qué partes son públicas para que otro código las use y
qué partes son detalles de implementación privados que te reservas el derecho de
cambiar. Esta es otra forma de limitar la cantidad de detalles que tienes que
mantener en la cabeza.

Un concepto relacionado es el ámbito: el contexto anidado en el que se escribe
el código tiene un conjunto de nombres que se definen como «en el ámbito». Al
leer, escribir y compilar código, tanto quienes programan como los compiladores
necesitan saber si un nombre concreto en un punto concreto se refiere a una
variable, una función, una estructura, una enumeración, un módulo, una constante
u otro elemento, y qué significa ese elemento. Puedes crear ámbitos y cambiar
qué nombres están dentro o fuera de ellos. No puede haber dos elementos con el
mismo nombre en el mismo ámbito; existen herramientas para resolver los
conflictos de nombres.

Rust tiene varias características que te permiten gestionar la organización de
tu código, lo que incluye qué detalles se exponen, qué detalles son privados y
qué nombres están en cada ámbito de tus programas. Estas características, a las
que en ocasiones se hace referencia colectivamente como el _sistema de módulos_,
incluyen:

* **Paquetes**: una característica de Cargo que te permite compilar, probar y
  compartir crates.
* **Crates**: un árbol de módulos que produce una biblioteca o un ejecutable.
* **Módulos y `use`**: te permiten controlar la organización, el ámbito y la
  privacidad de las rutas.
* **Rutas**: una forma de nombrar un elemento, como una estructura, una función
  o un módulo.

En este capítulo, veremos todas estas características, analizaremos cómo
interactúan y explicaremos cómo usarlas para gestionar el ámbito. Al final,
deberías tener una comprensión sólida del sistema de módulos y ser capaz de
trabajar con ámbitos como un profesional.

[workspaces]: ch14-03-cargo-workspaces.html
