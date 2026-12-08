## Implementar un patrón de diseño orientado a objetos {#implementing-an-object-oriented-design-pattern}

El _patrón de estado_ es un patrón de diseño orientado a objetos. El núcleo del
patrón es que definimos un conjunto de estados que un valor puede tener
internamente. Los estados se representan mediante un conjunto de _objetos de
estado_, y el comportamiento del valor cambia según su estado. Vamos a trabajar
con un ejemplo de una estructura de entrada de blog que tiene un campo para
guardar su estado, que será un objeto de estado del conjunto «borrador»,
«revisión» o «publicación».

Los objetos de estado comparten funcionalidad: en Rust, por supuesto, usamos
estructuras y traits en lugar de objetos y herencia. Cada objeto de estado es
responsable de su propio comportamiento y de controlar cuándo debe cambiar a
otro estado. El valor que contiene un objeto de estado no sabe nada sobre los
distintos comportamientos de los estados ni sobre cuándo hacer la transición
entre ellos.

La ventaja de usar el patrón de estado es que, cuando cambian los requisitos de
negocio del programa, no necesitaremos cambiar el código del valor que contiene
el estado ni el código que usa el valor. Solo tendremos que actualizar el código
dentro de uno de los objetos de estado para cambiar sus reglas o, quizá, añadir
más objetos de estado.

Primero, vamos a implementar el patrón de estado de una forma más tradicional
orientada a objetos. Después, usaremos un enfoque algo más natural en Rust.
Vamos a implementar paso a paso un flujo de trabajo de entradas de blog usando
el patrón de estado.

La funcionalidad final se verá así:

1. Una entrada de blog comienza como un borrador vacío.
1. Cuando el borrador está terminado, se solicita una revisión de la entrada.
1. Cuando se aprueba la entrada, se publica.
1. Solo las entradas de blog publicadas devuelven contenido para imprimir, de
   modo que las entradas no aprobadas no puedan publicarse por accidente.

Cualquier otro cambio que se intente en una entrada no debe tener efecto. Por
ejemplo, si intentamos aprobar una entrada de blog en borrador antes de haber
solicitado una revisión, la entrada debe seguir siendo un borrador sin publicar.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-traditional-object-oriented-attempt"></a>

### Intentar el estilo orientado a objetos tradicional {#attempting-traditional-object-oriented-style}

Hay infinitas formas de estructurar el código para resolver el mismo problema,
cada una con distintos compromisos. La implementación de esta sección se acerca
más a un estilo tradicional orientado a objetos, que se puede escribir en
Rust, pero no aprovecha algunas de las fortalezas de Rust. Más adelante,
mostraremos una solución diferente que sigue usando el patrón de diseño
orientado a objetos, pero que está estructurada de una forma que puede resultar
menos familiar para quienes programan con experiencia en orientación a objetos.
Compararemos las dos soluciones para ver los compromisos que implica diseñar
código Rust de forma distinta al código de otros lenguajes.

El listado 18-11 muestra este flujo de trabajo en forma de código: es un ejemplo
de uso de la API que implementaremos en un crate de biblioteca llamado `blog`.
Todavía no compilará porque no hemos implementado el crate `blog`.

