# Manejo de errores {#error-handling}

Los errores son una realidad ineludible en el software, así que Rust tiene
varias características para manejar situaciones en las que algo sale mal. En
muchos casos, Rust exige que reconozcas la posibilidad de que se produzca un
error y que tomes alguna medida antes de que tu código compile. Este requisito
hace que tu programa sea más robusto, ya que garantiza que descubrirás los
errores y los manejarás adecuadamente antes de poner tu código en producción.

Rust agrupa los errores en dos categorías principales: errores recuperables e
irrecuperables. En el caso de un _error recuperable_, como un error de _archivo
no encontrado_, lo más probable es que solo queramos informar del problema a la
persona usuaria y reintentar la operación. Los _errores irrecuperables_ siempre
son síntomas de errores de programación, como intentar acceder a una ubicación
más allá del final de un array, así que queremos detener el programa de
inmediato.

La mayoría de los lenguajes no distinguen entre estos dos tipos de errores y
manejan ambos de la misma forma, mediante mecanismos como las excepciones. Rust
no tiene excepciones. En su lugar, tiene el tipo `Result<T, E>` para los errores
recuperables y la macro `panic!`, que detiene la ejecución cuando el programa se
encuentra con un error irrecuperable. Este capítulo comienza explicando cómo
llamar a `panic!` y después habla de cómo devolver valores `Result<T, E>`.
Además, exploraremos algunas consideraciones para decidir si conviene intentar
recuperarse de un error o detener la ejecución.
