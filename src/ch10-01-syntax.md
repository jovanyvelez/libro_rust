## Tipos de datos genéricos {#generic-data-types}

Usamos genéricos para crear definiciones de elementos como firmas de
funciones o estructuras, que después podemos usar con muchos tipos de datos
concretos distintos. Veamos primero cómo definir funciones, estructuras,
enumeraciones y métodos usando genéricos. Después, hablaremos de cómo afectan los
genéricos al rendimiento del código.

### En las definiciones de funciones {#in-function-definitions}

Cuando definimos una función que usa genéricos, colocamos los genéricos en la
firma de la función, donde normalmente especificaríamos los tipos de datos de
los parámetros y del valor de retorno. Hacerlo así hace que nuestro código sea
más flexible y proporciona más funcionalidad a quienes llaman a nuestra función,
a la vez que evita la duplicación de código.

Continuando con nuestra función `largest`, el listado 10-4 muestra dos funciones
que encuentran el valor más grande en un slice. Después, las combinaremos en una
sola función que usa genéricos.

<Listing number="10-4" file-name="src/main.rs" caption="Dos funciones que solo difieren en sus nombres y en los tipos de sus firmas">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-04/src/main.rs:here}}
```

</Listing>

La función `largest_i32` es la que extrajimos en el listado 10-3 y encuentra el
`i32` más grande de un slice. La función `largest_char` encuentra el `char` más
grande de un slice. Los cuerpos de las funciones tienen el mismo código, así que
eliminemos la duplicación introduciendo un parámetro de tipo genérico en una sola
función.

Para parametrizar los tipos en una sola función nueva, debemos dar un nombre al
parámetro de tipo, igual que hacemos con los parámetros de valor de una función.
Puedes usar cualquier identificador como nombre de parámetro de tipo. Pero
usaremos `T` porque, por convención, los nombres de los parámetros de tipo en Rust
son cortos, a menudo de una sola letra, y la convención de nombres de tipos de
Rust es UpperCamelCase. Abreviatura de _type_, `T` es la elección predeterminada
de la mayoría de las personas que programan en Rust.

Cuando usamos un parámetro en el cuerpo de la función, tenemos que declarar su
nombre en la firma para que el compilador sepa qué significa ese nombre. Del
mismo modo, cuando usamos un nombre de parámetro de tipo en la firma de una
función, tenemos que declararlo antes de usarlo. Para definir la función genérica
`largest`, colocamos las declaraciones de los nombres de tipo entre paréntesis
angulares, `<>`, entre el nombre de la función y la lista de parámetros, así:

```rust,ignore
fn largest<T>(list: &[T]) -> &T {
```

Leemos esta definición como «la función `largest` es genérica sobre algún tipo
`T`». Esta función tiene un parámetro llamado `list`, que es un slice de valores
de tipo `T`. La función `largest` devolverá una referencia a un valor del mismo
tipo `T`.

El listado 10-5 muestra la definición combinada de la función `largest` usando
el tipo de datos genérico en su firma. El listado también muestra cómo
podemos llamar a la función con un slice de valores `i32` o de valores `char`.
Ten en cuenta que este código aún no compilará.

<Listing number="10-5" file-name="src/main.rs" caption="La función `largest` usando parámetros de tipo genéricos; esto aún no compila">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-05/src/main.rs}}
```

</Listing>

Si compilamos este código ahora mismo, obtendremos este error:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-05/output.txt}}
```

El texto de ayuda menciona `std::cmp::PartialOrd`, que es un trait, y vamos a
hablar de los traits en la siguiente sección. Por ahora, basta con saber que este
error indica que el cuerpo de `largest` no funcionará para todos los tipos
posibles que `T` podría ser. Como queremos comparar valores de tipo `T` en el
cuerpo, solo podemos usar tipos cuyos valores se puedan ordenar. Para permitir
comparaciones, la biblioteca estándar tiene el trait `std::cmp::PartialOrd`, que
puedes implementar en los tipos (consulta el apéndice C para más información
sobre este trait). Para corregir el listado 10-5, podemos seguir la sugerencia
del texto de ayuda y restringir los tipos válidos para `T` a solo aquellos que
implementan `PartialOrd`. El listado compilará entonces, porque la biblioteca
estándar implementa `PartialOrd` tanto en `i32` como en `char`.

### En las definiciones de estructuras {#in-struct-definitions}

También podemos definir estructuras que usen un parámetro de tipo genérico en uno
o más campos mediante la sintaxis `<>`. El listado 10-6 define una estructura
`Point<T>` para contener valores de coordenadas `x` e `y` de cualquier tipo.

<Listing number="10-6" file-name="src/main.rs" caption="Una estructura `Point<T>` que contiene valores `x` e `y` de tipo `T`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-06/src/main.rs}}
```

</Listing>

La sintaxis para usar genéricos en las definiciones de estructuras es similar a
la que se usa en las definiciones de funciones. Primero, declaramos el nombre del
parámetro de tipo entre paréntesis angulares, justo después del nombre de la
estructura. Después, usamos el tipo genérico en la definición de la estructura
donde, de otro modo, especificaríamos tipos de datos concretos.

