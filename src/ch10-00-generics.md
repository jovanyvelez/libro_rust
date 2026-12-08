# Tipos genéricos, traits y tiempos de vida {#generic-types-traits-and-lifetimes}

Todos los lenguajes de programación tienen herramientas para manejar de forma
eficaz la duplicación de conceptos. En Rust, una de esas herramientas son los
_genéricos_ (*generics*): sustitutos abstractos de tipos concretos u otras
propiedades. Podemos expresar el comportamiento de los genéricos, o cómo se
relacionan con otros genéricos, sin saber qué ocupará su lugar cuando se compile
y se ejecute el código.

Las funciones pueden recibir parámetros de algún tipo genérico, en lugar de un
tipo concreto como `i32` o `String`, del mismo modo que reciben parámetros con
valores desconocidos para ejecutar el mismo código con varios valores concretos.
De hecho, ya usamos genéricos en el capítulo 6 con `Option<T>`, en el capítulo 8
con `Vec<T>` y `HashMap<K, V>`, y en el capítulo 9 con `Result<T, E>`. En este
capítulo, ¡explorarás cómo definir tus propios tipos, funciones y métodos con
genéricos!

Primero, repasaremos cómo extraer una función para reducir la duplicación de
código. Después, usaremos la misma técnica para crear una función genérica a
partir de dos funciones que solo difieren en los tipos de sus parámetros. También
explicaremos cómo usar tipos genéricos en definiciones de estructuras y
enumeraciones.

Luego, aprenderás a usar traits para definir comportamiento de forma genérica.
Puedes combinar traits con tipos genéricos para restringir un tipo genérico de
modo que acepte solo aquellos tipos que tienen un comportamiento determinado, en
lugar de cualquier tipo.

Por último, hablaremos de los _tiempos de vida_ (*lifetimes*): una variedad de
genéricos que proporcionan al compilador información sobre cómo se relacionan las
referencias entre sí. Los tiempos de vida nos permiten dar al compilador
suficiente información sobre los valores prestados para que pueda garantizar que
las referencias serán válidas en más situaciones de las que podría sin nuestra
ayuda.

## Eliminar la duplicación extrayendo una función {#removing-duplication-by-extracting-a-function}

Los genéricos nos permiten reemplazar tipos específicos por un marcador de
posición que representa varios tipos, y así eliminar la duplicación de código.
Antes de sumergirnos en la sintaxis de los genéricos, veamos primero cómo
eliminar la duplicación sin recurrir a tipos genéricos: extrayendo una función
que reemplaza valores específicos por un marcador de posición que representa
varios valores. Después, ¡aplicaremos la misma técnica para extraer una función
genérica! Al ver cómo reconocer código duplicado que puedes extraer en una
función, empezarás a reconocer código duplicado que puede usar genéricos.

Empezaremos con el breve programa del listado 10-1, que encuentra el número más
grande de una lista.

<Listing number="10-1" file-name="src/main.rs" caption="Encontrar el número más grande en una lista de números">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-01/src/main.rs:here}}
```

</Listing>

Almacenamos una lista de enteros en la variable `number_list` y colocamos una
referencia al primer número de la lista en una variable llamada `largest`.
Después, recorremos todos los números de la lista y, si el número actual es mayor
que el número almacenado en `largest`, reemplazamos la referencia de esa
variable. Sin embargo, si el número actual es menor o igual que el número más
grande visto hasta ahora, la variable no cambia y el código pasa al siguiente
número de la lista. Tras considerar todos los números de la lista, `largest`
debería referirse al número más grande, que en este caso es 100.

Ahora tenemos la tarea de encontrar el número más grande en dos listas de
números distintas. Para ello, podemos optar por duplicar el código del listado
10-1 y usar la misma lógica en dos lugares distintos del programa, como se
muestra en el listado 10-2.

<Listing number="10-2" file-name="src/main.rs" caption="Código para encontrar el número más grande en *dos* listas de números">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-02/src/main.rs}}
```

</Listing>

Aunque este código funciona, duplicar código es tedioso y propenso a errores.
Además, tenemos que acordarnos de actualizar el código en varios lugares cuando
queremos cambiarlo.

Para eliminar esta duplicación, crearemos una abstracción definiendo una función
que opere con cualquier lista de enteros que se le pase como parámetro. Esta
solución hace que nuestro código sea más claro y nos permite expresar de forma
abstracta el concepto de encontrar el número más grande de una lista.

En el listado 10-3, extraemos el código que encuentra el número más grande en una
función llamada `largest`. Después, llamamos a la función para encontrar el
número más grande en las dos listas del listado 10-2. También podríamos usar la
función con cualquier otra lista de valores `i32` que tengamos en el futuro.

<Listing number="10-3" file-name="src/main.rs" caption="Código abstraído para encontrar el número más grande en dos listas">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-03/src/main.rs:here}}
```

</Listing>

La función `largest` tiene un parámetro llamado `list`, que representa cualquier
*slice* (porción) concreto de valores `i32` que podamos pasar a la función. Como
resultado, cuando llamamos a la función, el código se ejecuta con los valores
específicos que le pasamos.

En resumen, estos son los pasos que seguimos para cambiar el código del listado
10-2 al listado 10-3:

1. Identificar el código duplicado.
1. Extraer el código duplicado en el cuerpo de la función y especificar las
   entradas y los valores de retorno de ese código en la firma de la función.
1. Actualizar las dos instancias de código duplicado para que llamen a la función
   en su lugar.

A continuación, usaremos estos mismos pasos con genéricos para reducir la
duplicación de código. Del mismo modo que el cuerpo de la función puede operar
con una `list` abstracta en lugar de con valores específicos, los genéricos
permiten que el código opere con tipos abstractos.

Por ejemplo, supongamos que tenemos dos funciones: una que encuentra el elemento
más grande en un slice de valores `i32` y otra que encuentra el elemento más
grande en un slice de valores `char`. ¿Cómo eliminaríamos esa duplicación? ¡Vamos
a averiguarlo!
