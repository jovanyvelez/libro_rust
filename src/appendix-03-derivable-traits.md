## Apéndice C: Traits derivables {#appendix-c-derivable-traits}

En varios lugares del libro hemos hablado del atributo `derive`, que puedes
aplicar a la definición de una estructura o una enumeración. El atributo
`derive` genera código que implementa un trait con su propia implementación
predeterminada en el tipo que has anotado con la sintaxis `derive`.

En este apéndice ofrecemos una referencia de todos los traits de la biblioteca
estándar que puedes usar con `derive`. Cada sección cubre:

- Qué operadores y métodos habilita derivar este trait
- Qué hace la implementación del trait proporcionada por `derive`
- Qué significa implementar el trait para el tipo
- Las condiciones en las que se permite o no implementar el trait
- Ejemplos de operaciones que requieren el trait

Si quieres un comportamiento distinto del que proporciona el atributo `derive`,
consulta la [documentación de la biblioteca estándar](../std/index.html)<!--
ignore --> de cada trait para obtener detalles sobre cómo implementarlos
manualmente.

Los traits enumerados aquí son los únicos definidos por la biblioteca estándar
que pueden implementarse en tus tipos con `derive`. Otros traits definidos en la
biblioteca estándar no tienen un comportamiento predeterminado sensato, así que
depende de ti implementarlos de la forma que tenga sentido para lo que intentas
lograr.

Un ejemplo de un trait que no se puede derivar es `Display`, que gestiona el
formato para el usuario final. Siempre deberías considerar la forma adecuada de
mostrar un tipo a quien use el programa. ¿Qué partes del tipo debería poder ver?
¿Qué partes le resultarían relevantes? ¿Qué formato de los datos le resultaría
más útil? El compilador de Rust no tiene esta información, así que no puede
proporcionarte un comportamiento predeterminado adecuado.

La lista de traits derivables que se ofrece en este apéndice no es exhaustiva:
las bibliotecas pueden implementar `derive` para sus propios traits, lo que hace
que la lista de traits con los que puedes usar `derive` sea realmente abierta.
Implementar `derive` implica usar una macro procedimental, que se trata en la
sección [«Macros `derive` personalizadas»][custom-derive-macros]<!-- ignore -->
del capítulo 20.

### `Debug` para la salida de quien programa {#debug-for-programmer-output}

El trait `Debug` habilita el formato de depuración en las cadenas de formato,
que indicas añadiendo `:?` dentro de los marcadores de posición `{}`.

El trait `Debug` te permite imprimir instancias de un tipo con fines de
depuración, de modo que tú y las demás personas que usen tu tipo podáis
inspeccionar una instancia en un momento concreto de la ejecución del programa.

El trait `Debug` es necesario, por ejemplo, para usar la macro `assert_eq!`.
Esta macro imprime los valores de las instancias dadas como argumentos si falla
la aserción de igualdad, para que quienes programan puedan ver por qué las dos
instancias no eran iguales.

### `PartialEq` y `Eq` para comparaciones de igualdad {#partialeq-and-eq-for-equality-comparisons}

El trait `PartialEq` te permite comparar instancias de un tipo para comprobar
la igualdad y habilita el uso de los operadores `==` y `!=`.

Derivar `PartialEq` implementa el método `eq`. Cuando se deriva `PartialEq` en
estructuras, dos instancias son iguales solo si _todos_ los campos son iguales,
y las instancias no son iguales si _algún_ campo no es igual. Cuando se deriva
en enumeraciones, cada variante es igual a sí misma y no es igual a las demás
variantes.

El trait `PartialEq` es necesario, por ejemplo, para usar la macro `assert_eq!`,
que necesita poder comparar dos instancias de un tipo para comprobar su
igualdad.

El trait `Eq` no tiene métodos. Su propósito es señalar que, para cada valor del
tipo anotado, el valor es igual a sí mismo. El trait `Eq` solo puede aplicarse a
tipos que también implementan `PartialEq`, aunque no todos los tipos que
implementan `PartialEq` pueden implementar `Eq`. Un ejemplo de esto son los
tipos de números de coma flotante: la implementación de los números de coma
flotante establece que dos instancias del valor «no es un número» (`NaN`) no son
iguales entre sí.

Un ejemplo de cuándo se necesita `Eq` es para las claves de un `HashMap<K, V>`,
de modo que el `HashMap<K, V>` pueda saber si dos claves son la misma.

### `PartialOrd` y `Ord` para comparaciones de orden {#partialord-and-ord-for-ordering-comparisons}

El trait `PartialOrd` te permite comparar instancias de un tipo con fines de
ordenación. Un tipo que implementa `PartialOrd` puede usarse con los operadores
`<`, `>`, `<=` y `>=`. Solo puedes aplicar el trait `PartialOrd` a tipos que
también implementan `PartialEq`.

Derivar `PartialOrd` implementa el método `partial_cmp`, que devuelve un
`Option<Ordering>` que será `None` cuando los valores dados no produzcan un
orden. Un ejemplo de un valor que no produce un orden, aunque la mayoría de los
valores de ese tipo puedan compararse, es el valor de coma flotante `NaN`.
Llamar a `partial_cmp` con cualquier número de coma flotante y el valor de coma
flotante `NaN` devolverá `None`.

Cuando se deriva en estructuras, `PartialOrd` compara dos instancias comparando
el valor de cada campo en el orden en que los campos aparecen en la definición
de la estructura. Cuando se deriva en enumeraciones, las variantes declaradas
antes en la definición de la enumeración se consideran menores que las variantes
enumeradas después.