Ten en cuenta que, como solo hemos usado un tipo genérico para definir `Point<T>`,
esta definición indica que la estructura `Point<T>` es genérica sobre algún tipo
`T`, y los campos `x` e `y` son _ambos_ ese mismo tipo, sea cual sea. Si creamos
una instancia de `Point<T>` con valores de tipos distintos, como en el listado
10-7, nuestro código no compilará.

<Listing number="10-7" file-name="src/main.rs" caption="Los campos `x` e `y` deben ser del mismo tipo porque ambos tienen el mismo tipo de datos genérico `T`.">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-07/src/main.rs}}
```

</Listing>

En este ejemplo, cuando asignamos el valor entero `5` a `x`, le indicamos al
compilador que el tipo genérico `T` será un entero para esta instancia de
`Point<T>`. Después, cuando especificamos `4.0` para `y`, que hemos definido como
del mismo tipo que `x`, obtendremos un error de discrepancia de tipos como este:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-07/output.txt}}
```

Para definir una estructura `Point` en la que `x` e `y` sean ambos genéricos pero
puedan tener tipos distintos, podemos usar varios parámetros de tipo genéricos.
Por ejemplo, en el listado 10-8, cambiamos la definición de `Point` para que sea
genérica sobre los tipos `T` y `U`, donde `x` es de tipo `T` e `y` es de tipo
`U`.

<Listing number="10-8" file-name="src/main.rs" caption="Un `Point<T, U>` genérico sobre dos tipos, de modo que `x` e `y` puedan ser valores de tipos distintos">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-08/src/main.rs}}
```

</Listing>

¡Ahora todas las instancias de `Point` que se muestran son válidas! Puedes usar
tantos parámetros de tipo genéricos en una definición como quieras, pero usar más
de unos pocos hace que tu código sea difícil de leer. Si te encuentras
necesitando muchos tipos genéricos en tu código, podría indicar que tu código
necesita reestructurarse en partes más pequeñas.

### En las definiciones de enumeraciones {#in-enum-definitions}

Como hicimos con las estructuras, podemos definir enumeraciones que contengan
tipos de datos genéricos en sus variantes. Echemos otro vistazo a la enumeración
`Option<T>` que proporciona la biblioteca estándar, que usamos en el capítulo 6:

```rust
enum Option<T> {
    Some(T),
    None,
}
```

Esta definición debería tener ahora más sentido para ti. Como puedes ver, la
enumeración `Option<T>` es genérica sobre el tipo `T` y tiene dos variantes:
`Some`, que contiene un valor de tipo `T`, y una variante `None` que no contiene
ningún valor. Al usar la enumeración `Option<T>`, podemos expresar el concepto
abstracto de un valor opcional y, como `Option<T>` es genérica, podemos usar esta
abstracción independientemente del tipo del valor opcional.

Las enumeraciones también pueden usar varios tipos genéricos. La definición de la
enumeración `Result` que usamos en el capítulo 9 es un ejemplo:

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

La enumeración `Result` es genérica sobre dos tipos, `T` y `E`, y tiene dos
variantes: `Ok`, que contiene un valor de tipo `T`, y `Err`, que contiene un valor
de tipo `E`. Esta definición hace que sea conveniente usar la enumeración
`Result` en cualquier lugar donde tengamos una operación que pueda tener éxito
(devolver un valor de algún tipo `T`) o fallar (devolver un error de algún tipo
`E`). De hecho, esto es lo que usamos para abrir un archivo en el listado 9-3,
donde `T` se rellenó con el tipo `std::fs::File` cuando el archivo se abrió
correctamente y `E` se rellenó con el tipo `std::io::Error` cuando hubo problemas
al abrir el archivo.

Cuando reconozcas situaciones en tu código con varias definiciones de estructuras
o enumeraciones que solo difieren en los tipos de los valores que contienen,
puedes evitar la duplicación usando tipos genéricos en su lugar.

### En las definiciones de métodos {#in-method-definitions}

También podemos implementar métodos en estructuras y enumeraciones (como hicimos
en el capítulo 5) y usar tipos genéricos en sus definiciones. El listado 10-9
muestra la estructura `Point<T>` que definimos en el listado 10-6 con un método
llamado `x` implementado en ella.

<Listing number="10-9" file-name="src/main.rs" caption="Implementar un método llamado `x` en la estructura `Point<T>` que devolverá una referencia al campo `x` de tipo `T`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-09/src/main.rs}}
```

</Listing>

Aquí, hemos definido un método llamado `x` en `Point<T>` que devuelve una
referencia a los datos del campo `x`.

Ten en cuenta que tenemos que declarar `T` justo después de `impl` para poder usar
`T` y especificar que estamos implementando métodos en el tipo `Point<T>`. Al
declarar `T` como un tipo genérico después de `impl`, Rust puede identificar que
el tipo entre paréntesis angulares de `Point` es un tipo genérico y no un tipo
concreto. Podríamos haber elegido para este parámetro genérico un nombre distinto
del parámetro genérico declarado en la definición de la estructura, pero usar el
mismo nombre es lo convencional. Si escribes un método dentro de un `impl` que
declara un tipo genérico, ese método se definirá en cualquier instancia del tipo,
sin importar qué tipo concreto acabe sustituyendo al tipo genérico.

