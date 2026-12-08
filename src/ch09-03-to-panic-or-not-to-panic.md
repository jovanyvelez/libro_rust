## ¿`panic!` o no `panic!`? {#to-panic-or-not-to-panic}

Entonces, ¿cómo decides cuándo debes llamar a `panic!` y cuándo debes devolver
`Result`? Cuando el código entra en panic, no hay forma de recuperarse. Podrías
llamar a `panic!` ante cualquier situación de error, haya o no una forma posible
de recuperarse, pero entonces estarías tomando, en nombre del código que llama,
la decisión de que esa situación es irrecuperable. Cuando eliges devolver un
valor `Result`, le das opciones al código que llama. Este puede optar por
intentar recuperarse de la forma que sea adecuada para su situación, o puede
decidir que un valor `Err` en este caso es irrecuperable, de modo que puede
llamar a `panic!` y convertir tu error recuperable en uno irrecuperable. Por lo
tanto, devolver `Result` es una buena opción predeterminada cuando defines una
función que podría fallar.

En situaciones como los ejemplos, el código de prototipo y las pruebas, es más
apropiado escribir código que entre en panic en lugar de devolver un `Result`.
Veamos por qué y después analicemos situaciones en las que el compilador no
puede saber que el fallo es imposible, pero tú, como persona, sí puedes darte
cuenta. El capítulo concluirá con algunas pautas generales sobre cómo decidir si
conviene entrar en panic en el código de una biblioteca.

### Ejemplos, código de prototipo y pruebas {#examples-prototype-code-and-tests}

Cuando escribes un ejemplo para ilustrar algún concepto, incluir además código
robusto de manejo de errores puede hacer que el ejemplo sea menos claro. En los
ejemplos se entiende que una llamada a un método como `unwrap`, que podría
entrar en panic, sirve como marcador de posición del modo en que querrías que tu
aplicación manejara los errores, que puede variar según lo que haga el resto de
tu código.

De forma similar, los métodos `unwrap` y `expect` resultan muy útiles cuando
estás creando un prototipo y todavía no estás listo para decidir cómo manejar
los errores. Dejan marcadores claros en tu código para cuando estés listo para
hacer que tu programa sea más robusto.

Si una llamada a un método falla en una prueba, querrás que falle toda la
prueba, aunque ese método no sea la funcionalidad que se está probando. Como
`panic!` es la forma en que se marca una prueba como fallida, llamar a `unwrap`
o `expect` es exactamente lo que debería ocurrir.

<!-- Old headings. Do not remove or links may break. -->

<a id="cases-in-which-you-have-more-information-than-the-compiler"></a>

### Cuando tienes más información que el compilador {#when-you-have-more-information-than-the-compiler}

También sería apropiado llamar a `expect` cuando tienes alguna otra lógica que
garantiza que el `Result` tendrá un valor `Ok`, pero esa lógica no es algo que
el compilador comprenda. Seguirás teniendo un valor `Result` que debes manejar:
cualquier operación a la que llames seguirá teniendo, en general, la posibilidad
de fallar, aunque sea lógicamente imposible en tu situación concreta. Si puedes
asegurarte, inspeccionando el código manualmente, de que nunca tendrás una
variante `Err`, es perfectamente aceptable llamar a `expect` y documentar en el
texto del argumento el motivo por el que crees que nunca tendrás una variante
`Err`. Aquí tienes un ejemplo:

```rust
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-08-unwrap-that-cant-fail/src/main.rs:here}}
```

Estamos creando una instancia de `IpAddr` analizando una cadena codificada
directamente. Podemos ver que `127.0.0.1` es una dirección IP válida, así que es
aceptable usar `expect` aquí. Sin embargo, el hecho de que la cadena sea válida
y esté codificada directamente no cambia el tipo de retorno del método `parse`:
seguimos obteniendo un valor `Result`, y el compilador seguirá obligándonos a
manejar el `Result` como si la variante `Err` fuera una posibilidad, porque no
es lo bastante inteligente para ver que esta cadena siempre es una dirección IP
válida. Si la cadena de la dirección IP viniera de una persona usuaria en lugar
de estar codificada directamente en el programa y, por lo tanto, _sí_ tuviera la
posibilidad de fallar, sin duda querríamos manejar el `Result` de una forma más
robusta. Mencionar la suposición de que esta dirección IP está codificada
directamente nos llevará a cambiar `expect` por un código de manejo de errores
mejor si, en el futuro, necesitamos obtener la dirección IP de alguna otra
fuente.

### Pautas para el manejo de errores {#guidelines-for-error-handling}

Es aconsejable que tu código entre en panic cuando sea posible que acabe en un
estado defectuoso. En este contexto, un _estado defectuoso_ (*bad state*) es
aquel en el que se ha roto alguna suposición, garantía, contrato o invariante,
como cuando se pasan a tu código valores no válidos, contradictorios o ausentes,
además de una o más de las siguientes circunstancias:

- El estado defectuoso es algo inesperado, en contraste con algo que
  probablemente ocurrirá de vez en cuando, como que una persona usuaria
  introduzca datos con el formato incorrecto.
- Tu código, a partir de ese punto, necesita apoyarse en no encontrarse en ese
  estado defectuoso, en lugar de comprobar el problema en cada paso.
- No hay una buena forma de codificar esta información en los tipos que usas.
  Veremos un ejemplo de lo que queremos decir en [«Codificar estados y
  comportamiento como tipos»][encoding]<!-- ignore --> en el capítulo 18.

Si alguien llama a tu código y le pasa valores que no tienen sentido, lo mejor
es devolver un error si puedes, para que quien use la biblioteca pueda decidir
qué quiere hacer en ese caso. Sin embargo, cuando continuar podría ser inseguro
o perjudicial, la mejor opción podría ser llamar a `panic!` y avisar a la
persona que usa tu biblioteca del error en su código para que pueda corregirlo
durante el desarrollo. De forma similar, `panic!` suele ser apropiado cuando
llamas a código externo que está fuera de tu control y que devuelve un estado no
válido que no tienes forma de corregir.

Sin embargo, cuando se espera un fallo, es más apropiado devolver un `Result`
que hacer una llamada a `panic!`. Algunos ejemplos son un analizador sintáctico
al que se le pasan datos mal formados o una solicitud HTTP que devuelve un
estado que indica que has alcanzado un límite de frecuencia. En estos casos,
devolver un `Result` indica que el fallo es una posibilidad esperada y que el
código que llama debe decidir cómo manejarlo.

Cuando tu código realiza una operación que podría poner en riesgo a una persona
usuaria si se llama con valores no válidos, tu código debe verificar primero que
los valores sean válidos y entrar en panic si no lo son. Esto se debe sobre todo
a razones de seguridad: operar con datos no válidos puede exponer tu código a
vulnerabilidades. Esta es la razón principal por la que la biblioteca estándar
llama a `panic!` si intentas acceder a memoria fuera de los límites: intentar
acceder a memoria que no pertenece a la estructura de datos actual es un
problema de seguridad común. Las funciones suelen tener _contratos_: su
comportamiento solo está garantizado si las entradas cumplen ciertos requisitos.
Entrar en panic cuando se viola el contrato tiene sentido, porque una violación
del contrato siempre indica un error del lado de quien llama, y no es el tipo de
error que quieres que el código que llama tenga que manejar explícitamente. De
hecho, no hay una forma razonable de que el código que llama se recupere; los
_programadores_ que llaman deben corregir el código. Los contratos de una
función, especialmente cuando una violación provocará un panic, deben explicarse
en la documentación de la API de la función.

Sin embargo, tener muchas comprobaciones de errores en todas tus funciones sería
verboso y molesto. Por suerte, puedes usar el sistema de tipos de Rust (y, por
lo tanto, la comprobación de tipos que hace el compilador) para realizar muchas
de esas comprobaciones por ti. Si tu función tiene un tipo concreto como
parámetro, puedes continuar con la lógica de tu código sabiendo que el
compilador ya ha garantizado que tienes un valor válido. Por ejemplo, si tienes
un tipo en lugar de un `Option`, tu programa espera tener _algo_ en lugar de
_nada_. En ese caso, tu código no tiene que manejar dos casos, el de las
variantes `Some` y `None`, sino que solo tendrá un caso en el que con seguridad
hay un valor. El código que intente no pasar nada a tu función ni siquiera
compilará, así que tu función no tiene que comprobar ese caso en tiempo de
ejecución. Otro ejemplo es usar un tipo de entero sin signo, como `u32`, que
garantiza que el parámetro nunca sea negativo.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-custom-types-for-validation"></a>

### Tipos personalizados para la validación {#custom-types-for-validation}

Llevemos la idea de usar el sistema de tipos de Rust para garantizar que tenemos
un valor válido un paso más allá y veamos cómo crear un tipo personalizado para
la validación. Recuerda el juego de adivinanzas del capítulo 2, en el que
nuestro código pedía a la persona usuaria que adivinara un número entre 1 y 100.
Nunca validábamos que el intento estuviera entre esos números antes de
compararlo con nuestro número secreto; solo validábamos que fuera positivo. En
este caso, las consecuencias no eran muy graves: nuestra salida de «Too high» o
«Too low» seguía siendo correcta. Pero sería una mejora útil guiar a la persona
usuaria hacia intentos válidos y tener un comportamiento distinto cuando
adivina un número fuera de rango que cuando escribe, por ejemplo, letras.

