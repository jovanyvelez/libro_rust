## `RefCell<T>` y el patrón de mutabilidad interior {#refcellt-and-the-interior-mutability-pattern}

La _mutabilidad interior_ (*interior mutability*) es un patrón de diseño de Rust
que te permite mutar datos incluso cuando existen referencias inmutables a esos
datos; normalmente, las reglas de préstamo no permiten esta acción. Para mutar
datos, el patrón usa código `unsafe` dentro de una estructura de datos para
flexibilizar las reglas habituales de Rust que gobiernan la mutación y el
préstamo. Ese código indica al compilador que estamos comprobando las reglas
manualmente en lugar de confiar en que el compilador las compruebe por
nosotros; hablaremos más sobre este código en el capítulo 20.

Podemos usar tipos que emplean el patrón de mutabilidad interior solo cuando
podemos garantizar que las reglas de préstamo se cumplirán en tiempo de
ejecución, aunque el compilador no pueda garantizarlo. El código `unsafe`
implicado queda entonces envuelto en una API segura, y el tipo exterior
sigue siendo inmutable.

Exploremos este concepto examinando el tipo `RefCell<T>`, que sigue el patrón de
mutabilidad interior.

<!-- Old headings. Do not remove or links may break. -->

<a id="enforcing-borrowing-rules-at-runtime-with-refcellt"></a>

### Hacer cumplir las reglas de préstamo en tiempo de ejecución {#enforcing-borrowing-rules-at-runtime}

A diferencia de `Rc<T>`, el tipo `RefCell<T>` representa la propiedad única
sobre los datos que contiene. Entonces, ¿qué diferencia a `RefCell<T>` de un
tipo como `Box<T>`? Recuerda las reglas de préstamo que aprendiste en el
capítulo 4:

- En cualquier momento, puedes tener _o bien_ una referencia mutable _o_
  cualquier número de referencias inmutables (pero no ambas).
- Las referencias siempre deben ser válidas.

Con las referencias y `Box<T>`, las invariantes de las reglas de préstamo se
aplican en tiempo de compilación. Con `RefCell<T>`, estas invariantes se aplican
_en tiempo de ejecución_. Con las referencias, si incumples estas reglas,
obtendrás un error de compilación. Con `RefCell<T>`, si incumples estas reglas,
tu programa hará *panic* (pánico) y terminará.

Las ventajas de comprobar las reglas de préstamo en tiempo de compilación son
que los errores se detectarán antes en el proceso de desarrollo y que no hay
impacto en el rendimiento en tiempo de ejecución, porque todo el análisis se
completa de antemano. Por estas razones, comprobar las reglas de préstamo en
tiempo de compilación es la mejor opción en la mayoría de los casos, y por eso
es el comportamiento predeterminado de Rust.

La ventaja de comprobar las reglas de préstamo en tiempo de ejecución es que así
se permiten ciertos escenarios seguros en cuanto a memoria que habrían quedado
excluidos por las comprobaciones en tiempo de compilación. El análisis
estático, como el que hace el compilador de Rust, es inherentemente
conservador. Hay propiedades
del código que es imposible detectar analizando el código: el ejemplo más
famoso es el problema de la parada, que queda fuera del alcance de este libro,
pero es un tema interesante para investigar.

Como hay análisis que son imposibles, si el compilador de Rust no puede estar
seguro de que el código cumple las reglas de propiedad, podría rechazar un
programa correcto; en este sentido, es conservador. Si Rust aceptara un programa
incorrecto, los usuarios no podrían confiar en las garantías que ofrece Rust.
Sin embargo, si Rust rechaza un programa correcto, el programador tendrá
inconvenientes, pero no puede ocurrir nada catastrófico. El tipo `RefCell<T>` es
útil cuando estás seguro de que tu código sigue las reglas de préstamo, pero el
compilador no es capaz de entenderlo y garantizarlo.

Al igual que `Rc<T>`, `RefCell<T>` solo sirve para escenarios de un solo hilo y
te dará un error en tiempo de compilación si intentas usarlo en un contexto
multihilo. Hablaremos de cómo obtener la funcionalidad de `RefCell<T>` en un
programa multihilo en el capítulo 16.

