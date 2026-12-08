## ¿Qué es la propiedad? {#what-is-ownership}

La _propiedad_ (*ownership*) es un conjunto de reglas que determinan cómo
un programa Rust gestiona la memoria. Todos los programas tienen que gestionar
la forma en que usan la memoria de una computadora mientras se ejecutan. Algunos
lenguajes tienen recolección de basura que busca periódicamente la memoria que
ya no se usa mientras el programa se ejecuta; en otros lenguajes, quien programa
debe asignar y liberar la memoria explícitamente. Rust usa un tercer enfoque: la
memoria se gestiona mediante un sistema de propiedad con un conjunto de reglas
que el compilador comprueba. Si se infringe alguna de las reglas, el programa no
compilará. Ninguna de las características de la propiedad ralentizará tu
programa mientras se ejecuta.

Como la propiedad es un concepto nuevo para muchas personas que programan, lleva
algún tiempo acostumbrarse a ella. La buena noticia es que cuanto más
experiencia adquieras con Rust y con las reglas del sistema de propiedad, más
fácil te resultará desarrollar de forma natural código seguro y eficiente.
¡Persevera!

Cuando entiendas la propiedad, tendrás una base sólida para comprender las
características que hacen único a Rust. En este capítulo aprenderás la propiedad
trabajando con algunos ejemplos centrados en una estructura de datos muy común:
las cadenas de texto.

> ### La pila y el montículo {#the-stack-and-the-heap}
>
> Muchos lenguajes de programación no te obligan a pensar en la pila y el
> montículo con frecuencia. Pero en un lenguaje de programación de sistemas como
> Rust, que un valor esté en la pila o en el montículo afecta a cómo se comporta
> el lenguaje y a las razones por las que tienes que tomar ciertas decisiones.
> Más adelante en este capítulo describiremos partes de la propiedad en relación
> con la pila y el montículo, así que aquí va una breve explicación como
> preparación.
>
> Tanto la pila (*stack*) como el montículo (*heap*) son partes de la memoria de
> las que tu código puede disponer en tiempo de ejecución, pero están
> estructuradas de formas distintas. La pila almacena valores en el orden en que
> los recibe y los elimina en el orden inverso. A esto se le llama _último en
> entrar, primero en salir_ (*last in, first out*, LIFO). Piensa en una pila de
> platos: cuando añades más platos, los colocas encima de los demás, y cuando
> necesitas un plato, tomas el de arriba. ¡Añadir o quitar platos del medio o de
> la base no funcionaría tan bien! Añadir datos se llama _apilar_ (*push*), y
> quitar datos se llama _desapilar_ (*pop*). Todos los datos almacenados en la
> pila deben tener un tamaño conocido y fijo. Los datos cuyo tamaño se desconoce
> en tiempo de compilación, o cuyo tamaño puede cambiar, deben almacenarse en el
> montículo.
>
> El montículo está menos organizado: cuando colocas datos en el montículo,
> solicitas una cantidad de espacio determinada. El asignador de memoria busca
> un hueco vacío en el montículo que sea lo bastante grande, lo marca como en
> uso y devuelve un _puntero_, que es la dirección de esa ubicación. Este
> proceso se llama _asignar en el montículo_ y a veces se abrevia simplemente
> como _asignar_ (apilar valores en la pila no se considera asignar). Como el
> puntero al montículo tiene un tamaño conocido y fijo, puedes almacenar el
> puntero en la pila, pero cuando quieras los datos reales, debes seguir el
> puntero. Piensa en lo que ocurre cuando llegas a un restaurante. Al entrar,
> indicas cuántas personas hay en tu grupo, y quien te recibe busca una mesa
> vacía en la que quepan todos y te lleva hasta ella. Si alguien de tu grupo
> llega tarde, puede preguntar dónde te has sentado para encontrarte.
>
> Apilar es más rápido que asignar en el montículo porque el asignador nunca
> tiene que buscar un lugar donde guardar los datos nuevos; esa ubicación está
> siempre en la parte superior de la pila. En comparación, asignar espacio en el
> montículo requiere más trabajo, porque el asignador primero debe encontrar un
> espacio lo bastante grande para contener los datos y después llevar la
> contabilidad interna necesaria para preparar la siguiente asignación.
>
> Acceder a los datos del montículo suele ser más lento que acceder a los datos
> de la pila, porque hay que seguir un puntero para llegar a ellos. Los
> procesadores actuales son más rápidos si no tienen que saltar tanto por la
> memoria. Si seguimos con la analogía, imagina a una persona que atiende las
> mesas de un restaurante y toma los pedidos de muchas mesas. Lo más eficiente
> es tomar todos los pedidos de una mesa antes de pasar a la siguiente. Tomar un
> pedido de la mesa A, luego uno de la mesa B, después otro de la A y luego otro
> de la B sería un proceso mucho más lento. Del mismo modo, un procesador suele
> rendir mejor si trabaja con datos que están cerca de otros datos (como ocurre
> en la pila) en lugar de con datos más dispersos (como puede ocurrir en el
> montículo).
>
> Cuando tu código llama a una función, los valores que se pasan a la función
> (incluidos, posiblemente, punteros a datos del montículo) y las variables
> locales de la función se apilan. Cuando la función termina, esos valores se
> desapilan.
>
> Llevar la cuenta de qué partes del código usan qué datos del montículo,
> minimizar la cantidad de datos duplicados en el montículo y limpiar los datos
> del montículo que no se usan para no quedarte sin espacio son problemas que
> aborda la propiedad. Una vez que entiendas la propiedad, no necesitarás pensar
> en la pila y el montículo con mucha frecuencia. Pero saber que el propósito
> principal de la propiedad es gestionar los datos del montículo puede ayudarte
> a explicar por qué funciona como lo hace.

