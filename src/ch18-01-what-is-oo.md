## Características de los lenguajes orientados a objetos {#characteristics-of-object-oriented-languages}

No hay consenso en la comunidad de programación sobre qué características debe
tener un lenguaje para considerarse orientado a objetos. Rust recibe influencia
de muchos paradigmas de programación, incluida la POO; por ejemplo, en el
capítulo 13 exploramos las características que provienen de la programación
funcional. Podría decirse que los lenguajes orientados a objetos comparten
ciertas características comunes: a saber, objetos, encapsulación y herencia.
Veamos qué significa cada una de estas características y si Rust las admite.

### Los objetos contienen datos y comportamiento {#objects-contain-data-and-behavior}

El libro _Design Patterns: Elements of Reusable Object-Oriented Software_, de
Erich Gamma, Richard Helm, Ralph Johnson y John Vlissides (Addison-Wesley,
1994), conocido coloquialmente como el libro _The Gang of Four_ («la banda de
los cuatro»), es un catálogo de patrones de diseño orientados a objetos. Define
la POO así:

> Los programas orientados a objetos se componen de objetos. Un **objeto**
> agrupa tanto los datos como los procedimientos que operan sobre esos datos.
> A los procedimientos se los suele llamar **métodos** o **operaciones**.

Según esta definición, Rust es orientado a objetos: las estructuras y las
enumeraciones tienen datos, y los bloques `impl` proporcionan métodos a las
estructuras y enumeraciones. Aunque las estructuras y enumeraciones con métodos
no se _denominan_ objetos, proporcionan la misma funcionalidad según la
definición de objeto de la banda de los cuatro.

### La encapsulación oculta los detalles de implementación {#encapsulation-that-hides-implementation-details}

Otro aspecto que suele asociarse a la POO es la idea de _encapsulación_, que
significa que el código que usa un objeto no puede acceder a los detalles de
implementación de ese objeto. Por lo tanto, la única forma de interactuar con un
objeto es a través de su API pública; el código que usa el objeto no debería
poder hurgar en su interior y cambiar datos o comportamiento directamente. Esto
permite al programador cambiar y refactorizar el interior de un objeto sin
necesidad de modificar el código que lo usa.

En el capítulo 7 analizamos cómo controlar la encapsulación: podemos usar la
palabra clave `pub` para decidir qué módulos, tipos, funciones y métodos de
nuestro código deben ser públicos, y por defecto todo lo demás es privado. Por
ejemplo, podemos definir una estructura `AveragedCollection` que tenga un campo
con un vector de valores `i32`. La estructura también puede tener un campo que
contenga el promedio de los valores del vector, de modo que no haya que calcular
el promedio cada vez que alguien lo necesite. En otras palabras,
`AveragedCollection` almacenará en caché el promedio calculado por nosotros. El
listado 18-1 contiene la definición de la estructura `AveragedCollection`.

<Listing number="18-1" file-name="src/lib.rs" caption="Una estructura `AveragedCollection` que mantiene una lista de enteros y el promedio de los elementos de la colección">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-01/src/lib.rs}}
```

</Listing>

La estructura está marcada como `pub` para que otro código pueda usarla, pero
los campos de la estructura siguen siendo privados. En este caso es importante
porque queremos asegurarnos de que, cada vez que se añade o se elimina un valor
de la lista, también se actualice el promedio. Lo logramos implementando los
métodos `add`, `remove` y `average` en la estructura, como se muestra en el
listado 18-2.

<Listing number="18-2" file-name="src/lib.rs" caption="Implementaciones de los métodos públicos `add`, `remove` y `average` en `AveragedCollection`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-02/src/lib.rs:here}}
```

</Listing>

Los métodos públicos `add`, `remove` y `average` son las únicas formas de
acceder a los datos de una instancia de `AveragedCollection` o de modificarlos.
Cuando se añade un elemento a `list` con el método `add` o se elimina con el
método `remove`, la implementación de cada uno llama al método privado
`update_average`, que también se encarga de actualizar el campo `average`.

Dejamos los campos `list` y `average` como privados para que el código externo
no tenga forma de añadir o eliminar elementos del campo `list` directamente; de
lo contrario, el campo `average` podría quedar desincronizado cuando cambiara
`list`. El método `average` devuelve el valor del campo `average`, lo que
permite al código externo leer el valor de `average`, pero no modificarlo.