Aquí tienes un resumen de las razones para elegir `Box<T>`, `Rc<T>` o
`RefCell<T>`:

- `Rc<T>` permite varios propietarios de los mismos datos; `Box<T>` y
  `RefCell<T>` tienen un único propietario.
- `Box<T>` permite préstamos inmutables o mutables comprobados en tiempo de
  compilación; `Rc<T>` solo permite préstamos inmutables comprobados en tiempo
  de compilación; `RefCell<T>` permite préstamos inmutables o mutables
  comprobados en tiempo de ejecución.
- Como `RefCell<T>` permite préstamos mutables comprobados en tiempo de
  ejecución, puedes mutar el valor dentro de `RefCell<T>` incluso cuando
  `RefCell<T>` es inmutable.

Mutar el valor dentro de un valor inmutable es el patrón de mutabilidad
interior. Veamos una situación en la que la mutabilidad interior resulta útil y
examinemos cómo es posible.

<!-- Old headings. Do not remove or links may break. -->

<a id="interior-mutability-a-mutable-borrow-to-an-immutable-value"></a>

### Usar la mutabilidad interior {#using-interior-mutability}

Una consecuencia de las reglas de préstamo es que, cuando tienes un valor
inmutable, no puedes tomarlo prestado de forma mutable. Por ejemplo, este
código no compilará:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/no-listing-01-cant-borrow-immutable-as-mutable/src/main.rs}}
```

Si intentaras compilar este código, obtendrías el siguiente error:

```console
{{#include ../listings/ch15-smart-pointers/no-listing-01-cant-borrow-immutable-as-mutable/output.txt}}
```

Sin embargo, hay situaciones en las que sería útil que un valor se mutara a sí
mismo en sus métodos pero pareciera inmutable para el resto del código. El
código fuera de los métodos del valor no podría mutar el valor. Usar
`RefCell<T>` es una forma de obtener la capacidad de tener mutabilidad interior,
pero `RefCell<T>` no elude por completo las reglas de préstamo: el
*borrow checker* (verificador de préstamos) del compilador permite esta
mutabilidad interior, y las reglas de préstamo se comprueban, en cambio, en
tiempo de ejecución. Si incumples las reglas, obtendrás un `panic!` en lugar de
un error de compilación.

Veamos un ejemplo práctico en el que podemos usar `RefCell<T>` para mutar un
valor inmutable y entender por qué resulta útil.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-use-case-for-interior-mutability-mock-objects"></a>

#### Pruebas con objetos simulados {#testing-with-mock-objects}

A veces, durante las pruebas, un programador usa un tipo en lugar de otro para
observar un comportamiento concreto y comprobar que se ha implementado
correctamente. Este tipo de marcador de posición se llama _doble de prueba_
(*test double*). Piénsalo como un doble de riesgo en el cine, donde una persona
interviene y sustituye a un actor para una escena especialmente complicada. Los
dobles de prueba sustituyen a otros tipos cuando ejecutamos las pruebas. Los
_objetos simulados_ (*mock objects*) son tipos específicos de dobles de prueba
que registran lo que ocurre durante una prueba para que puedas afirmar que las
acciones correctas tuvieron lugar.

Rust no tiene objetos en el mismo sentido que otros lenguajes, y no incluye la
funcionalidad de objetos simulados en la biblioteca estándar como hacen algunos
otros lenguajes. Sin embargo, puedes crear sin problema una estructura que
cumpla los mismos propósitos que un objeto simulado.

Este es el escenario que probaremos: crearemos una biblioteca que hace un
seguimiento de un valor frente a un máximo y envía mensajes según lo cerca que
esté el valor actual del máximo. Esta biblioteca podría usarse, por ejemplo,
para llevar la cuenta de la cuota de llamadas a la API permitidas a un usuario.

Nuestra biblioteca solo proporcionará la funcionalidad de hacer un seguimiento
de lo cerca que está un valor del máximo y de cuáles deberían ser los mensajes y
en qué momentos. Se espera que las aplicaciones que usen nuestra biblioteca
proporcionen el mecanismo para enviar los mensajes: la aplicación podría mostrar
el mensaje directamente al usuario, enviar un correo electrónico, enviar un
mensaje de texto o hacer otra cosa. La biblioteca no necesita conocer ese
detalle. Solo necesita algo que implemente un trait que proporcionaremos,
llamado `Messenger`. El listado 15-20 muestra el código de la biblioteca.

<Listing number="15-20" file-name="src/lib.rs" caption="Una biblioteca para hacer un seguimiento de lo cerca que está un valor de un máximo y avisar cuando el valor alcanza ciertos niveles">

```rust,noplayground
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-20/src/lib.rs}}
```

</Listing>

Una parte importante de este código es que el trait `Messenger` tiene un método
llamado `send` que recibe una referencia inmutable a `self` y el texto del
mensaje. Este trait es la interfaz que nuestro objeto simulado debe implementar
para que el objeto simulado pueda usarse de la misma manera que un objeto real.
La otra parte importante es que queremos probar el comportamiento del método
`set_value` en `LimitTracker`. Podemos cambiar lo que pasamos en el parámetro
`value`, pero `set_value` no devuelve nada que podamos usar para hacer
aserciones. Queremos poder decir que, si creamos un `LimitTracker` con algo que
implementa el trait `Messenger` y un valor concreto para `max`, se le indica al
mensajero que envíe los mensajes adecuados cuando pasamos números diferentes
para `value`.

Necesitamos un objeto simulado que, en lugar de enviar un correo electrónico o
un mensaje de texto cuando llamamos a `send`, solo registre los mensajes que se
le indica que envíe. Podemos crear una nueva instancia del objeto simulado,
crear un `LimitTracker` que use el objeto simulado, llamar al método `set_value`
en `LimitTracker` y luego comprobar que el objeto simulado tiene los mensajes
que esperamos. El listado 15-21 muestra un intento de implementar un objeto
simulado que haga justo eso, pero el *borrow checker* no lo permitirá.

<Listing number="15-21" file-name="src/lib.rs" caption="Un intento de implementar un `MockMessenger` que el *borrow checker* no permite">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-21/src/lib.rs:here}}
```