<Listing number="18-11" file-name="src/main.rs" caption="Código que demuestra el comportamiento que queremos que tenga nuestro crate `blog`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-11/src/main.rs:all}}
```

</Listing>

Queremos permitir al usuario crear una nueva entrada de blog en borrador con
`Post::new`. Queremos permitir que se añada texto a la entrada de blog. Si
intentamos obtener el contenido de la entrada de inmediato, antes de la
aprobación, no deberíamos obtener ningún texto, porque la entrada sigue siendo
un borrador. Hemos añadido `assert_eq!` en el código con fines de demostración.
Una prueba unitaria excelente para esto sería comprobar que el método `content`
de una entrada de blog en borrador devuelve una cadena vacía, pero no vamos a
escribir pruebas para este ejemplo.

A continuación, queremos ofrecer la posibilidad de solicitar una revisión de la
entrada, y queremos que `content` devuelva una cadena vacía mientras esperamos
la revisión. Cuando la entrada reciba la aprobación, debe publicarse, lo que
significa que el texto de la entrada se devolverá cuando se llame a `content`.

Observa que el único tipo del crate con el que interactuamos es el tipo `Post`.
Este tipo usará el patrón de estado y contendrá un valor que será uno de los
tres objetos de estado que representan los distintos estados en los que puede
estar una entrada: borrador, revisión o publicación. El cambio de un estado a
otro se gestionará internamente dentro del tipo `Post`. Los estados cambian en
respuesta a los métodos que los usuarios de nuestra biblioteca invocan sobre la
instancia de `Post`, pero los usuarios no tienen que gestionar los cambios de
estado directamente. Además, los usuarios no pueden equivocarse con los estados,
por ejemplo, publicando una entrada antes de que se haya revisado.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-post-and-creating-a-new-instance-in-the-draft-state"></a>

#### Definir `Post` y crear una instancia nueva {#defining-post-and-creating-a-new-instance}

¡Empecemos con la implementación de la biblioteca! Sabemos que necesitamos una
estructura `Post` pública que contenga algo de contenido, así que empezaremos
con la definición de la estructura y una función asociada pública `new` para
crear una instancia de `Post`, como se muestra en el listado 18-12. También
crearemos un trait `State` privado que definirá el comportamiento que deben
tener todos los objetos de estado de un `Post`.

Luego, `Post` contendrá un objeto trait de tipo `Box<dyn State>` dentro de un
`Option<T>` en un campo privado llamado `state` para guardar el objeto de
estado. Verás por qué `Option<T>` es necesario en un momento.

<Listing number="18-12" file-name="src/lib.rs" caption="Definición de una estructura `Post` y una función `new` que crea una nueva instancia de `Post`, un trait `State` y una estructura `Draft`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-12/src/lib.rs}}
```

</Listing>

El trait `State` define el comportamiento compartido por los distintos estados
de la entrada. Los objetos de estado son `Draft`, `PendingReview` y `Published`,
y todos implementarán el trait `State`. Por ahora, el trait no tiene ningún
método, y empezaremos definiendo solo el estado `Draft`, porque es el estado en
el que queremos que empiece una entrada.

Cuando creamos un nuevo `Post`, establecemos su campo `state` en un valor `Some`
que contiene un `Box`. Este `Box` apunta a una nueva instancia de la estructura
`Draft`. Esto garantiza que, siempre que creemos una nueva instancia de `Post`,
empezará como borrador. Como el campo `state` de `Post` es privado, ¡no hay forma
de crear un `Post` en ningún otro estado! En la función `Post::new`,
establecemos el campo `content` en un `String` nuevo y vacío.

#### Almacenar el texto del contenido de la entrada {#storing-the-text-of-the-post-content}

Vimos en el listado 18-11 que queremos poder llamar a un método llamado
`add_text` y pasarle un `&str` que luego se añada como contenido de texto de la
entrada de blog. Lo implementamos como un método, en lugar de exponer el campo
`content` como `pub`, para que más adelante podamos implementar un método que
controle cómo se leen los datos del campo `content`. El método `add_text` es
bastante sencillo, así que añadamos la implementación del listado 18-13 al
bloque `impl Post`.

<Listing number="18-13" file-name="src/lib.rs" caption="Implementar el método `add_text` para añadir texto al `content` de una entrada">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-13/src/lib.rs:here}}
```

</Listing>

El método `add_text` toma una referencia mutable a `self` porque estamos
modificando la instancia de `Post` sobre la que llamamos a `add_text`. Luego
llamamos a `push_str` sobre el `String` de `content` y pasamos el argumento
`text` para añadirlo al `content` guardado. Este comportamiento no depende del
estado en el que esté la entrada, así que no forma parte del patrón de estado.
El método `add_text` no interactúa en absoluto con el campo `state`, pero forma
parte del comportamiento que queremos admitir.

<!-- Old headings. Do not remove or links may break. -->

<a id="ensuring-the-content-of-a-draft-post-is-empty"></a>

#### Asegurar que el contenido de una entrada en borrador esté vacío {#ensuring-that-the-content-of-a-draft-post-is-empty}

Incluso después de haber llamado a `add_text` y haber añadido algo de contenido
a nuestra entrada, seguimos queriendo que el método `content` devuelva un slice
de cadena vacío, porque la entrada sigue en el estado de borrador, como muestra
el primer `assert_eq!` del listado 18-11. Por ahora, implementemos el método
`content` con lo más simple que cumpla este requisito: devolver siempre un slice
de cadena vacío. Cambiaremos esto más adelante, cuando implementemos la
capacidad de cambiar el estado de una entrada para que se pueda publicar. Hasta
ahora, las entradas solo pueden estar en el estado de borrador, así que el
contenido de la entrada siempre debe estar vacío. El listado 18-14 muestra esta
implementación, que sirve como marcador de posición.

<Listing number="18-14" file-name="src/lib.rs" caption="Añadir una implementación de marcador de posición para el método `content` en `Post` que siempre devuelve un slice de cadena vacío">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-14/src/lib.rs:here}}
```

