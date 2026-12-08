## Rutas para referirse a un elemento del árbol de módulos {#paths-for-referring-to-an-item-in-the-module-tree}

Para indicar a Rust dónde encontrar un elemento en un árbol de módulos, usamos
una ruta del mismo modo que usamos una ruta al navegar por un sistema de
archivos. Para llamar a una función, necesitamos conocer su ruta.

Una ruta puede adoptar dos formas:

- Una _ruta absoluta_ es la ruta completa que comienza en la raíz de un crate;
  para el código de un crate externo, la ruta absoluta empieza por el nombre del
  crate, y para el código del crate actual, empieza por el literal `crate`.
- Una _ruta relativa_ comienza en el módulo actual y usa `self`, `super` o un
  identificador del módulo actual.

Tanto las rutas absolutas como las relativas van seguidas de uno o más
identificadores separados por dos puntos dobles (`::`).

Volvamos al listado 7-1: supongamos que queremos llamar a la función
`add_to_waitlist`. Esto es lo mismo que preguntar: ¿cuál es la ruta de la
función `add_to_waitlist`? El listado 7-3 contiene el listado 7-1 con algunos
módulos y funciones eliminados.

Mostraremos dos formas de llamar a la función `add_to_waitlist` desde una nueva
función, `eat_at_restaurant`, definida en la raíz del crate. Estas rutas son
correctas, pero queda otro problema que impedirá que este ejemplo compile tal
como está. En un momento explicaremos por qué.

La función `eat_at_restaurant` forma parte de la API pública de nuestro crate de
biblioteca, así que la marcamos con la palabra clave `pub`. En la sección
[«Exponer rutas con la palabra clave `pub`»][pub]<!-- ignore --> entraremos en
más detalles sobre `pub`.

<Listing number="7-3" file-name="src/lib.rs" caption="Llamar a la función `add_to_waitlist` usando rutas absolutas y relativas">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-03/src/lib.rs}}
```

</Listing>

La primera vez que llamamos a la función `add_to_waitlist` en
`eat_at_restaurant`, usamos una ruta absoluta. La función `add_to_waitlist`
está definida en el mismo crate que `eat_at_restaurant`, lo que significa que
podemos usar la palabra clave `crate` para iniciar una ruta absoluta. Después
incluimos cada uno de los módulos sucesivos hasta llegar a `add_to_waitlist`.
Puedes imaginar un sistema de archivos con la misma estructura:
especificaríamos la ruta `/front_of_house/hosting/add_to_waitlist` para ejecutar
el programa `add_to_waitlist`; usar el nombre `crate` para comenzar desde la
raíz del crate es como usar `/` para comenzar desde la raíz del sistema de
archivos en tu shell.

La segunda vez que llamamos a `add_to_waitlist` en `eat_at_restaurant`, usamos
una ruta relativa. La ruta comienza por `front_of_house`, el nombre del módulo
definido en el mismo nivel del árbol de módulos que `eat_at_restaurant`. El
equivalente en el sistema de archivos sería usar la ruta
`front_of_house/hosting/add_to_waitlist`. Comenzar por un nombre de módulo
significa que la ruta es relativa.

Elegir entre una ruta relativa o absoluta es una decisión que tomarás según tu
proyecto, y depende de si es más probable que muevas el código que define los
elementos por separado o junto con el código que los usa. Por ejemplo, si
moviéramos el módulo `front_of_house` y la función `eat_at_restaurant` a un
módulo llamado `customer_experience`, tendríamos que actualizar la ruta absoluta
a `add_to_waitlist`, pero la ruta relativa seguiría siendo válida. Sin embargo,
si moviéramos la función `eat_at_restaurant` por separado a un módulo llamado
`dining`, la ruta absoluta a la llamada a `add_to_waitlist` seguiría igual, pero
habría que actualizar la ruta relativa. En general, preferimos especificar rutas
absolutas porque es más probable que queramos mover las definiciones de código y
las llamadas a elementos de forma independiente.

¡Intentemos compilar el listado 7-3 y averigüemos por qué todavía no compila!
Los errores que obtenemos se muestran en el listado 7-4.

<Listing number="7-4" caption="Errores del compilador al compilar el código del listado 7-3">

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-03/output.txt}}
```