### Reglas de la propiedad {#ownership-rules}

Primero, veamos las reglas de la propiedad. Tenlas en cuenta mientras trabajamos
con los ejemplos que las ilustran:

- Cada valor en Rust tiene un _propietario_.
- Solo puede haber un propietario a la vez.
- Cuando el propietario sale del ámbito, el valor se liberará.

### El ámbito de las variables {#variable-scope}

Ahora que hemos superado la sintaxis básica de Rust, no incluiremos todo el
código `fn main() {` en los ejemplos, así que si vas siguiendo el libro,
asegúrate de colocar manualmente los siguientes ejemplos dentro de una función
`main`. Como resultado, nuestros ejemplos serán un poco más concisos y nos
permitirán centrarnos en los detalles reales en lugar del código repetitivo.

Como primer ejemplo de propiedad, veremos el ámbito de algunas variables. Un
_ámbito_ es la región de un programa en la que un elemento es válido. Toma la
siguiente variable:

```rust
let s = "hello";
```

La variable `s` hace referencia a un literal de cadena, cuyo valor está
codificado directamente en el texto de nuestro programa. La variable es válida
desde el punto en que se declara hasta el final del ámbito actual. El listado
4-1 muestra un programa con comentarios que indican dónde sería válida la
variable `s`.

<Listing number="4-1" caption="Una variable y el ámbito en el que es válida">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-01/src/main.rs:here}}
```

</Listing>

En otras palabras, hay dos momentos importantes aquí:

- Cuando `s` _entra_ en el ámbito, es válida.
- Sigue siendo válida hasta que _sale_ del ámbito.

En este punto, la relación entre los ámbitos y la validez de las variables es
similar a la de otros lenguajes de programación. Ahora ampliaremos esta idea
presentando el tipo `String`.

### El tipo `String` {#the-string-type}

Para ilustrar las reglas de la propiedad, necesitamos un tipo de datos más
complejo que los que vimos en la sección [«Tipos de datos»][data-types]<!--
ignore --> del capítulo 3. Los tipos vistos anteriormente tienen un tamaño
conocido, pueden almacenarse en la pila y desapilarse cuando termina su ámbito,
y pueden copiarse rápida y trivialmente para crear una instancia nueva e
independiente si otra parte del código necesita usar el mismo valor en un ámbito
diferente. Pero queremos examinar datos que se almacenan en el montículo y
explorar cómo sabe Rust cuándo limpiar esos datos, y el tipo `String` es un
excelente ejemplo.

Nos centraremos en las partes de `String` relacionadas con la propiedad. Estos
aspectos también se aplican a otros tipos de datos complejos, ya los
proporcione la biblioteca estándar o los crees tú. Hablaremos de los aspectos de
`String` que no tienen que ver con la propiedad en el
[capítulo 8][ch8]<!-- ignore -->.

Ya hemos visto literales de cadena, en los que un valor de cadena está
codificado directamente en nuestro programa. Los literales de cadena son
prácticos, pero no son adecuados para todas las situaciones en las que podríamos
querer usar texto. Una razón es que son inmutables. Otra es que no todos los
valores de cadena pueden conocerse cuando escribimos el código: por ejemplo, ¿y
si queremos recibir la entrada de la persona usuaria y almacenarla? Para estas
situaciones Rust tiene el tipo `String`. Este tipo gestiona datos asignados en
el montículo y, por tanto, puede almacenar una cantidad de texto que
desconocemos en tiempo de compilación. Puedes crear un `String` a partir de un
literal de cadena usando la función `from`, así:

```rust
let s = String::from("hello");
```

El operador de doble dos puntos `::` nos permite colocar esta función `from`
concreta dentro del espacio de nombres del tipo `String` en lugar de usar un
nombre como `string_from`. Hablaremos más de esta sintaxis en la sección
[«Métodos»][methods]<!-- ignore --> del capítulo 5, y cuando hablemos de
espacios de nombres con módulos en [«Rutas para referirse a un elemento del
árbol de módulos»][paths-module-tree]<!-- ignore --> en el capítulo 7.

Este tipo de cadena _sí_ puede mutarse:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-01-can-mutate-string/src/main.rs:here}}
```

