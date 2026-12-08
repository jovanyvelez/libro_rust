# Características avanzadas {#advanced-features}

A estas alturas, ya has aprendido las partes de Rust que más se usan. Antes de
hacer un proyecto más, en el capítulo 21, veremos algunos aspectos del lenguaje
con los que quizá te encuentres de vez en cuando, pero que puede que no uses a
diario. Puedes usar este capítulo como referencia cuando te topes con algo que
no conozcas. Las características que se tratan aquí son útiles en situaciones
muy concretas. Aunque puede que no recurras a ellas con frecuencia, queremos
asegurarnos de que tengas una idea clara de todo lo que Rust tiene que ofrecer.

En este capítulo, vamos a ver:

- Rust `unsafe`: cómo renunciar a algunas de las garantías de Rust y asumir la
  responsabilidad de mantenerlas manualmente
- Traits avanzados: tipos asociados, parámetros de tipo predeterminados,
  sintaxis totalmente cualificada, supertraits y el patrón newtype en relación
  con los traits
- Tipos avanzados: más sobre el patrón newtype, los alias de tipo, el tipo never
  y los tipos de tamaño dinámico
- Funciones y clausuras avanzadas: punteros a función y cómo devolver clausuras
- Macros: formas de definir código que define más código en tiempo de
  compilación

¡Es un abanico de características de Rust con algo para todos los gustos!
¡Adentrémonos!
