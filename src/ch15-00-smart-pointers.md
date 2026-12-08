# Punteros inteligentes {#smart-pointers}

Un puntero es un concepto general: una variable que contiene una dirección en
memoria. Esta dirección se refiere a algún otro dato o «apunta» a él. El tipo
de puntero más común en Rust es la referencia, que conociste en el capítulo 4.
Las referencias se indican con el símbolo `&` y toman prestado el valor al que
apuntan. No tienen ninguna capacidad especial aparte de referirse a datos, y no
tienen sobrecoste.

Los _punteros inteligentes_ (*smart pointers*), en cambio, son estructuras de
datos que actúan como un puntero pero que además tienen metadatos y capacidades
adicionales. El concepto de puntero inteligente no es exclusivo de Rust: los
punteros inteligentes se originaron en C++ y también existen en otros lenguajes.
Rust tiene varios punteros inteligentes definidos en la biblioteca estándar que
ofrecen funcionalidad más allá de la de las referencias. Para explorar el
concepto general, veremos un par de ejemplos diferentes de punteros inteligentes,
incluido un tipo de puntero inteligente con _conteo de referencias_ (*reference
counting*). Este puntero permite que los datos tengan varios propietarios: lleva
la cuenta del número de propietarios y, cuando no queda ninguno, limpia los
datos.

En Rust, con su concepto de propiedad y préstamo, hay una diferencia adicional
entre referencias y punteros inteligentes: mientras que las referencias solo
toman prestados los datos, en muchos casos los punteros inteligentes _poseen_
los datos a los que apuntan.

Los punteros inteligentes suelen implementarse con estructuras. A diferencia de
una estructura normal, los punteros inteligentes implementan los traits `Deref`
y `Drop`. El trait `Deref` permite que una instancia de la estructura del
puntero inteligente se comporte como una referencia, de modo que puedes escribir
tu código para que funcione tanto con referencias como con punteros
inteligentes. El trait `Drop` te permite personalizar el código que se ejecuta
cuando una instancia del puntero inteligente sale del ámbito. En este capítulo,
analizaremos ambos traits y mostraremos por qué son importantes para los punteros
inteligentes.

Dado que el patrón de puntero inteligente es un patrón de diseño general que se
usa con frecuencia en Rust, este capítulo no cubrirá todos los punteros
inteligentes que existen. Muchas bibliotecas tienen sus propios punteros
inteligentes, e incluso puedes escribir los tuyos. Cubriremos los punteros
inteligentes más comunes de la biblioteca estándar:

- `Box<T>`, para asignar valores en el montículo
- `Rc<T>`, un tipo con conteo de referencias que permite que un valor tenga
  varios propietarios
- `Ref<T>` y `RefMut<T>`, a los que se accede a través de `RefCell<T>`, un tipo
  que aplica las reglas de préstamo en tiempo de ejecución en lugar de en
  tiempo de compilación

Además, cubriremos el patrón de _mutabilidad interior_ (*interior mutability*),
en el que un tipo inmutable expone una API para mutar un valor interior. También
analizaremos los ciclos de referencias: cómo pueden provocar fugas de memoria y
cómo evitarlos.

¡Empecemos!