Entonces, ¿cuál es la diferencia? ¿Por qué `String` puede mutarse pero los
literales no? La diferencia está en cómo gestionan la memoria estos dos tipos.

### Memoria y asignación {#memory-and-allocation}

En el caso de un literal de cadena, conocemos el contenido en tiempo de
compilación, así que el texto se incorpora directamente al ejecutable final.
Por eso los literales de cadena son rápidos y eficientes. Pero estas propiedades
se deben únicamente a la inmutabilidad del literal de cadena. Por desgracia, no
podemos incluir un bloque de memoria en el binario para cada fragmento de texto
cuyo tamaño se desconoce en tiempo de compilación y que podría cambiar mientras
se ejecuta el programa.

Con el tipo `String`, para admitir un fragmento de texto mutable que pueda
crecer, necesitamos asignar en el montículo una cantidad de memoria, desconocida
en tiempo de compilación, para contener el texto. Esto significa que:

- La memoria debe solicitarse al asignador de memoria en tiempo de ejecución.
- Necesitamos una forma de devolver esa memoria al asignador cuando hayamos
  terminado con nuestro `String`.

La primera parte la hacemos nosotros: cuando llamamos a `String::from`, su
implementación solicita la memoria que necesita. Esto es prácticamente universal
en los lenguajes de programación.