Como hemos encapsulado los detalles de implementación de la estructura
`AveragedCollection`, podemos cambiar fácilmente aspectos como la estructura de
datos en el futuro. Por ejemplo, podríamos usar un `HashSet<i32>` en lugar de un
`Vec<i32>` para el campo `list`. Siempre que las firmas de los métodos públicos
`add`, `remove` y `average` se mantuvieran iguales, el código que usa
`AveragedCollection` no tendría que cambiar. Si hiciéramos público `list` en su
lugar, esto no tendría por qué ser así: `HashSet<i32>` y `Vec<i32>` tienen
métodos distintos para añadir y eliminar elementos, por lo que el código
externo probablemente tendría que cambiar si modificara `list` directamente.

Si la encapsulación es un aspecto obligatorio para que un lenguaje se considere
orientado a objetos, Rust cumple ese requisito. La posibilidad de usar `pub` o
no en distintas partes del código permite encapsular los detalles de
implementación.

### La herencia como sistema de tipos y como reutilización de código {#inheritance-as-a-type-system-and-as-code-sharing}

La _herencia_ es un mecanismo por el cual un objeto puede heredar elementos de
la definición de otro objeto y, así, obtener los datos y el comportamiento del
objeto padre sin que tengas que definirlos de nuevo.

Si un lenguaje debe tener herencia para ser orientado a objetos, entonces Rust
no es uno de esos lenguajes. No hay forma de definir una estructura que herede
los campos y las implementaciones de métodos de la estructura padre sin usar
una macro.

Sin embargo, si estás acostumbrado a disponer de herencia en tu caja de
herramientas de programación, puedes usar otras soluciones en Rust, según el
motivo por el que hayas recurrido a la herencia en primer lugar.

Elegirías la herencia por dos razones principales. Una es la reutilización de
código: puedes implementar un comportamiento concreto para un tipo, y la
herencia te permite reutilizar esa implementación para un tipo distinto. En Rust
puedes hacerlo de forma limitada con implementaciones predeterminadas de métodos
de traits, que viste en el listado 10-14 cuando añadimos una implementación
predeterminada del método `summarize` al trait `Summary`. Cualquier tipo que
implemente el trait `Summary` tendría el método `summarize` disponible sin
necesidad de código adicional. Esto es similar a que una clase padre tenga una
implementación de un método y una clase hija que hereda de ella también tenga
la implementación del método. También podemos sobrescribir la implementación
predeterminada del método `summarize` cuando implementamos el trait `Summary`,
lo que es similar a que una clase hija sobrescriba la implementación de un
método heredado de una clase padre.

La otra razón para usar la herencia tiene que ver con el sistema de tipos:
permitir que un tipo hijo se use en los mismos lugares que el tipo padre. Esto
también se conoce como _polimorfismo_, que significa que puedes sustituir varios
objetos entre sí en tiempo de ejecución si comparten ciertas características.

> ### Polimorfismo {#polymorphism}
>
> Para muchas personas, el polimorfismo es sinónimo de herencia. Pero en
> realidad es un concepto más general que se refiere al código que puede
> trabajar con datos de varios tipos. En la herencia, esos tipos suelen ser
> subclases.
>
> Rust, en cambio, usa genéricos para abstraer sobre distintos tipos posibles y
> restricciones de trait para imponer condiciones sobre lo que esos tipos deben
> proporcionar. A esto se lo denomina a veces _polimorfismo paramétrico
> acotado_.

Rust ha elegido un conjunto diferente de compromisos al no ofrecer herencia. La
herencia a menudo corre el riesgo de compartir más código del necesario. Las
subclases no siempre deberían compartir todas las características de su clase
padre, pero con la herencia lo hacen. Esto puede hacer que el diseño de un
programa sea menos flexible. También introduce la posibilidad de llamar a
métodos de subclases que no tienen sentido o que provocan errores porque los
métodos no se aplican a la subclase. Además, algunos lenguajes solo permiten la
_herencia simple_ (es decir, que una subclase solo puede heredar de una clase),
lo que restringe aún más la flexibilidad del diseño de un programa.

Por estas razones, Rust adopta un enfoque distinto: usar objetos trait en lugar
de la herencia para lograr polimorfismo en tiempo de ejecución. Veamos cómo
funcionan los objetos trait.
