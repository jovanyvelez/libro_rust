## Variables y mutabilidad {#variables-and-mutability}

Como se mencionó en la sección [«Almacenar valores con
variables»][storing-values-with-variables]<!-- ignore -->, por defecto, las
variables son inmutables. Esta es una de las muchas formas en que Rust te
empuja a escribir tu código aprovechando la seguridad y la facilidad de
concurrencia que Rust ofrece. Sin embargo, sigues teniendo la opción de hacer
que tus variables sean mutables. Veamos cómo y por qué Rust te anima a preferir
la inmutabilidad y por qué a veces podrías querer renunciar a ella.

Cuando una variable es inmutable, una vez que un valor se vincula a un nombre,
no puedes cambiar ese valor. Para ilustrarlo, genera un proyecto nuevo llamado
_variables_ en tu directorio _projects_ con `cargo new variables`.

Después, en tu nuevo directorio _variables_, abre _src/main.rs_ y reemplaza su
código por el siguiente, que todavía no compilará:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-01-variables-are-immutable/src/main.rs}}
```

Guarda y ejecuta el programa con `cargo run`. Deberías recibir un mensaje de
error relacionado con la inmutabilidad, como se muestra en esta salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-01-variables-are-immutable/output.txt}}
```

Este ejemplo muestra cómo el compilador te ayuda a encontrar errores en tus
programas. Los errores del compilador pueden ser frustrantes, pero en realidad
solo significan que tu programa todavía no está haciendo de forma segura lo que
quieres que haga; ¡_no_ significan que no sepas programar! Quienes ya tienen
experiencia en Rust, los Rustaceans, también siguen recibiendo errores del
compilador.

Recibiste el mensaje de error `` cannot assign twice to immutable variable `x` ``
porque intentaste asignar un segundo valor a la variable inmutable `x`.

Es importante que recibamos errores en tiempo de compilación cuando intentamos
cambiar un valor designado como inmutable, porque esta misma situación puede
provocar errores. Si una parte de nuestro código funciona con la suposición de
que un valor nunca cambiará y otra parte del código cambia ese valor, es posible
que la primera parte no haga lo que se diseñó para hacer. La causa de este tipo
de error puede ser difícil de rastrear a posteriori, sobre todo cuando la
segunda pieza de código cambia el valor solo _a veces_. El compilador de Rust
garantiza que, cuando afirmas que un valor no cambiará, realmente no cambiará,
así que no tienes que llevar la cuenta tú mismo. Por lo tanto, tu código es más
fácil de razonar.

Pero la mutabilidad puede ser muy útil y puede hacer que el código sea más
cómodo de escribir. Aunque las variables son inmutables por defecto, puedes
hacerlas mutables añadiendo `mut` delante del nombre de la variable, como hiciste
en el [capítulo 2][storing-values-with-variables]<!-- ignore -->. Añadir `mut`
también transmite intención a quienes lean el código en el futuro, ya que indica
que otras partes del código cambiarán el valor de esta variable.

Por ejemplo, cambiemos _src/main.rs_ por lo siguiente:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-02-adding-mut/src/main.rs}}
```

Cuando ejecutamos el programa ahora, obtenemos esto:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-02-adding-mut/output.txt}}
```

Podemos cambiar el valor vinculado a `x` de `5` a `6` cuando se usa `mut`. En
última instancia, decidir si usar mutabilidad o no depende de ti y de lo que
consideres más claro en esa situación concreta.

<!-- Old headings. Do not remove or links may break. -->
<a id="constants"></a>

### Declaración de constantes {#declaring-constants}

Al igual que las variables inmutables, las _constantes_ son valores vinculados a
un nombre que no pueden cambiar, pero hay algunas diferencias entre constantes y
variables.

Primero, no puedes usar `mut` con constantes. Las constantes no solo son
inmutables por defecto: son siempre inmutables. Las constantes se declaran con
la palabra clave `const` en lugar de `let`, y el tipo del valor _debe_ anotarse.
Trataremos los tipos y las anotaciones de tipo en la siguiente sección,
[«Tipos de datos»][data-types]<!-- ignore -->, así que no te preocupes por los
detalles ahora. Solo ten en cuenta que siempre debes anotar el tipo.

Las constantes pueden declararse en cualquier ámbito, incluido el ámbito global,
lo que las hace útiles para valores que muchas partes del código necesitan
conocer.

La última diferencia es que una constante solo puede asignarse a una expresión
constante, no al resultado de un valor que solo podría calcularse en tiempo de
ejecución.

Aquí tienes un ejemplo de declaración de una constante:

```rust
const THREE_HOURS_IN_SECONDS: u32 = 60 * 60 * 3;
```

El nombre de la constante es `THREE_HOURS_IN_SECONDS`, y su valor es el
resultado de multiplicar 60 (el número de segundos de un minuto) por 60 (el
número de minutos de una hora) por 3 (el número de horas que queremos contar en
este programa). La convención de nombres de Rust para constantes es usar todo en
mayúsculas con guiones bajos entre las palabras. El compilador puede evaluar un
conjunto limitado de operaciones en tiempo de compilación, lo que nos permite
escribir este valor de una forma más fácil de entender y verificar, en lugar de
asignar a esta constante el valor 10 800. Consulta la [sección de la referencia
de Rust sobre evaluación de constantes][const-eval] para obtener más información
sobre qué operaciones pueden usarse al declarar constantes.

Las constantes son válidas durante todo el tiempo que se ejecuta un programa,
dentro del ámbito en el que se declararon. Esta propiedad hace que las
constantes sean útiles para valores del dominio de tu aplicación que varias
partes del programa podrían necesitar conocer, como el número máximo de puntos
que puede ganar cualquier jugador de un juego o la velocidad de la luz.

Poner nombre como constantes a los valores codificados directamente que se usan
en todo el programa ayuda a transmitir el significado de esos valores a quienes
mantengan el código en el futuro. También ayuda a tener un solo lugar en el
código que habría que cambiar si el valor codificado directamente necesitara
actualizarse en el futuro.

### Sombreado {#shadowing}

Como viste en el tutorial del juego de adivinanzas del [capítulo
2][comparing-the-guess-to-the-secret-number]<!-- ignore -->, puedes declarar una
variable nueva con el mismo nombre que una anterior. Se dice que la primera
variable queda _sombreada_ (*shadowed*) por la segunda, lo que significa que la
segunda es la que verá el compilador cuando uses el nombre de la variable. Este
fenómeno se conoce como _sombreado_ (*shadowing*). En efecto, la segunda
variable oculta a la primera y se queda con cualquier uso del nombre de la
variable hasta que ella misma quede sombreada o termine el ámbito. Podemos
sombrear una variable usando el mismo nombre y repitiendo el uso de la palabra
clave `let`, así:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-03-shadowing/src/main.rs}}
```

Este programa primero vincula `x` al valor `5`. Después crea una variable nueva
`x` repitiendo `let x =`, toma el valor original y le suma `1`, de modo que el
valor de `x` es `6`. Luego, dentro de un ámbito interno creado con las llaves,
la tercera sentencia `let` también sombrea `x` y crea una variable nueva,
multiplicando el valor anterior por `2` para que `x` valga `12`. Cuando ese
ámbito termina, el sombreado interno acaba y `x` vuelve a ser `6`. Cuando
ejecutamos este programa, produce la siguiente salida:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-03-shadowing/output.txt}}
```

El sombreado se diferencia de marcar una variable como `mut` en que obtendremos
un error en tiempo de compilación si por accidente intentamos reasignar a esa
variable sin usar la palabra clave `let`. Al usar `let`, podemos hacer algunas
transformaciones sobre un valor, pero la variable será inmutable una vez
completadas esas transformaciones.

La otra diferencia entre `mut` y el sombreado es que, como en realidad estamos
creando una variable nueva cuando usamos la palabra clave `let` de nuevo,
podemos cambiar el tipo del valor y reutilizar el mismo nombre. Por ejemplo,
supongamos que nuestro programa pide a la persona usuaria que indique cuántos
espacios quiere entre un texto introduciendo caracteres de espacio, y después
queremos almacenar esa entrada como un número:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-04-shadowing-can-change-types/src/main.rs:here}}
```

La primera variable `spaces` es de tipo cadena, y la segunda variable `spaces`
es de tipo numérico. Así, el sombreado nos ahorra tener que inventar nombres
distintos, como `spaces_str` y `spaces_num`; en su lugar, podemos reutilizar el
nombre más simple `spaces`. Sin embargo, si intentamos usar `mut` para esto,
como se muestra aquí, obtendremos un error en tiempo de compilación:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-05-mut-cant-change-types/src/main.rs:here}}
```

El error dice que no podemos mutar el tipo de una variable:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-05-mut-cant-change-types/output.txt}}
```

Ahora que hemos explorado cómo funcionan las variables, veamos más tipos de
datos que pueden tener.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[data-types]: ch03-02-data-types.html#data-types
[storing-values-with-variables]: ch02-00-guessing-game-tutorial.html#storing-values-with-variables
[const-eval]: https://doc.rust-lang.org/reference/const_eval.html