</Listing>

Este código de prueba define una estructura `MockMessenger` que tiene un campo
`sent_messages` con un `Vec` de valores `String` para registrar los mensajes que
se le indica que envíe. También definimos una función asociada `new` para que
sea cómodo crear nuevos valores `MockMessenger` que empiecen con una lista vacía
de mensajes. Luego implementamos el trait `Messenger` para `MockMessenger` para
poder dar un `MockMessenger` a un `LimitTracker`. En la definición del método
`send`, tomamos el mensaje que se pasa como parámetro y lo almacenamos en la
lista `sent_messages` de `MockMessenger`.

En la prueba, estamos probando qué ocurre cuando se le indica al `LimitTracker`
que establezca `value` en algo que supera el 75 por ciento del valor `max`.
Primero, creamos un nuevo `MockMessenger`, que empezará con una lista vacía de
mensajes. Luego, creamos un nuevo `LimitTracker` y le damos una referencia al
nuevo `MockMessenger` y un valor `max` de `100`. Llamamos al método `set_value`
en el `LimitTracker` con un valor de `80`, que supera el 75 por ciento de 100.
Después, afirmamos que la lista de mensajes que el `MockMessenger` está
registrando debería tener ahora un mensaje.

Sin embargo, esta prueba tiene un problema, como se muestra aquí:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-21/output.txt}}
```

No podemos modificar `MockMessenger` para registrar los mensajes, porque el
método `send` recibe una referencia inmutable a `self`. Tampoco podemos seguir
la sugerencia del texto del error de usar `&mut self` tanto en el método del
`impl` como en la definición del trait. No queremos cambiar el trait `Messenger`
solo por las pruebas. En su lugar, necesitamos encontrar una forma de hacer que
nuestro código de prueba funcione correctamente con nuestro diseño existente.

¡Esta es una situación en la que la mutabilidad interior puede ayudar!
Almacenaremos `sent_messages` dentro de un `RefCell<T>`, y entonces el método
`send` podrá modificar `sent_messages` para almacenar los mensajes que hemos
visto. El listado 15-22 muestra cómo se ve.

<Listing number="15-22" file-name="src/lib.rs" caption="Usar `RefCell<T>` para mutar un valor interno mientras el valor externo se considera inmutable">

```rust,noplayground
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-22/src/lib.rs:here}}
```

</Listing>

El campo `sent_messages` ahora es de tipo `RefCell<Vec<String>>` en lugar de
`Vec<String>`. En la función `new`, creamos una nueva instancia de
`RefCell<Vec<String>>` alrededor del vector vacío.

En la implementación del método `send`, el primer parámetro sigue siendo un
préstamo inmutable de `self`, lo cual coincide con la definición del trait.
Llamamos a `borrow_mut` sobre el `RefCell<Vec<String>>` en `self.sent_messages`
para obtener una referencia mutable al valor dentro de `RefCell<Vec<String>>`,
que es el vector. Luego, podemos llamar a `push` sobre la referencia mutable al
vector para registrar los mensajes enviados durante la prueba.

El último cambio que debemos hacer está en la aserción: para ver cuántos
elementos hay en el vector interno, llamamos a `borrow` sobre el
`RefCell<Vec<String>>` para obtener una referencia inmutable al vector.

¡Ahora que has visto cómo usar `RefCell<T>`, profundicemos en cómo funciona!

<!-- Old headings. Do not remove or links may break. -->

<a id="keeping-track-of-borrows-at-runtime-with-refcellt"></a>

#### Seguimiento de los préstamos en tiempo de ejecución {#tracking-borrows-at-runtime}

Cuando creamos referencias inmutables y mutables, usamos la sintaxis `&` y
`&mut`, respectivamente. Con `RefCell<T>`, usamos los métodos `borrow` y
`borrow_mut`, que forman parte de la API segura de `RefCell<T>`. El método
`borrow` devuelve el tipo de puntero inteligente `Ref<T>`, y `borrow_mut`
devuelve el tipo de puntero inteligente `RefMut<T>`. Ambos tipos implementan
`Deref`, así que podemos tratarlos como referencias normales.

El `RefCell<T>` registra cuántos punteros inteligentes `Ref<T>` y `RefMut<T>`
están activos en cada momento. Cada vez que llamamos a `borrow`, el `RefCell<T>`
incrementa su conteo de préstamos inmutables activos. Cuando un valor `Ref<T>`
sale del ámbito, el conteo de préstamos inmutables disminuye en 1. Al igual que
las reglas de préstamo en tiempo de compilación, `RefCell<T>` nos permite tener
muchos préstamos inmutables o un solo préstamo mutable en cualquier momento.

Si intentamos incumplir estas reglas, en lugar de obtener un error de
compilación como ocurriría con las referencias, la implementación de
`RefCell<T>` hará panic en tiempo de ejecución. El listado 15-23 muestra una
modificación de la implementación de `send` del listado 15-22. Intentamos
deliberadamente crear dos préstamos mutables activos en el mismo ámbito para
ilustrar que `RefCell<T>` nos impide hacer esto en tiempo de ejecución.

<Listing number="15-23" file-name="src/lib.rs" caption="Crear dos referencias mutables en el mismo ámbito para ver que `RefCell<T>` hará panic">

```rust,ignore,panics
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-23/src/lib.rs:here}}
```

</Listing>

Creamos una variable `one_borrow` para el puntero inteligente `RefMut<T>`
devuelto por `borrow_mut`. Luego, creamos otro préstamo mutable de la misma
forma en la variable `two_borrow`. Esto crea dos referencias mutables en el
mismo ámbito, lo cual no está permitido. Cuando ejecutamos las pruebas de
nuestra biblioteca, el código del listado 15-23 compilará sin errores, pero la
prueba fallará:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-23/output.txt}}
```

