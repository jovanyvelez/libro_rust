# Colecciones comunes {#common-collections}

La biblioteca estándar de Rust incluye varias estructuras de datos muy útiles
llamadas _colecciones_. La mayoría de los demás tipos de datos representan un
valor concreto, pero las colecciones pueden contener varios valores. A
diferencia de los tipos integrados de array y tupla, los datos a los que apuntan
estas colecciones se almacenan en el montículo, lo que significa que la cantidad
de datos no tiene que conocerse en tiempo de compilación y puede crecer o
reducirse mientras se ejecuta el programa. Cada tipo de colección tiene
capacidades y costes distintos, y elegir el adecuado para tu situación actual es
una habilidad que desarrollarás con el tiempo. En este capítulo, analizaremos
tres colecciones que se usan con mucha frecuencia en los programas Rust:

- Un _vector_ permite almacenar un número variable de valores uno junto a otro.
- Una _cadena de texto_ es una colección de caracteres. Ya hemos mencionado el
  tipo `String`, pero en este capítulo hablaremos de él en profundidad.
- Un _mapa hash_ permite asociar un valor con una clave específica. Es una
  implementación concreta de la estructura de datos más general llamada _mapa_.

Para obtener información sobre los demás tipos de colecciones que proporciona la
biblioteca estándar, consulta [la documentación][collections].

Analizaremos cómo crear y actualizar vectores, cadenas de texto y mapas hash, así
como qué hace especial a cada uno.

[collections]: ../std/collections/index.html