Sin embargo, la segunda parte es diferente. En los lenguajes con un _recolector
de basura (GC)_, el GC lleva la cuenta de la memoria que ya no se usa y la
limpia, y nosotros no tenemos que pensar en ello. En la mayoría de los lenguajes
sin GC, es responsabilidad nuestra identificar cuándo deja de usarse la memoria
y llamar al código que la libera explícitamente, igual que hicimos al
solicitarla. Hacerlo correctamente ha sido históricamente un problema de
programación difícil. Si nos olvidamos, desperdiciamos memoria. Si lo hacemos
demasiado pronto, tendremos una variable no válida. Si lo hacemos dos veces,
también es un error. Necesitamos emparejar exactamente un `allocate` con
exactamente un `free`.

Rust toma un camino diferente: la memoria se devuelve automáticamente cuando la
variable que la posee sale del ámbito. Aquí tienes una versión de nuestro
ejemplo de ámbito del listado 4-1 usando un `String` en lugar de un literal de
cadena:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-02-string-scope/src/main.rs:here}}
```

Hay un momento natural en el que podemos devolver al asignador la memoria que
necesita nuestro `String`: cuando `s` sale del ámbito. Cuando una variable sale
del ámbito, Rust llama por nosotros a una función especial. Esta función se
llama `drop`, y es donde quien escribió `String` puede colocar el código que
devuelve la memoria. Rust llama a `drop` automáticamente al llegar a la llave de
cierre.

> Nota: En C++, este patrón de liberar recursos al final del tiempo de vida de
> un elemento se denomina a veces _Resource Acquisition Is Initialization_
> (RAII, «la adquisición de recursos es la inicialización»). La función `drop`
> de Rust te resultará familiar si has usado patrones RAII.

Este patrón tiene un impacto profundo en la forma de escribir código Rust.
Ahora puede parecer sencillo, pero el comportamiento del código puede resultar
inesperado en situaciones más complicadas, cuando queremos que varias variables
usen los datos que hemos asignado en el montículo. Veamos algunas de esas
situaciones.

<!-- Old headings. Do not remove or links may break. -->

<a id="ways-variables-and-data-interact-move"></a>

#### Interacción entre variables y datos: movimiento {#variables-and-data-interacting-with-move}

Varias variables pueden interactuar con los mismos datos de distintas formas en
Rust. El listado 4-2 muestra un ejemplo con un entero.

<Listing number="4-2" caption="Asignar el valor entero de la variable `x` a `y`">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-02/src/main.rs:here}}
```

</Listing>

Probablemente podamos adivinar qué hace: «Vincula el valor `5` a `x`; después,
hace una copia del valor de `x` y la vincula a `y`». Ahora tenemos dos variables,
`x` e `y`, y ambas valen `5`. Esto es efectivamente lo que ocurre, porque los
enteros son valores simples de tamaño conocido y fijo, y estos dos valores `5`
se apilan.