El trait `PartialOrd` es necesario, por ejemplo, para el método `gen_range` del
crate `rand`, que genera un valor aleatorio en el rango especificado por una
expresión de rango.

El trait `Ord` te permite saber que, para dos valores cualesquiera del tipo
anotado, existirá un orden válido. El trait `Ord` implementa el método `cmp`,
que devuelve un `Ordering` en lugar de un `Option<Ordering>`, porque siempre
será posible un orden válido. Solo puedes aplicar el trait `Ord` a tipos que
también implementan `PartialOrd` y `Eq` (y `Eq` requiere `PartialEq`). Cuando se
deriva en estructuras y enumeraciones, `cmp` se comporta igual que la
implementación derivada de `partial_cmp` para `PartialOrd`.

Un ejemplo de cuándo se necesita `Ord` es al almacenar valores en un
`BTreeSet<T>`, una estructura de datos que almacena datos según el orden de
clasificación de los valores.

### `Clone` y `Copy` para duplicar valores {#clone-and-copy-for-duplicating-values}

El trait `Clone` te permite crear explícitamente una copia profunda de un valor,
y el proceso de duplicación puede implicar ejecutar código arbitrario y copiar
datos del montículo. Consulta la sección [«Interacción entre variables y datos:
clonación»][variables-and-data-interacting-with-clone]<!-- ignore --> del
capítulo 4 para obtener más información sobre `Clone`.

Derivar `Clone` implementa el método `clone`, que, cuando se implementa para
todo el tipo, llama a `clone` en cada una de las partes del tipo. Esto significa
que todos los campos o valores del tipo también deben implementar `Clone` para
derivar `Clone`.

Un ejemplo de cuándo se necesita `Clone` es al llamar al método `to_vec` en un
slice. El slice no posee las instancias del tipo que contiene, pero el vector
devuelto por `to_vec` necesitará poseer sus instancias, así que `to_vec` llama a
`clone` en cada elemento. Por lo tanto, el tipo almacenado en el slice debe
implementar `Clone`.

El trait `Copy` te permite duplicar un valor copiando únicamente los bits
almacenados en la pila; no se necesita código arbitrario. Consulta la sección
[«Datos solo en la pila: `Copy`»][stack-only-data-copy]<!-- ignore --> del
capítulo 4 para obtener más información sobre `Copy`.

El trait `Copy` no define ningún método para impedir que quienes programan
sobrecarguen esos métodos e infrinjan la suposición de que no se ejecuta código
arbitrario. De ese modo, todas las personas que programan pueden suponer que
copiar un valor será muy rápido.

Puedes derivar `Copy` en cualquier tipo cuyas partes implementen todas `Copy`.
Un tipo que implementa `Copy` también debe implementar `Clone`, porque un tipo
que implementa `Copy` tiene una implementación trivial de `Clone` que realiza la
misma tarea que `Copy`.

El trait `Copy` rara vez es necesario; los tipos que implementan `Copy` tienen
optimizaciones disponibles, lo que significa que no tienes que llamar a `clone`,
lo que hace que el código sea más conciso.

Todo lo posible con `Copy` también puedes lograrlo con `Clone`, pero el código
podría ser más lento o tener que usar `clone` en algunos lugares.

### `Hash` para asignar un valor a un valor de tamaño fijo {#hash-for-mapping-a-value-to-a-value-of-fixed-size}

El trait `Hash` te permite tomar una instancia de un tipo de tamaño arbitrario y
asignar esa instancia a un valor de tamaño fijo mediante una función hash.
Derivar `Hash` implementa el método `hash`. La implementación derivada del
método `hash` combina el resultado de llamar a `hash` en cada una de las partes
del tipo, lo que significa que todos los campos o valores también deben
implementar `Hash` para derivar `Hash`.

Un ejemplo de cuándo se necesita `Hash` es al almacenar claves en un
`HashMap<K, V>` para guardar datos de forma eficiente.

### `Default` para valores predeterminados {#default-for-default-values}

El trait `Default` te permite crear un valor predeterminado para un tipo.
Derivar `Default` implementa la función `default`. La implementación derivada de
la función `default` llama a la función `default` en cada parte del tipo, lo que
significa que todos los campos o valores del tipo también deben implementar
`Default` para derivar `Default`.

La función `Default::default` se usa con frecuencia junto con la sintaxis de
actualización de estructuras que se trata en la sección [«Crear instancias a
partir de otras instancias con la sintaxis de actualización de
estructuras»][creating-instances-from-other-instances-with-struct-update-syntax]<!--
ignore --> del capítulo 5. Puedes personalizar algunos campos de una estructura
y después establecer y usar un valor predeterminado para el resto de los campos
con `..Default::default()`.

El trait `Default` es necesario cuando usas el método `unwrap_or_default` en
instancias de `Option<T>`, por ejemplo. Si el `Option<T>` es `None`, el método
`unwrap_or_default` devolverá el resultado de `Default::default` para el tipo
`T` almacenado en el `Option<T>`.

[creating-instances-from-other-instances-with-struct-update-syntax]: ch05-01-defining-structs.html#creating-instances-from-other-instances-with-struct-update-syntax
[stack-only-data-copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
[variables-and-data-interacting-with-clone]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-clone
[custom-derive-macros]: ch20-05-macros.html#custom-derive-macros