</Listing>

Con este método `content` añadido, todo el código del listado 18-11 hasta el
primer `assert_eq!` funciona como se espera.

<!-- Old headings. Do not remove or links may break. -->

<a id="requesting-a-review-of-the-post-changes-its-state"></a>
<a id="requesting-a-review-changes-the-posts-state"></a>

#### Solicitar una revisión, lo que cambia el estado de la entrada {#requesting-a-review-which-changes-the-posts-state}

A continuación, necesitamos añadir funcionalidad para solicitar una revisión de
una entrada, lo que debe cambiar su estado de `Draft` a `PendingReview`. El
listado 18-15 muestra este código.

<Listing number="18-15" file-name="src/lib.rs" caption="Implementar los métodos `request_review` en `Post` y en el trait `State`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-15/src/lib.rs:here}}
```

</Listing>

Le damos a `Post` un método público llamado `request_review` que tomará una
referencia mutable a `self`. Luego llamamos a un método interno
`request_review` sobre el estado actual de `Post`, y este segundo método
`request_review` consume el estado actual y devuelve un estado nuevo.

Añadimos el método `request_review` al trait `State`; todos los tipos que
implementen el trait ahora tendrán que implementar el método `request_review`.
Ten en cuenta que, en lugar de tener `self`, `&self` o `&mut self` como primer
parámetro del método, tenemos `self: Box<Self>`. Esta sintaxis significa que el
método solo es válido cuando se llama sobre un `Box` que contiene el tipo. Esta
sintaxis toma la propiedad de `Box<Self>`, lo que invalida el estado anterior
para que el valor de estado del `Post` pueda transformarse en un estado nuevo.

Para consumir el estado anterior, el método `request_review` necesita tomar la
propiedad del valor de estado. Aquí es donde entra el `Option` del campo `state`
de `Post`: llamamos al método `take` para sacar el valor `Some` del campo `state`
y dejar un `None` en su lugar, porque Rust no permite tener campos sin
inicializar en las estructuras. Esto nos permite mover el valor de `state` fuera
de `Post` en lugar de tomarlo prestado. Luego, establecemos el valor de `state`
de la entrada en el resultado de esta operación.

Necesitamos establecer `state` en `None` temporalmente, en lugar de establecerlo
directamente con código como
`self.state = self.state.request_review();`, para obtener la propiedad del valor
`state`. Esto garantiza que `Post` no pueda usar el valor anterior de `state`
después de que lo hayamos transformado en un estado nuevo.

El método `request_review` de `Draft` devuelve, dentro de un `Box`, una nueva
instancia de la estructura `PendingReview`, que representa el estado cuando una
entrada está esperando una revisión. La estructura `PendingReview` también
implementa el método `request_review`, pero no hace ninguna transformación. En
cambio, se devuelve a sí misma, porque cuando solicitamos una revisión de una
entrada que ya está en el estado `PendingReview`, debe permanecer en el estado
`PendingReview`.

Ahora podemos empezar a ver las ventajas del patrón de estado: el método
`request_review` de `Post` es el mismo independientemente de su valor de
`state`. Cada estado es responsable de sus propias reglas.

Dejaremos el método `content` de `Post` como está, devolviendo un slice de
cadena vacío. Ahora podemos tener un `Post` tanto en el estado `PendingReview`
como en el estado `Draft`, pero queremos el mismo comportamiento en el estado
`PendingReview`. ¡El listado 18-11 ahora funciona hasta la segunda llamada a
`assert_eq!`!

<!-- Old headings. Do not remove or links may break. -->

<a id="adding-the-approve-method-that-changes-the-behavior-of-content"></a>
<a id="adding-approve-to-change-the-behavior-of-content"></a>

#### Añadir `approve` para cambiar el comportamiento de `content` {#adding-approve-to-change-contents-behavior}

El método `approve` será similar al método `request_review`: establecerá `state`
en el valor que el estado actual indique que debe tener cuando se apruebe ese
estado, como se muestra en el listado 18-16.

<Listing number="18-16" file-name="src/lib.rs" caption="Implementar el método `approve` en `Post` y en el trait `State`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-16/src/lib.rs:here}}
```