También podemos especificar restricciones en los tipos genéricos al definir
métodos en el tipo. Por ejemplo, podríamos implementar métodos solo en instancias
de `Point<f32>` en lugar de en instancias de `Point<T>` con cualquier tipo
genérico. En el listado 10-10, usamos el tipo concreto `f32`, lo que significa
que no declaramos ningún tipo después de `impl`.

<Listing number="10-10" file-name="src/main.rs" caption="Un bloque `impl` que solo se aplica a una estructura con un tipo concreto particular para el parámetro de tipo genérico `T`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-10/src/main.rs:here}}
```

</Listing>

Este código significa que el tipo `Point<f32>` tendrá un método
`distance_from_origin`; otras instancias de `Point<T>` en las que `T` no sea de
tipo `f32` no tendrán este método definido. El método mide lo lejos que está
nuestro punto del punto de coordenadas (0.0, 0.0) y usa operaciones matemáticas
que solo están disponibles para tipos de coma flotante.

Los parámetros de tipo genéricos de la definición de una estructura no siempre
son los mismos que usas en las firmas de los métodos de esa misma estructura.
El listado 10-11 usa los tipos genéricos `X1` e `Y1` para la estructura `Point` y
`X2` e `Y2` para la firma del método `mixup` para que el ejemplo sea más
claro. El método crea una nueva instancia de `Point` con el valor `x` del `Point`
al que se refiere `self` (de tipo `X1`) y el valor `y` del `Point` que se le pasa
(de tipo `Y2`).

<Listing number="10-11" file-name="src/main.rs" caption="Un método que usa tipos genéricos distintos de los de la definición de su estructura">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-11/src/main.rs}}
```

</Listing>

En `main`, hemos definido un `Point` que tiene un `i32` para `x` (con el valor
`5`) y un `f64` para `y` (con el valor `10.4`). La variable `p2` es una estructura
`Point` que tiene un slice de cadena para `x` (con el valor `"Hello"`) y un `char`
para `y` (con el valor `c`). Llamar a `mixup` sobre `p1` con el argumento `p2` nos
da `p3`, que tendrá un `i32` para `x` porque `x` vino de `p1`. La variable `p3`
tendrá un `char` para `y` porque `y` vino de `p2`. La llamada a la macro
`println!` imprimirá `p3.x = 5, p3.y = c`.

El propósito de este ejemplo es demostrar una situación en la que algunos
parámetros genéricos se declaran con `impl` y otros se declaran con la definición
del método. Aquí, los parámetros genéricos `X1` e `Y1` se declaran después de
`impl` porque acompañan a la definición de la estructura. Los parámetros
genéricos `X2` e `Y2` se declaran después de `fn mixup` porque solo son
relevantes para el método.

### Rendimiento del código que usa genéricos {#performance-of-code-using-generics}

Quizá te preguntes si hay algún coste en tiempo de ejecución al usar parámetros
de tipo genéricos. La buena noticia es que usar tipos genéricos no hará que tu
programa se ejecute más despacio de lo que lo haría con tipos concretos.

Rust lo consigue realizando la monomorfización del código que usa genéricos en
tiempo de compilación. La _monomorfización_ es el proceso de convertir código
genérico en código específico rellenando los tipos concretos que se usan al
compilar. En este proceso, el compilador hace lo contrario de los pasos que
seguimos para crear la función genérica del listado 10-5: examina todos los
lugares donde se llama a código genérico y genera código para los tipos concretos
con los que se llama.

Veamos cómo funciona usando la enumeración genérica `Option<T>` de la biblioteca
estándar:

```rust
let integer = Some(5);
let float = Some(5.0);
```

Cuando Rust compila este código, realiza la monomorfización. Durante ese proceso,
el compilador lee los valores que se han usado en las instancias de `Option<T>` e
identifica dos clases de `Option<T>`: una es `i32` y la otra es `f64`. Por lo
tanto, expande la definición genérica de `Option<T>` en dos definiciones
especializadas en `i32` y `f64`, reemplazando así la definición genérica por las
específicas.

La versión monomorfizada del código se parece a la siguiente (el compilador usa
nombres distintos de los que usamos aquí con fines ilustrativos):

<Listing file-name="src/main.rs">

```rust
enum Option_i32 {
    Some(i32),
    None,
}

enum Option_f64 {
    Some(f64),
    None,
}

fn main() {
    let integer = Option_i32::Some(5);
    let float = Option_f64::Some(5.0);
}
```

</Listing>

El `Option<T>` genérico se reemplaza por las definiciones específicas creadas por
el compilador. Como Rust compila el código genérico en código que especifica el
tipo en cada instancia, no pagamos ningún coste en tiempo de ejecución por usar
genéricos. Cuando el código se ejecuta, se comporta igual que si hubiéramos
duplicado cada definición a mano. El proceso de monomorfización hace que los genéricos de
Rust sean extremadamente eficientes en tiempo de ejecución.