</Listing>

Los mensajes de error dicen que el módulo `hosting` es privado. En otras
palabras, tenemos las rutas correctas para el módulo `hosting` y la función
`add_to_waitlist`, pero Rust no nos deja usarlas porque no tiene acceso a las
secciones privadas. En Rust, todos los elementos (funciones, métodos,
estructuras, enumeraciones, módulos y constantes) son privados respecto de los
módulos padre de forma predeterminada. Si quieres que un elemento como una
función o una estructura sea privado, lo colocas en un módulo.

Los elementos de un módulo padre no pueden usar los elementos privados de los
módulos hijo, pero los elementos de los módulos hijo sí pueden usar los
elementos de sus módulos antecesores. Esto se debe a que los módulos hijo
envuelven y ocultan sus detalles de implementación, pero pueden ver el contexto
en el que se definen. Para seguir con nuestra metáfora, piensa en las reglas de
privacidad como si fueran la trastienda de un restaurante: lo que ocurre allí
es privado para los clientes del restaurante, pero el personal directivo puede
ver y hacer todo en el restaurante que gestiona.

Rust eligió que el sistema de módulos funcionara así para que ocultar los
detalles internos de implementación sea lo predeterminado. De ese modo, sabes
qué partes del código interno puedes cambiar sin romper el código externo. Sin
embargo, Rust sí te da la opción de exponer partes internas del código de los
módulos hijo a los módulos antecesores externos usando la palabra clave `pub`
para hacer público un elemento.

### Exponer rutas con la palabra clave `pub` {#exposing-paths-with-the-pub-keyword}

Volvamos al error del listado 7-4 que nos decía que el módulo `hosting` es
privado. Queremos que la función `eat_at_restaurant` del módulo padre tenga
acceso a la función `add_to_waitlist` del módulo hijo, así que marcamos el
módulo `hosting` con la palabra clave `pub`, como se muestra en el listado 7-5.

<Listing number="7-5" file-name="src/lib.rs" caption="Declarar el módulo `hosting` como `pub` para usarlo desde `eat_at_restaurant`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-05/src/lib.rs:here}}
```

</Listing>

Por desgracia, el código del listado 7-5 sigue produciendo errores del
compilador, como se muestra en el listado 7-6.

<Listing number="7-6" caption="Errores del compilador al compilar el código del listado 7-5">

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-05/output.txt}}
```

</Listing>

¿Qué ocurrió? Añadir la palabra clave `pub` delante de `mod hosting` hace
público el módulo. Con este cambio, si podemos acceder a `front_of_house`,
podemos acceder a `hosting`. Pero el _contenido_ de `hosting` sigue siendo
privado; hacer público el módulo no hace público su contenido. La palabra clave
`pub` en un módulo solo permite que el código de sus módulos antecesores se
refiera a él, no que acceda a su código interno. Como los módulos son
contenedores, no podemos hacer gran cosa con solo hacer público el módulo;
tenemos que ir más allá y elegir hacer públicos también uno o más de los
elementos que hay dentro del módulo.

Los errores del listado 7-6 dicen que la función `add_to_waitlist` es privada.
Las reglas de privacidad se aplican a estructuras, enumeraciones, funciones y
métodos, además de a los módulos.

Hagamos también pública la función `add_to_waitlist` añadiendo la palabra clave
`pub` antes de su definición, como en el listado 7-7.