</Listing>

Añadimos el método `approve` al trait `State` y creamos una nueva estructura que
implementa `State`: el estado `Published`.

De forma similar a como funciona `request_review` en `PendingReview`, si
llamamos al método `approve` sobre un `Draft`, no tendrá efecto, porque `approve`
devolverá `self`. Cuando llamamos a `approve` sobre `PendingReview`, devuelve,
dentro de un `Box`, una nueva instancia de la estructura `Published`. La
estructura `Published` implementa el trait `State` y, tanto para el método
`request_review` como para el método `approve`, se devuelve a sí misma, porque
la entrada debe permanecer en el estado `Published` en esos casos.

Ahora necesitamos actualizar el método `content` de `Post`. Queremos que el
valor devuelto por `content` dependa del estado actual del `Post`, así que
haremos que `Post` delegue en un método `content` definido en su `state`, como
se muestra en el listado 18-17.

<Listing number="18-17" file-name="src/lib.rs" caption="Actualizar el método `content` de `Post` para delegar en un método `content` de `State`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-17/src/lib.rs:here}}
```

</Listing>

Como el objetivo es mantener todas estas reglas dentro de las estructuras que
implementan `State`, llamamos a un método `content` sobre el valor de `state` y
pasamos la instancia de la entrada (es decir, `self`) como argumento. Luego
devolvemos el valor que se obtiene al usar el método `content` sobre el valor de
`state`.

Llamamos al método `as_ref` sobre el `Option` porque queremos una referencia al
valor dentro del `Option`, en lugar de la propiedad del valor. Como `state` es
un `Option<Box<dyn State>>`, cuando llamamos a `as_ref`, se devuelve un
`Option<&Box<dyn State>>`. Si no llamáramos a `as_ref`, obtendríamos un error,
porque no podemos mover `state` fuera del `&self` prestado del parámetro de la
función.

Luego llamamos al método `unwrap`, que nunca provocará un panic, porque los
métodos de `Post` garantizan que `state` siempre contendrá un valor `Some` cuando
esos métodos terminen. Este es uno de los casos de los que hablamos en la
sección [«Cuando tienes más información que el
compilador»][more-info-than-rustc]<!-- ignore --> del capítulo 9, cuando sabemos
que un valor `None` nunca es posible, aunque el compilador no sea capaz de
entenderlo.

En este punto, cuando llamamos a `content` sobre el `&Box<dyn State>`, la
coerción de desreferencia se aplicará al `&` y al `Box`, de modo que el método
`content` se llamará finalmente sobre el tipo que implementa el trait `State`.
Eso significa que debemos añadir `content` a la definición del trait `State`, y
ahí es donde pondremos la lógica sobre qué contenido devolver según el estado
que tengamos, como se muestra en el listado 18-18.

<Listing number="18-18" file-name="src/lib.rs" caption="Añadir el método `content` al trait `State`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-18/src/lib.rs:here}}
```

</Listing>

Añadimos una implementación predeterminada para el método `content` que devuelve
un slice de cadena vacío. Eso significa que no necesitamos implementar `content`
en las estructuras `Draft` y `PendingReview`. La estructura `Published`
sobrescribirá el método `content` y devolverá el valor de `post.content`. Que el
método `content` de `State` determine el contenido del `Post` resulta cómodo,
pero difumina los límites entre la responsabilidad de `State` y la
responsabilidad de `Post`.