Una forma de hacerlo sería analizar el intento como un `i32` en lugar de solo
un `u32`, para permitir números potencialmente negativos, y después añadir una
comprobación de que el número esté dentro del rango, así:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-09-guess-out-of-range/src/main.rs:here}}
```

</Listing>

La expresión `if` comprueba si nuestro valor está fuera de rango, informa del
problema a la persona usuaria y llama a `continue` para iniciar la siguiente
iteración del bucle y pedir otro intento. Después de la expresión `if`,
podemos continuar con las comparaciones entre `guess` y el número secreto
sabiendo que `guess` está entre 1 y 100.

Sin embargo, esta no es una solución ideal: si fuera absolutamente crítico que
el programa solo operara con valores entre 1 y 100, y tuviera muchas funciones
con este requisito, tener una comprobación como esta en cada función sería
tedioso (y podría afectar al rendimiento).

En su lugar, podemos crear un tipo nuevo en un módulo dedicado y poner las
validaciones en una función que cree una instancia del tipo, en lugar de repetir
las validaciones por todas partes. De esa forma, las funciones pueden usar el
tipo nuevo en sus firmas de forma segura y utilizar con confianza los valores que
reciben. El listado 9-13 muestra una forma de definir un tipo `Guess` que solo
creará una instancia de `Guess` si la función `new` recibe un valor entre 1 y
100.

<Listing number="9-13" caption="Un tipo `Guess` que solo continuará con valores entre 1 y 100" file-name="src/guessing_game.rs">

```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-13/src/guessing_game.rs}}
```

</Listing>

Ten en cuenta que este código de *src/guessing_game.rs* depende de añadir una
declaración de módulo `mod guessing_game;` en *src/lib.rs* que no mostramos
aquí. Dentro del archivo de este módulo nuevo, definimos una estructura llamada
`Guess` que tiene un campo llamado `value` que contiene un `i32`. Aquí es donde
se almacenará el número.

Después, implementamos una función asociada llamada `new` en `Guess` que crea
instancias de valores `Guess`. La función `new` se define con un parámetro
llamado `value` de tipo `i32` y devuelve un `Guess`. El código del cuerpo de la
función `new` comprueba que `value` esté entre 1 y 100. Si `value` no supera
esta comprobación, hacemos una llamada a `panic!`, que avisará a quien esté
escribiendo el código que llama de que tiene un error que debe corregir, porque
crear un `Guess` con un `value` fuera de este rango violaría el contrato en el
que se basa `Guess::new`. Las condiciones en las que `Guess::new` podría entrar
en panic deberían explicarse en su documentación de API pública; trataremos las
convenciones de documentación que indican la posibilidad de un `panic!` en la
documentación de la API que crees en el capítulo 14. Si `value` supera la
comprobación, creamos un `Guess` nuevo con su campo `value` establecido al
parámetro `value` y devolvemos el `Guess`.

Luego implementamos un método llamado `value` que toma prestado `self`, no tiene
ningún otro parámetro y devuelve un `i32`. A este tipo de método se le llama a
veces *getter* (método de acceso), porque su propósito es obtener datos de sus
campos y devolverlos. Este método público es necesario porque el campo `value`
de la estructura `Guess` es privado. Es importante que el campo `value` sea
privado para que el código que usa la estructura `Guess` no pueda establecer
`value` directamente: el código fuera del módulo `guessing_game` _debe_ usar la
función `Guess::new` para crear una instancia de `Guess`, lo que garantiza que
no haya forma de que un `Guess` tenga un `value` que no haya sido comprobado por
las condiciones de la función `Guess::new`.

Una función que tenga un parámetro o devuelva solo números entre 1 y 100 podría
entonces declarar en su firma que recibe o devuelve un `Guess` en lugar de un
`i32`, y no necesitaría hacer ninguna comprobación adicional en su cuerpo.

## Resumen {#summary}

Las características de manejo de errores de Rust están diseñadas para ayudarte a
escribir código más robusto. La macro `panic!` indica que tu programa está en un
estado que no puede manejar y te permite indicar al proceso que se detenga, en
lugar de intentar continuar con valores no válidos o incorrectos. La enumeración
`Result` usa el sistema de tipos de Rust para indicar que las operaciones podrían
fallar de una forma de la que tu código podría recuperarse. También puedes usar
`Result` para indicar al código que llama a tu código que debe manejar tanto un
posible éxito como un posible fallo. Usar `panic!` y `Result` en las situaciones
apropiadas hará que tu código sea más fiable ante problemas inevitables.

Ahora que has visto formas útiles en que la biblioteca estándar usa genéricos
con las enumeraciones `Option` y `Result`, hablaremos de cómo funcionan los
genéricos y de cómo puedes usarlos en tu código.

[encoding]: ch18-03-oo-design-patterns.html#encoding-states-and-behavior-as-types