Ahora veamos la versión con `String`:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-03-string-move/src/main.rs:here}}
```

Esto se parece mucho, así que podríamos suponer que funcionaría de la misma
manera: es decir, la segunda línea haría una copia del valor de `s1` y la
vincularía a `s2`. Pero no es exactamente lo que ocurre.

Echa un vistazo a la figura 4-1 para ver qué le pasa a `String` internamente. Un
`String` está formado por tres partes, mostradas a la izquierda: un puntero a la
memoria que contiene el texto de la cadena, una longitud y una capacidad. Este
grupo de datos se almacena en la pila. A la derecha está la memoria del
montículo que contiene el texto.

<img alt="Dos tablas: la primera tabla contiene la representación de s1 en la
pila, formada por su longitud (5), su capacidad (5) y un puntero al primer valor
de la segunda tabla. La segunda tabla contiene la representación de los datos de
la cadena en el montículo, byte a byte." src="img/trpl04-01.svg" class="center"
style="width: 50%;" />

<span class="caption">Figura 4-1: La representación en memoria de un `String`
que contiene el valor `"hello"` vinculado a `s1`</span>

La longitud es la cantidad de memoria, en bytes, que el contenido del `String`
está usando actualmente. La capacidad es la cantidad total de memoria, en bytes,
que el `String` ha recibido del asignador. La diferencia entre longitud y
capacidad importa, pero no en este contexto, así que por ahora está bien ignorar
la capacidad.

Cuando asignamos `s1` a `s2`, se copian los datos del `String`, lo que significa
que copiamos el puntero, la longitud y la capacidad que están en la pila. No
copiamos los datos del montículo a los que se refiere el puntero. En otras
palabras, la representación de los datos en memoria se parece a la figura 4-2.

<img alt="Tres tablas: las tablas s1 y s2 representan esas cadenas en la pila,
respectivamente, y ambas apuntan a los mismos datos de cadena en el montículo."
src="img/trpl04-02.svg" class="center" style="width: 50%;" />

<span class="caption">Figura 4-2: La representación en memoria de la variable
`s2`, que tiene una copia del puntero, la longitud y la capacidad de `s1`</span>

La representación _no_ se parece a la figura 4-3, que es el aspecto que tendría
la memoria si Rust copiara también los datos del montículo. Si Rust hiciera eso,
la operación `s2 = s1` podría ser muy costosa en términos de rendimiento en
tiempo de ejecución si los datos del montículo fueran grandes.

<img alt="Cuatro tablas: dos tablas que representan los datos de la pila para
s1 y s2, y cada una apunta a su propia copia de los datos de la cadena en el
montículo." src="img/trpl04-03.svg" class="center" style="width: 50%;" />

<span class="caption">Figura 4-3: Otra posibilidad para lo que podría hacer
`s2 = s1` si Rust copiara también los datos del montículo</span>

Antes dijimos que, cuando una variable sale del ámbito, Rust llama
automáticamente a la función `drop` y limpia la memoria del montículo de esa
variable. Pero la figura 4-2 muestra que los punteros de ambas variables apuntan
a la misma ubicación. Esto es un problema: cuando `s2` y `s1` salgan del ámbito,
ambas intentarán liberar la misma memoria. Esto se conoce como error de _doble
liberación_ (*double free*) y es uno de los errores de seguridad de memoria que
mencionamos antes. Liberar memoria dos veces puede provocar corrupción de
memoria, lo que a su vez puede dar lugar a vulnerabilidades de seguridad.

Para garantizar la seguridad de memoria, después de la línea `let s2 = s1;`,
Rust considera que `s1` ya no es válida. Por lo tanto, Rust no necesita liberar
nada cuando `s1` sale del ámbito. Comprueba qué ocurre si intentas usar `s1`
después de crear `s2`; no funcionará:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-04-cant-use-after-move/src/main.rs:here}}
```

Obtendrás un error como este, porque Rust te impide usar la variable
invalidada:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-04-cant-use-after-move/output.txt}}
```

Si has oído hablar de los términos _copia superficial_ (*shallow copy*) y _copia
profunda_ (*deep copy*) mientras trabajabas con otros lenguajes, el concepto de
copiar el puntero, la longitud y la capacidad sin copiar los datos probablemente
te suene a hacer una copia superficial. Pero como Rust también invalida la
primera variable, no se llama copia superficial, sino _movimiento_ (*move*). En
este ejemplo diríamos que `s1` se _movió_ a `s2`. Así que lo que ocurre realmente
se muestra en la figura 4-4.

<img alt="Tres tablas: las tablas s1 y s2 representan esas cadenas en la pila,
respectivamente, y ambas apuntan a los mismos datos de cadena en el montículo.
La tabla s1 está atenuada porque s1 ya no es válida; solo s2 puede usarse para
acceder a los datos del montículo." src="img/trpl04-04.svg" class="center" style="width:
50%;" />

<span class="caption">Figura 4-4: La representación en memoria después de que
`s1` haya quedado invalidada</span>

¡Eso resuelve nuestro problema! Con solo `s2` válida, cuando salga del ámbito
será ella sola la que libere la memoria, y habremos terminado.

Además, esto implica una decisión de diseño: Rust nunca creará automáticamente
copias «profundas» de tus datos. Por lo tanto, puedes suponer que cualquier
copia _automática_ resulta económica en términos de rendimiento en tiempo de
ejecución.

#### Ámbito y asignación {#scope-and-assignment}

Lo inverso también se cumple en la relación entre los ámbitos, la propiedad y la
liberación de memoria mediante la función `drop`. Cuando asignas un valor
completamente nuevo a una variable existente, Rust llama a `drop` y libera
inmediatamente la memoria del valor original. Considera este código, por
ejemplo:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-04b-replacement-drop/src/main.rs:here}}
```