Ten en cuenta que necesitamos anotaciones de tiempo de vida en este método, como
comentamos en el capítulo 10. Tomamos una referencia a un `post` como argumento
y devolvemos una referencia a parte de ese `post`, así que el tiempo de vida de
la referencia devuelta está relacionado con el tiempo de vida del argumento
`post`.

Y ya está: ¡todo el listado 18-11 funciona ahora! Hemos implementado el patrón
de estado con las reglas del flujo de trabajo de la entrada de blog. La lógica
relacionada con las reglas vive en los objetos de estado, en lugar de estar
dispersa por todo `Post`.

> ### ¿Por qué no una enumeración? {#why-not-an-enum}
>
> Quizá te hayas preguntado por qué no usamos una enumeración con los distintos
> estados posibles de la entrada como variantes. Sin duda es una solución
> posible; ¡pruébala y compara los resultados finales para ver cuál prefieres!
> Una desventaja de usar una enumeración es que cada lugar que compruebe el
> valor de la enumeración necesitará una expresión `match` o algo similar para
> manejar todas las variantes posibles. Esto podría volverse más repetitivo que
> esta solución con objetos trait.

<!-- Old headings. Do not remove or links may break. -->

<a id="trade-offs-of-the-state-pattern"></a>

#### Evaluar el patrón de estado {#evaluating-the-state-pattern}

Hemos demostrado que Rust puede implementar el patrón de estado orientado a
objetos para encapsular los distintos tipos de comportamiento que debe tener una
entrada en cada estado. Los métodos de `Post` no saben nada sobre los distintos
comportamientos. Debido a la forma en que organizamos el código, solo tenemos
que mirar en un lugar para conocer las distintas formas en que puede comportarse
una entrada publicada: la implementación del trait `State` en la estructura
`Published`.

Si creáramos una implementación alternativa que no usara el patrón de estado,
podríamos usar expresiones `match` en los métodos de `Post` o incluso en el
código de `main`, que comprueba el estado de la entrada y cambia el
comportamiento en esos lugares. Eso significaría que tendríamos que mirar en
varios lugares para entender todas las implicaciones de que una entrada esté en
el estado de publicación.

Con el patrón de estado, los métodos de `Post` y los lugares donde usamos `Post`
no necesitan expresiones `match`, y para añadir un estado nuevo solo tendríamos
que añadir una estructura nueva e implementar los métodos del trait en esa única
estructura, en un solo lugar.

La implementación que usa el patrón de estado es fácil de extender para añadir
más funcionalidad. Para ver la sencillez de mantener código que usa el patrón de
estado, prueba algunas de estas sugerencias:

- Añade un método `reject` que cambie el estado de la entrada de `PendingReview`
  de vuelta a `Draft`.
- Requiere dos llamadas a `approve` antes de que el estado pueda cambiar a
  `Published`.
- Permite que los usuarios añadan contenido de texto solo cuando una entrada esté
  en el estado `Draft`. Pista: haz que el objeto de estado se encargue de lo que
  pueda cambiar del contenido, pero no de modificar el `Post`.

Una desventaja del patrón de estado es que, como los estados implementan las
transiciones entre estados, algunos estados están acoplados entre sí. Si
añadiéramos otro estado entre `PendingReview` y `Published`, como `Scheduled`,
tendríamos que cambiar el código de `PendingReview` para que hiciera la
transición a `Scheduled` en su lugar. Sería menos trabajo si `PendingReview` no
necesitara cambiar al añadir un estado nuevo, pero eso significaría cambiar a
otro patrón de diseño.

Otra desventaja es que hemos duplicado algo de lógica. Para eliminar parte de la
duplicación, podríamos intentar crear implementaciones predeterminadas para los
métodos `request_review` y `approve` del trait `State` que devuelvan `self`. Sin
embargo, esto no funcionaría: al usar `State` como objeto trait, el trait no sabe
cuál será exactamente el `self` concreto, así que el tipo de retorno no se conoce
en tiempo de compilación. (Esta es una de las reglas de
_compatibilidad con `dyn`_ que mencionamos antes.)