<Listing number="7-7" file-name="src/lib.rs" caption="Añadir la palabra clave `pub` a `mod hosting` y a `fn add_to_waitlist` nos permite llamar a la función desde `eat_at_restaurant`.">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-07/src/lib.rs:here}}
```

</Listing>

¡Ahora el código compilará! Para ver por qué añadir la palabra clave `pub` nos
permite usar estas rutas en `eat_at_restaurant` con respecto a las reglas de
privacidad, veamos las rutas absoluta y relativa.

En la ruta absoluta, comenzamos por `crate`, la raíz del árbol de módulos de
nuestro crate. El módulo `front_of_house` está definido en la raíz del crate.
Aunque `front_of_house` no es público, como la función `eat_at_restaurant` está
definida en el mismo módulo que `front_of_house` (es decir, `eat_at_restaurant`
y `front_of_house` son hermanos), podemos referirnos a `front_of_house` desde
`eat_at_restaurant`. Después viene el módulo `hosting`, marcado con `pub`.
Podemos acceder al módulo padre de `hosting`, así que podemos acceder a
`hosting`. Por último, la función `add_to_waitlist` está marcada con `pub`, y
podemos acceder a su módulo padre, ¡así que esta llamada a la función funciona!

En la ruta relativa, la lógica es la misma que en la ruta absoluta salvo por el
primer paso: en lugar de comenzar en la raíz del crate, la ruta comienza en
`front_of_house`. El módulo `front_of_house` está definido dentro del mismo
módulo que `eat_at_restaurant`, así que la ruta relativa que parte del módulo
en el que se define `eat_at_restaurant` funciona. Después, como `hosting` y
`add_to_waitlist` están marcados con `pub`, el resto de la ruta funciona, ¡y
esta llamada a la función es válida!

Si tienes previsto compartir tu crate de biblioteca para que otros proyectos
puedan usar tu código, tu API pública es tu contrato con quienes usan tu crate y
determina cómo pueden interactuar con tu código. Hay muchas consideraciones
sobre la gestión de cambios en tu API pública para que a las personas les
resulte más fácil depender de tu crate. Estas consideraciones quedan fuera del
alcance de este libro; si te interesa el tema, consulta las
[Directrices de la API de Rust][api-guidelines].

> #### Buenas prácticas para paquetes con un binario y una biblioteca {#best-practices-for-packages-with-a-binary-and-a-library}
>
> Mencionamos que un paquete puede contener tanto una raíz de crate binario en
> _src/main.rs_ como una raíz de crate de biblioteca en _src/lib.rs_, y ambos
> crates tendrán el nombre del paquete de forma predeterminada. Por lo general,
> los paquetes con este patrón, que contienen tanto una biblioteca como un crate
> binario, tendrán solo el código suficiente en el crate binario para iniciar un
> ejecutable que llame al código definido en el crate de biblioteca. Esto
> permite que otros proyectos se beneficien de la mayor parte de la
> funcionalidad que ofrece el paquete, ya que el código del crate de biblioteca
> se puede compartir.
>
> El árbol de módulos debe definirse en _src/lib.rs_. Después, cualquier
> elemento público se puede usar en el crate binario comenzando las rutas con
> el nombre del paquete. El crate binario se convierte en un usuario del crate
> de biblioteca, igual que un crate completamente externo usaría el crate de
> biblioteca: solo puede usar la API pública. Esto te ayuda a diseñar una buena
> API; no solo eres quien la crea, ¡también eres un cliente!
>
> En el [capítulo 12][ch12]<!-- ignore --> mostraremos esta práctica de
> organización con un programa de línea de comandos que contendrá tanto un
> crate binario como un crate de biblioteca.

### Iniciar rutas relativas con `super` {#starting-relative-paths-with-super}

Podemos construir rutas relativas que comiencen en el módulo padre, en lugar de
en el módulo actual o en la raíz del crate, usando `super` al principio de la
ruta. Esto es como iniciar una ruta del sistema de archivos con la sintaxis
`..`, que significa ir al directorio padre. Usar `super` nos permite referenciar
un elemento que sabemos que está en el módulo padre, lo que puede facilitar la
reorganización del árbol de módulos cuando el módulo está estrechamente
relacionado con el padre pero el padre podría trasladarse a otro lugar del
árbol de módulos algún día.

Considera el código del listado 7-8, que modela la situación en la que un chef
corrige un pedido incorrecto y se lo lleva personalmente al cliente. La función
`fix_incorrect_order`, definida en el módulo `back_of_house`, llama a la función
`deliver_order`, definida en el módulo padre, especificando la ruta a
`deliver_order` y comenzando con `super`.

<Listing number="7-8" file-name="src/lib.rs" caption="Llamar a una función usando una ruta relativa que comienza con `super`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-08/src/lib.rs}}
```