Inicialmente declaramos una variable `s` y la vinculamos a un `String` con el
valor `"hello"`. Después creamos inmediatamente un `String` nuevo con el valor
`"ahoy"` y lo asignamos a `s`. En este punto, nada hace referencia al valor
original del montículo. La figura 4-5 ilustra los datos de la pila y del
montículo en ese momento:

<img alt="Una tabla que representa el valor de la cadena en la pila, que apunta
a la segunda pieza de datos de cadena (ahoy) en el montículo, mientras que los
datos originales de la cadena (hello) están atenuados porque ya no se puede
acceder a ellos." src="img/trpl04-05.svg" class="center" style="width: 50%;" />

<span class="caption">Figura 4-5: La representación en memoria después de que el
valor inicial se haya reemplazado por completo</span>

Por lo tanto, la cadena original sale del ámbito de inmediato. Rust ejecutará la
función `drop` sobre ella y su memoria se liberará de inmediato. Cuando
imprimamos el valor al final, será `"ahoy, world!"`.

<!-- Old headings. Do not remove or links may break. -->

<a id="ways-variables-and-data-interact-clone"></a>

#### Interacción entre variables y datos: clonación {#variables-and-data-interacting-with-clone}

Si _sí_ queremos hacer una copia profunda de los datos del montículo del
`String`, y no solo de los datos de la pila, podemos usar un método muy común
llamado `clone`. Hablaremos de la sintaxis de métodos en el capítulo 5, pero como
los métodos son una característica común en muchos lenguajes de programación,
probablemente ya los hayas visto antes.

Aquí tienes un ejemplo del método `clone` en acción:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-05-clone/src/main.rs:here}}
```

Esto funciona perfectamente y produce de forma explícita el comportamiento
mostrado en la figura 4-3, donde los datos del montículo _sí_ se copian.

Cuando ves una llamada a `clone`, sabes que se está ejecutando código arbitrario
y que ese código puede ser costoso. Es un indicador visual de que está pasando
algo diferente.

#### Datos solo en la pila: `Copy` {#stack-only-data-copy}

Hay otro detalle del que aún no hemos hablado. Este código que usa enteros
—parte del cual se mostró en el listado 4-2— funciona y es válido:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-06-copy/src/main.rs:here}}
```

Pero este código parece contradecir lo que acabamos de aprender: no tenemos una
llamada a `clone`, pero `x` sigue siendo válida y no se movió a `y`.

La razón es que los tipos como los enteros, que tienen un tamaño conocido en
tiempo de compilación, se almacenan por completo en la pila, así que copiar los
valores reales es rápido. Eso significa que no hay motivo para impedir que `x`
siga siendo válida después de crear la variable `y`. En otras palabras, aquí no
hay diferencia entre copia profunda y superficial, así que llamar a `clone` no
haría nada distinto de la copia superficial habitual, y podemos omitirlo.

Rust tiene una anotación especial, el trait `Copy`, que podemos aplicar a los
tipos que se almacenan en la pila, como los enteros (hablaremos más de los
traits en el [capítulo 10][traits]<!-- ignore -->). Si un tipo implementa el
trait `Copy`, las variables de ese tipo no se mueven, sino que se copian de
forma trivial, por lo que siguen siendo válidas después de asignarlas a otra
variable.