También hay duplicación en las implementaciones similares de los métodos
`request_review` y `approve` en `Post`. Ambos métodos usan `Option::take` con el
campo `state` de `Post`, y si `state` es `Some`, delegan en la implementación del
mismo método del valor envuelto y establecen el nuevo valor del campo `state` en
el resultado. Si tuviéramos muchos métodos en `Post` que siguieran este patrón,
podríamos considerar definir una macro para eliminar la repetición (consulta la
sección [«Macros»][macros]<!-- ignore --> del capítulo 20).

Al implementar el patrón de estado exactamente como se define para los lenguajes
orientados a objetos, no estamos aprovechando al máximo las fortalezas de Rust
como podríamos. Veamos algunos cambios que podemos hacer en el crate `blog` para
convertir los estados y las transiciones inválidos en errores en tiempo de
compilación.

### Codificar estados y comportamiento como tipos {#encoding-states-and-behavior-as-types}

Te mostraremos cómo replantear el patrón de estado para obtener un conjunto
distinto de compromisos. En lugar de encapsular los estados y las transiciones
por completo, de modo que el código externo no sepa nada de ellos, codificaremos
los estados en tipos distintos. En consecuencia, el sistema de comprobación de
tipos de Rust impedirá, mediante un error de compilación, los intentos de usar
entradas en borrador donde solo se permiten entradas publicadas.

Consideremos la primera parte de `main` del listado 18-11:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-11/src/main.rs:here}}
```

</Listing>

Seguimos permitiendo crear entradas nuevas en el estado de borrador con
`Post::new` y añadir texto al contenido de la entrada. Pero, en lugar de tener
un método `content` en una entrada en borrador que devuelva una cadena vacía,
haremos que las entradas en borrador no tengan el método `content` en absoluto.
De ese modo, si intentamos obtener el contenido de una entrada en borrador,
obtendremos un error del compilador que nos dirá que el método no existe. Como
resultado, será imposible mostrar por accidente el contenido de una
entrada en borrador en producción, porque ese código ni siquiera compilará. El
listado 18-19 muestra la definición de una estructura `Post` y una estructura
`DraftPost`, así como los métodos de cada una.

<Listing number="18-19" file-name="src/lib.rs" caption="Un `Post` con un método `content` y un `DraftPost` sin un método `content`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-19/src/lib.rs}}
```

</Listing>

Tanto la estructura `Post` como la `DraftPost` tienen un campo `content` privado
que almacena el texto de la entrada de blog. Las estructuras ya no tienen el
campo `state`, porque estamos trasladando la codificación del estado a los tipos
de las estructuras. La estructura `Post` representará una entrada publicada y
tiene un método `content` que devuelve el valor de `content`.

Seguimos teniendo una función `Post::new`, pero, en lugar de devolver una
instancia de `Post`, devuelve una instancia de `DraftPost`. Como `content` es
privado y no hay ninguna función que devuelva `Post`, por ahora no es posible
crear una instancia de `Post`.

La estructura `DraftPost` tiene un método `add_text`, así que podemos añadir
texto a `content` como antes, pero ten en cuenta que `DraftPost` no tiene
definido ningún método `content`. Así que ahora el programa garantiza que todas
las entradas empiezan como entradas en borrador, y las entradas en borrador no
tienen su contenido disponible para mostrarse. Cualquier intento de eludir estas
restricciones dará como resultado un error de compilación.

<!-- Old headings. Do not remove or links may break. -->

<a id="implementing-transitions-as-transformations-into-different-types"></a>

Entonces, ¿cómo obtenemos una entrada publicada? Queremos imponer la regla de que
una entrada en borrador debe revisarse y aprobarse antes de poder publicarse.
Una entrada en el estado de revisión pendiente todavía no debe mostrar ningún
contenido. Implementemos estas restricciones añadiendo otra estructura,
`PendingReviewPost`, definiendo el método `request_review` en `DraftPost` para
que devuelva un `PendingReviewPost`, y definiendo un método `approve` en
`PendingReviewPost` para que devuelva un `Post`, como se muestra en el listado
18-20.

