# Escribir pruebas automatizadas {#writing-automated-tests}

En su ensayo de 1972 «The Humble Programmer», Edsger W. Dijkstra dijo que «las
pruebas de programas pueden ser una forma muy eficaz de mostrar la presencia de
errores, pero son irremediablemente inadecuadas para mostrar su ausencia». ¡Eso
no significa que no debamos intentar probar todo lo que podamos!

La _corrección_ de nuestros programas es la medida en que nuestro código hace lo
que pretendemos que haga. Rust está diseñado con un gran interés por la
corrección de los programas, pero la corrección es compleja y no es fácil de
demostrar. El sistema de tipos de Rust asume una gran parte de esta carga, pero
el sistema de tipos no puede detectarlo todo. Por ello, Rust incluye soporte
para escribir pruebas automatizadas de software.

Supongamos que escribimos una función `add_two` que suma 2 al número que se le
pase. La firma de esta función acepta un entero como parámetro y devuelve un
entero como resultado. Cuando implementamos y compilamos esa función, Rust
realiza todas las comprobaciones de tipos y de préstamos que has aprendido hasta
ahora para asegurarse de que, por ejemplo, no pasamos un valor `String` ni una
referencia no válida a esta función. Pero Rust _no puede_ comprobar que esta
función hará exactamente lo que pretendemos, que es devolver el parámetro más 2
en lugar de, por ejemplo, el parámetro más 10 o el parámetro menos 50. Ahí es
donde entran las pruebas.

Podemos escribir pruebas que afirmen, por ejemplo, que cuando pasamos `3` a la
función `add_two`, el valor devuelto es `5`. Podemos ejecutar estas pruebas
siempre que hagamos cambios en nuestro código para asegurarnos de que el
comportamiento correcto existente no ha cambiado.

Probar es una habilidad compleja: aunque no podemos cubrir en un solo capítulo
todos los detalles sobre cómo escribir buenas pruebas, en este capítulo
analizaremos la mecánica de las herramientas de prueba de Rust. Hablaremos de
las anotaciones y macros disponibles al escribir pruebas, del comportamiento
predeterminado y las opciones que se ofrecen para ejecutarlas, y de cómo
organizar las pruebas en pruebas unitarias y pruebas de integración.