Observa que el código hizo panic con el mensaje `already borrowed:
BorrowMutError`. Así es como `RefCell<T>` maneja las infracciones de las reglas
de préstamo en tiempo de ejecución.

Elegir detectar los errores de préstamo en tiempo de ejecución en lugar de en
tiempo de compilación, como hemos hecho aquí, significa que posiblemente
encontrarás errores en tu código más adelante en el proceso de desarrollo:
quizá no hasta que tu código se haya desplegado en producción. Además, tu
código sufrirá una pequeña penalización de rendimiento en tiempo de ejecución
por hacer el seguimiento de los préstamos en tiempo de ejecución en lugar de en
tiempo de compilación. Sin embargo, usar `RefCell<T>` permite escribir un objeto
simulado que puede modificarse a sí mismo para registrar los mensajes que ha
visto mientras lo usas en un contexto donde solo se permiten valores
inmutables. Puedes usar `RefCell<T>` a pesar de sus compromisos para obtener más
funcionalidad de la que proporcionan las referencias normales.

<!-- Old headings. Do not remove or links may break. -->

<a id="having-multiple-owners-of-mutable-data-by-combining-rc-t-and-ref-cell-t"></a>
<a id="allowing-multiple-owners-of-mutable-data-with-rct-and-refcellt"></a>