Rust no nos permitirá anotar un tipo con `Copy` si el tipo, o alguna de sus
partes, ha implementado el trait `Drop`. Si el tipo necesita que ocurra algo
especial cuando el valor sale del ámbito y añadimos la anotación `Copy` a ese
tipo, obtendremos un error en tiempo de compilación. Para saber cómo añadir la
anotación `Copy` a tu tipo para implementar el trait, consulta [«Traits
derivables»][derivable-traits]<!-- ignore --> en el apéndice C.

Entonces, ¿qué tipos implementan el trait `Copy`? Puedes consultar la
documentación del tipo en cuestión para asegurarte, pero como regla general,
cualquier grupo de valores escalares simples puede implementar `Copy`, y nada
que requiera asignación de memoria o sea una forma de recurso puede implementar
`Copy`. Estos son algunos de los tipos que implementan `Copy`:

- Todos los tipos enteros, como `u32`.
- El tipo booleano, `bool`, con los valores `true` y `false`.
- Todos los tipos de coma flotante, como `f64`.
- El tipo carácter, `char`.
- Las tuplas, si solo contienen tipos que también implementan `Copy`. Por
  ejemplo, `(i32, i32)` implementa `Copy`, pero `(i32, String)` no.

### La propiedad y las funciones {#ownership-and-functions}

La mecánica de pasar un valor a una función es similar a la de asignar un valor
a una variable. Pasar una variable a una función la moverá o la copiará, al
igual que una asignación. El listado 4-3 tiene un ejemplo con algunas
anotaciones que muestran dónde entran y salen del ámbito las variables.

<Listing number="4-3" file-name="src/main.rs" caption="Funciones con la propiedad y el ámbito anotados">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-03/src/main.rs}}
```

</Listing>

Si intentáramos usar `s` después de la llamada a `takes_ownership`, Rust
produciría un error en tiempo de compilación. Estas comprobaciones estáticas nos
protegen de los errores. Intenta añadir a `main` código que use `s` y `x` para
ver dónde puedes usarlas y dónde las reglas de la propiedad te lo impiden.

### Valores de retorno y ámbito {#return-values-and-scope}

Devolver valores también puede transferir la propiedad. El listado 4-4 muestra
un ejemplo de una función que devuelve algún valor, con anotaciones similares a
las del listado 4-3.

<Listing number="4-4" file-name="src/main.rs" caption="Transferir la propiedad de los valores de retorno">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-04/src/main.rs}}
```

</Listing>

La propiedad de una variable sigue el mismo patrón siempre: asignar un valor a
otra variable lo mueve. Cuando una variable que incluye datos en el montículo
sale del ámbito, `drop` limpiará el valor, a menos que la propiedad de los datos
se haya movido a otra variable.

Aunque esto funciona, tomar la propiedad y luego devolverla en cada función es
un poco tedioso. ¿Y si queremos que una función use un valor sin tomar su
propiedad? Resulta bastante molesto que todo lo que pasamos también tenga que
devolverse si queremos usarlo de nuevo, además de cualquier dato resultante del
cuerpo de la función que quizá también queramos devolver.

Rust sí nos permite devolver varios valores usando una tupla, como se muestra en
el listado 4-5.

<Listing number="4-5" file-name="src/main.rs" caption="Devolver la propiedad de los parámetros">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-05/src/main.rs}}
```

</Listing>

Pero esto es demasiada ceremonia y mucho trabajo para un concepto que debería
ser habitual. Por suerte para nosotros, Rust tiene una característica para usar
un valor sin transferir la propiedad: las referencias.

[data-types]: ch03-02-data-types.html#data-types
[ch8]: ch08-02-strings.html
[traits]: ch10-02-traits.html
[derivable-traits]: appendix-03-derivable-traits.html
[methods]: ch05-03-method-syntax.html#methods
[paths-module-tree]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