<Listing number="18-20" file-name="src/lib.rs" caption="Un `PendingReviewPost` que se crea llamando a `request_review` sobre un `DraftPost`, y un método `approve` que convierte un `PendingReviewPost` en un `Post` publicado">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-20/src/lib.rs:here}}
```

</Listing>

Los métodos `request_review` y `approve` toman la propiedad de `self`,
consumiendo así las instancias de `DraftPost` y `PendingReviewPost` y
transformándolas en un `PendingReviewPost` y un `Post` publicado,
respectivamente. De este modo, no nos quedarán instancias de `DraftPost` después
de haber llamado a `request_review` sobre ellas, y lo mismo sucederá en los
demás casos. La estructura `PendingReviewPost` no tiene definido un método
`content`, así que intentar leer su contenido da como resultado un error de
compilación, igual que con `DraftPost`. Como la única forma de obtener una instancia de `Post`
publicada que sí tenga definido un método `content` es llamar al método
`approve` sobre un `PendingReviewPost`, y la única forma de obtener un
`PendingReviewPost` es llamar al método `request_review` sobre un `DraftPost`,
ahora hemos codificado el flujo de trabajo de la entrada de blog en el sistema
de tipos.

Pero también tenemos que hacer algunos pequeños cambios en `main`. Los métodos
`request_review` y `approve` devuelven instancias nuevas en lugar de modificar
la estructura sobre la que se llaman, así que tenemos que añadir más
asignaciones con sombreado `let post =` para guardar las instancias devueltas.
Tampoco podemos tener aserciones de que el contenido de las entradas en
borrador y en revisión pendiente sea una cadena vacía, ni las necesitamos: ya no
podemos compilar código que intente usar el contenido de entradas en esos
estados. El código actualizado de `main` se muestra en el listado 18-21.

<Listing number="18-21" file-name="src/main.rs" caption="Modificaciones en `main` para usar la nueva implementación del flujo de trabajo de la entrada de blog">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-21/src/main.rs}}
```

</Listing>

Los cambios que tuvimos que hacer en `main` para reasignar `post` significan
que esta implementación ya no sigue del todo el patrón de estado orientado a
objetos: las transformaciones entre los estados ya no están encapsuladas por
completo dentro de la implementación de `Post`. Sin embargo, lo que ganamos es
que ahora los estados inválidos son imposibles gracias al sistema de tipos y a
la comprobación de tipos que ocurre en tiempo de compilación. Esto garantiza que
ciertos errores, como mostrar el contenido de una entrada sin publicar, se
descubran antes de llegar a producción.

Prueba las tareas sugeridas al principio de esta sección en el crate `blog` tal
como está después del listado 18-21, para ver qué opinas del diseño de esta
versión del código. Ten en cuenta que algunas de las tareas podrían estar ya
completadas en este diseño.

Hemos visto que, aunque Rust puede implementar patrones de diseño orientados a
objetos, también dispone de otros patrones, como codificar el estado en el
sistema de tipos. Estos patrones tienen compromisos distintos. Aunque los
patrones orientados a objetos te resulten muy familiares, replantear el problema
para aprovechar las características de Rust puede aportar beneficios,
como prevenir algunos errores en tiempo de compilación. Los patrones orientados
a objetos no siempre serán la mejor solución en Rust debido a ciertas
características, como la propiedad, que los lenguajes orientados a objetos no
tienen.

## Resumen {#summary}

Independientemente de si, después de leer este capítulo, consideras que Rust es
un lenguaje orientado a objetos, ahora ya sabes que puedes usar objetos trait
para obtener algunas características orientadas a objetos en Rust. El despacho
dinámico puede dar a tu código cierta flexibilidad a cambio de un poco de
rendimiento en tiempo de ejecución. Puedes usar esta flexibilidad para
implementar patrones orientados a objetos que ayuden a la mantenibilidad de tu
código. Rust también tiene otras características, como la propiedad, que los
lenguajes orientados a objetos no tienen. Un patrón orientado a objetos no
siempre será la mejor forma de aprovechar las fortalezas de Rust, pero es una
opción disponible.

A continuación, veremos los patrones, que son otra de las características de
Rust que permiten mucha flexibilidad. Los hemos visto brevemente a lo largo del
libro, pero todavía no hemos visto todo su potencial. ¡Vamos allá!

[more-info-than-rustc]: ch09-03-to-panic-or-not-to-panic.html#cases-in-which-you-have-more-information-than-the-compiler
[macros]: ch20-05-macros.html#macros