### Permitir varios propietarios de datos mutables {#allowing-multiple-owners-of-mutable-data}

Una forma habitual de usar `RefCell<T>` es en combinación con `Rc<T>`. Recuerda
que `Rc<T>` te permite tener varios propietarios de algunos datos, pero solo
proporciona acceso inmutable a esos datos. Si tienes un `Rc<T>` que contiene un
`RefCell<T>`, ¡puedes obtener un valor que puede tener varios propietarios _y_
que puedes mutar!

Por ejemplo, recuerda la lista cons del listado 15-18, donde usamos `Rc<T>` para
permitir que varias listas compartieran la propiedad de otra lista. Como `Rc<T>`
solo contiene valores inmutables, no podemos cambiar ninguno de los valores de
la lista una vez creados. Añadamos `RefCell<T>` por su
capacidad de cambiar los valores de las listas. El listado 15-24 muestra que,
usando un `RefCell<T>` en la definición de `Cons`, podemos modificar el valor
almacenado en todas las listas.

<Listing number="15-24" file-name="src/main.rs" caption="Usar `Rc<RefCell<i32>>` para crear una `List` que podemos mutar">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-24/src/main.rs}}
```

</Listing>

Creamos un valor que es una instancia de `Rc<RefCell<i32>>` y lo almacenamos en
una variable llamada `value` para poder acceder a él directamente más adelante.
Luego, creamos una `List` en `a` con una variante `Cons` que contiene `value`.
Necesitamos clonar `value` para que tanto `a` como `value` tengan la propiedad
del valor interno `5`, en lugar de transferir la propiedad de `value` a `a` o
hacer que `a` tome prestado de `value`.

Envolvemos la lista `a` en un `Rc<T>` para que, cuando creemos las listas `b` y
`c`, ambas puedan referirse a `a`, que es lo que hicimos en el listado 15-18.

Después de crear las listas en `a`, `b` y `c`, queremos sumar 10 al valor de
`value`. Para ello, llamamos a `borrow_mut` sobre `value`, lo que usa la
desreferenciación automática que analizamos en [«¿Dónde está
el operador `->`?»][wheres-the---operator]<!-- ignore --> en el capítulo 5 para
desreferenciar el `Rc<T>` y llegar al valor interno `RefCell<T>`. El método
`borrow_mut` devuelve un puntero inteligente `RefMut<T>`; usamos el operador
de desreferencia sobre él y cambiamos el valor interno.

Cuando imprimimos `a`, `b` y `c`, podemos ver que todos tienen el valor
modificado de `15` en lugar de `5`:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-24/output.txt}}
```

¡Esta técnica es muy ingeniosa! Al usar `RefCell<T>`, tenemos un valor `List`
externamente inmutable. Pero podemos usar los métodos de `RefCell<T>` que dan
acceso a su mutabilidad interior para modificar nuestros datos cuando lo
necesitemos. Las comprobaciones en tiempo de ejecución de las reglas de préstamo
nos protegen de las carreras de datos, y a veces vale la pena sacrificar un poco
de velocidad por esta flexibilidad en nuestras estructuras de datos. Ten en
cuenta que `RefCell<T>` no funciona con código multihilo. `Mutex<T>` es la
versión segura entre hilos de `RefCell<T>`, y hablaremos de `Mutex<T>` en el
capítulo 16.

[wheres-the---operator]: ch05-03-method-syntax.html#wheres-the---operator