</Listing>

La función `fix_incorrect_order` está en el módulo `back_of_house`, así que
podemos usar `super` para ir al módulo padre de `back_of_house`, que en este
caso es `crate`, la raíz. Desde allí, buscamos `deliver_order` y la encontramos.
¡Éxito! Creemos que es probable que el módulo `back_of_house` y la función
`deliver_order` mantengan la misma relación entre sí y se muevan juntos si
decidimos reorganizar el árbol de módulos del crate. Por lo tanto, usamos
`super` para tener menos lugares donde actualizar el código en el futuro si
este código se traslada a un módulo diferente.

### Hacer públicas las estructuras y las enumeraciones {#making-structs-and-enums-public}

También podemos usar `pub` para designar estructuras y enumeraciones como
públicas, pero el uso de `pub` con estructuras y enumeraciones tiene algunos
detalles adicionales. Si usamos `pub` antes de la definición de una estructura,
hacemos pública la estructura, pero los campos de la estructura seguirán siendo
privados. Podemos hacer público o no cada campo según el caso. En el listado
7-9 hemos definido una estructura pública `back_of_house::Breakfast` con un
campo `toast` público pero un campo `seasonal_fruit` privado. Esto modela el
caso de un restaurante en el que el cliente puede elegir el tipo de pan que
acompaña a la comida, pero el chef decide qué fruta la acompaña según lo que
esté de temporada y en existencias. La fruta disponible cambia rápidamente, así
que los clientes no pueden elegirla ni siquiera ver qué fruta recibirán.

<Listing number="7-9" file-name="src/lib.rs" caption="Una estructura con algunos campos públicos y otros privados">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-09/src/lib.rs}}
```

</Listing>

Como el campo `toast` de la estructura `back_of_house::Breakfast` es público,
en `eat_at_restaurant` podemos escribir y leer el campo `toast` usando la
notación de punto. Observa que no podemos usar el campo `seasonal_fruit` en
`eat_at_restaurant`, porque `seasonal_fruit` es privado. ¡Prueba a descomentar
la línea que modifica el valor del campo `seasonal_fruit` para ver qué error
obtienes!

Además, ten en cuenta que, como `back_of_house::Breakfast` tiene un campo
privado, la estructura necesita proporcionar una función asociada pública que
construya una instancia de `Breakfast` (aquí la hemos llamado `summer`). Si
`Breakfast` no tuviera esa función, no podríamos crear una instancia de
`Breakfast` en `eat_at_restaurant`, porque no podríamos establecer el valor del
campo privado `seasonal_fruit` en `eat_at_restaurant`.

En cambio, si hacemos pública una enumeración, todas sus variantes pasan a ser
públicas. Solo necesitamos `pub` antes de la palabra clave `enum`, como se
muestra en el listado 7-10.

<Listing number="7-10" file-name="src/lib.rs" caption="Designar una enumeración como pública hace públicas todas sus variantes.">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-10/src/lib.rs}}
```

</Listing>

Como hemos hecho pública la enumeración `Appetizer`, podemos usar las variantes
`Soup` y `Salad` en `eat_at_restaurant`.

Las enumeraciones no son muy útiles a menos que sus variantes sean públicas;
sería molesto tener que anotar todas las variantes de una enumeración con `pub`
en cada caso, así que las variantes de las enumeraciones son públicas de forma
predeterminada. Las estructuras suelen ser útiles sin que sus campos sean
públicos, así que los campos de las estructuras siguen la regla general de que
todo es privado de forma predeterminada a menos que se anote con `pub`.

Hay una situación más relacionada con `pub` que no hemos cubierto, y es la
última característica del sistema de módulos: la palabra clave `use`. Primero
veremos `use` por sí sola y después mostraremos cómo combinar `pub` y `use`.

[pub]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#exposing-paths-with-the-pub-keyword
[api-guidelines]: https://rust-lang.github.io/api-guidelines/
[ch12]: ch12-00-an-io-project.html
