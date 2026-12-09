# Glosario terminológico de la edición en español

**Fuente de verdad terminológica del proyecto.** Todo agente, traductor o revisor debe
consultar este archivo antes de traducir y actualizarlo cuando aparezca un término nuevo
o se revise una decisión.

- Obra de origen: *The Rust Programming Language* (3.ª edición, edición de Rust 2024).
- Repositorio de origen: <https://github.com/rust-lang/book>
- Revisión fijada: `c976903459e37407cfa6964530ea3469957b3549` (25 de noviembre de 2026).
- Versión de Rust asumida por el texto: 1.99.1 (15 de octubre de 2026).
- Herramienta de publicación: mdBook 0.5.1.

## Cómo leer las decisiones

- **A — No traducir nunca.** Palabras reservadas, tipos, funciones, métodos, módulos,
  paquetes, identificadores de ejemplos, comandos, opciones, rutas, variables de entorno,
  APIs, atributos, macros, sintaxis y nombres oficiales de herramientas. En el texto se
  escriben con su grafía original, normalmente entre comillas invertidas.
- **B — Conservar en inglés.** Términos cuya traducción es artificial, ambigua o dificulta
  la integración con el ecosistema. La primera aparición relevante lleva una explicación
  breve en español; después se usa solo el término inglés.
- **C — Traducir con referencia al original.** Se usa la traducción española y, en la
  primera aparición pedagógicamente relevante, se añade el término inglés entre paréntesis.
  No se repite la aclaración en cada página.

Reglas transversales:

1. Nunca se traducen los mensajes reales del compilador, de Cargo ni de las herramientas.
   Se conservan exactamente, incluso si contienen errores ortográficos o mayúsculas.
2. Los comentarios de los ejemplos de código se conservan en inglés. Así se preservan
   literalmente los listados, las pruebas y las directivas de inclusión.
3. `String` (tipo propietario con un búfer UTF-8) y `str` (tipo de cadena, casi siempre
   usado como `&str`) son cosas distintas y nunca se sustituyen entre sí.
4. `ownership` y `borrowing` son conceptos distintos: propiedad y préstamo.
5. `move` y `copy` son operaciones distintas: movimiento y copia.
6. `concurrency` y `parallelism` son conceptos distintos: concurrencia y paralelismo.
7. `data race` y `race condition` son conceptos distintos: carrera de datos y condición de
   carrera.
8. `trait` y `type` son conceptos distintos; `trait` se conserva y `type` se traduce como
   «tipo».
9. `lifetime` y `scope` son conceptos distintos: tiempo de vida y ámbito.
10. `reference` y `pointer` son conceptos distintos: referencia y puntero.
11. `memory safety` y `thread safety` son conceptos distintos: seguridad de memoria y
    seguridad entre hilos.
12. `async` y `multithreading` no son sinónimos: asincronía y multihilo.

## Criterios de decisión

- **Categoría A:** se conserva la grafía exacta porque el lector la encontrará en el
  compilador, en Cargo, en la documentación de la API o en el código. Traducirla
  rompería la relación entre el libro y el entorno real.
- **Categoría B:** se conserva el inglés cuando la traducción es ambigua, cuando el
  término ya funciona como nombre propio del ecosistema o cuando traducirlo obligaría a
  aprender dos nombres para la misma cosa. Se explica una vez y no se repite.
- **Categoría C:** se traduce cuando existe una forma española estable, precisa y
  comprensible para lectores de España y América Latina. Se añade el inglés entre
  paréntesis solo en la primera aparición pedagógicamente relevante.
- **Falsos amigos:** se revisan de forma explícita. Por ejemplo, *leak* no es «filtrar»
  sino «provocar una fuga»; *eventually* no es «eventualmente» sino «finalmente» o «con
  el tiempo»; *actual* no es «actual» sino «real» o «efectivo».
- **Términos con varios significados:** se elige la acepción técnica del contexto. Por
  ejemplo, *statement* es «sentencia», no «declaración»; *scope* es «ámbito», no
  «tiempo de vida».
- **Consistencia:** una vez fijada una decisión, se aplica en todos los capítulos. Si se
  cambia, se revisan retrospectivamente las apariciones con `rg` y se registra el cambio.
- **Naturalidad:** se prefiere una frase española bien construida a un calco comprensible
  pero rígido. La fidelidad es de contenido, no de sintaxis.

## Términos fundamentales: propiedad, préstamos y tipos

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| ownership | propiedad | C | Conjunto de reglas que determina qué variable posee un valor y cuándo se libera. Primera mención: «propiedad (*ownership*)». | posesión, propiedad de memoria |
| owner | propietario | C | Variable o valor responsable de liberar un recurso. | dueño |
| borrowing | préstamo | C | Acceso a un valor mediante una referencia sin tomar su propiedad. Primera mención: «préstamo (*borrowing*)». | préstamo de memoria, empréstito |
| borrow checker | borrow checker | B | Componente del compilador que verifica las reglas de propiedad y préstamo. Primera mención: «el *borrow checker* (verificador de préstamos)». | verificador de préstamos (como término único), comprobador de préstamos |
| to borrow | tomar prestado / prestar | C | «Una referencia toma prestado el valor»; «el propietario presta el valor». Se evita la voz pasiva innecesaria. | pedir prestado, emprestar |
| mutable reference | referencia mutable | C | Referencia `&mut T`; permite modificar el valor prestado. | referencia modificable |
| immutable reference | referencia inmutable | C | Referencia `&T`; no permite modificar el valor. | referencia constante |
| shared reference | referencia compartida | C | `&T`: permite accesos compartidos; ciertos tipos ofrecen mutabilidad interior. Véase [Referencias y préstamos](ch04-02-references-and-borrowing.html). | |
| exclusive reference | referencia exclusiva | C | `&mut T`: concede acceso exclusivo, de lectura y escritura, mientras está activo el préstamo. Véase [Referencias mutables](ch04-02-references-and-borrowing.html#mutable-references). | |
| move semantics | semántica de movimiento | C | Transferencia de la propiedad a otro enlace; el origen deja de ser válido. | semántica de traslado |
| to move | mover | C | Transferir la propiedad de un valor. | trasladar, desplazar |
| copy semantics | semántica de copia | C | Duplicación de datos para tipos que implementan `Copy`. | semántica de copiado |
| to copy | copiar | C | Duplicar un valor sin invalidar el original. | duplicar (reservado para `clone`) |
| clone | clonar / clon | C | Obtención explícita de otro valor mediante `Clone`. Un `String` tiene búfer independiente tras `s.clone()`; otros tipos pueden compartir recursos. Véase [clonación](ch04-01-what-is-ownership.html#variables-and-data-interacting-with-clone). | copiar (para `Clone`) |
| shadowing | sombreado | C | Declaración de un nuevo enlace con el mismo nombre que uno anterior. Primera mención: «sombreado (*shadowing*)». | ensombrecimiento, ocultación |
| to shadow | sombrear | C | Declarar una variable que oculta otra del mismo nombre. | ocultar, tapar |
| stack | pila | C | Región de memoria de crecimiento automático; también «pila de llamadas». | stack (en prosa) |
| heap | montículo | C | Región de memoria para asignaciones dinámicas. Primera mención: «montículo (*heap*)». | heap (en prosa), cúmulo |
| pointer | puntero | C | Dirección de memoria. | apuntador |
| smart pointer | puntero inteligente | C | Tipo que actúa como puntero y añade propiedad o metadatos, como `Box<T>`. | puntero listo |
| box | caja | C | Contenedor que almacena un valor en el montículo; el tipo `Box<T>` no se traduce. | caja |
| graph | grafo | C | Estructura de nodos conectados por aristas. | gráfico |
| node | nodo | C | Elemento de un grafo o estructura enlazada. | nodo |
| edge | arista | C | Conexión entre dos nodos de un grafo. | borde |
| socket | socket | B | Extremo de una conexión de red. Primera mención: «*socket* (conexión)». | zócalo |
| single-threaded | de un solo hilo | C | Que se ejecuta en un único hilo. | monohilo |
| multithreaded | multihilo | C | Que usa varios hilos. | multihilos |
| marker trait | trait marcador | C | Trait sin métodos que indica una propiedad del tipo, como `Send` o `Sync`. | trait de marcador |
| concurrency primitive | primitiva de concurrencia | C | Tipo o mecanismo básico para coordinar hilos. | primitiva concurrente |
| to unlock | desbloquear | C | Liberar un bloqueo adquirido previamente. | desbloquear |
| single ownership | propiedad única | C | Modelo en el que un valor tiene un solo propietario. | propiedad simple |
| multiple ownership | propiedad múltiple | C | Modelo en el que varios valores comparten la propiedad, como con `Rc<T>`. El verbo «compartir la propiedad» es válido en prosa. | propiedad compartida (como término) |
| join handle | manejador de hilo | C | Valor devuelto por `spawn` que permite esperar a un hilo; el tipo `JoinHandle<T>` no se traduce. | manejador de join |
| reference | referencia | C | Préstamo de un valor mediante `&` o `&mut`. | referencia de memoria |
| raw pointer | puntero crudo | B | `*const T` o `*mut T`; no garantiza seguridad. Primera mención: «puntero crudo (*raw pointer*)». | puntero bruto, puntero sin formato |
| raw borrow operator | operador de préstamo crudo | C | Sintaxis `&raw const` y `&raw mut` que crea un puntero crudo sin crear una referencia. | operador de préstamo sin procesar |
| dangling reference | referencia colgante | C | Referencia a memoria ya liberada; Rust la impide en código seguro. | referencia péndula |
| dereferencing | desreferenciación | C | Acceso al valor apuntado mediante `*`. | desreferencia, desreferenciamiento |
| deref coercion | coerción de desreferencia | C | Conversión automática de `&T` a `&U` cuando `T: Deref<Target=U>`. Primera mención: «coerción de desreferencia (*deref coercion*)». | coerción de desreferenciación |
| indirection | indirección | C | Acceso a un valor a través de un puntero o referencia. | indirectión |
| recursive type | tipo recursivo | C | Tipo que contiene un valor de su propio tipo. | tipo recursivo |
| regular reference | referencia normal | C | Referencia `&T` en contraste con un puntero inteligente. | referencia ordinaria |
| owned value | valor con propietario | C | Valor que tiene un propietario y se libera cuando este sale del ámbito. | valor propietario |
| dangling pointer | puntero colgante | C | Puntero a memoria que ya se liberó. | puntero péndulo |
| multibyte | multibyte | B | Que ocupa más de un byte. | multibyte (en prosa) |
| to dereference | desreferenciar | C | Aplicar el operador `*` a una referencia o puntero. | desreferenciar un puntero (válido, pero no «desreferenciar» como sustantivo) |
| aliasing | aliasing | B | Existencia de dos referencias utilizables al mismo dato. Primera mención: «*aliasing* (solapamiento de referencias)». | solapamiento (como término único) |
| mutability | mutabilidad | C | Capacidad de modificar un valor. | mutabilidad |
| interior mutability | mutabilidad interior | C | Patrón que permite mutar datos a través de una referencia compartida, con reglas en tiempo de ejecución. | mutabilidad interna |
| test double | doble de prueba | C | Objeto que sustituye a otro en una prueba. Primera mención: «doble de prueba (*test double*)». | doble de test |
| mock object | objeto simulado | C | Objeto de prueba que registra llamadas y devuelve respuestas preparadas. Primera mención: «objeto simulado (*mock object*)». | objeto mock |
| halting problem | problema de la parada | C | Problema indecidible de determinar si un programa termina. | problema de detención |
| runtime borrowing checks | préstamos comprobados en tiempo de ejecución | C | Reglas de préstamo verificadas mientras el programa se ejecuta, como en `RefCell<T>`. | comprobación de préstamos en runtime |
| stunt double | doble de riesgo | C | Persona que sustituye a un actor en escenas peligrosas; analogía de `RefCell<T>`. | doble de acción |
| lifetime | tiempo de vida | C | Validez de una referencia; no es lo mismo que el ámbito. Primera mención: «tiempo de vida (*lifetime*)». | vida útil, duración |
| scope | ámbito | C | Región del programa donde un nombre es válido. | alcance, scope |
| lifetime elision | elisión de tiempos de vida | C | Reglas que permiten omitir anotaciones de tiempo de vida. | elisión de vidas |
| lifetime parameter | parámetro de tiempo de vida | C | Parámetro como `'a` que relaciona la validez de referencias. | parámetro de vida |
| input lifetime | tiempo de vida de entrada | C | Tiempo de vida asociado a un parámetro de función. | tiempo de vida de entrada |
| output lifetime | tiempo de vida de salida | C | Tiempo de vida asociado al valor de retorno. | tiempo de vida de salida |
| lifetime annotation | anotación de tiempo de vida | C | Sintaxis como `'a` que declara una relación de tiempos de vida. | anotación de lifetime |
| lifetime contract | contrato de tiempos de vida | C | Relación que una firma garantiza entre las referencias de entrada y salida. | contrato de vidas |
| owned type | tipo propietario | C | Tipo que posee sus datos, como `String`, a diferencia de `&str`. | tipo con propiedad |
| test runner | ejecutor de pruebas | C | Componente que descubre y ejecuta las pruebas. | corredor de pruebas |
| benchmark test | prueba de rendimiento | C | Prueba que mide el rendimiento de un fragmento de código. | test de benchmark |
| test framework | marco de prueba | C | Conjunto de herramientas y convenciones para escribir pruebas. | framework de pruebas |
| failure message | mensaje de fallo | C | Mensaje que explica por qué falló una prueba. | mensaje de error (para pruebas) |
| format string | cadena de formato | C | Cadena con marcadores que se sustituyen por valores. | string de formato |
| to pass | pasar | C | Dicho de una prueba, satisfacer sus aserciones. | aprobar |
| to fail | fallar | C | Dicho de una prueba, no satisfacer sus aserciones. | reprobar |
| generic type | tipo genérico | C | Tipo parametrizado por otros tipos. | tipo genérico |
| type inference | inferencia de tipos | C | Deducción automática de tipos por parte del compilador. | inferencia de tipo |
| type annotation | anotación de tipo | C | Indicación explícita del tipo de un enlace o expresión. | anotación de tipos |
| scalar type | tipo escalar | C | Enteros, coma flotante, booleanos y caracteres. | tipo simple |
| compound type | tipo compuesto | C | Tuplas y arrays. | tipo complejo |
| integer | entero | C | Tipo numérico sin parte fraccionaria. | integral |
| floating-point number | número de coma flotante | C | Tipo con parte fraccionaria, como `f64`. | número flotante, punto flotante |
| boolean | booleano | C | Valor `true` o `false`. | lógico |
| character | carácter | C | Valor escalar Unicode representado por `char`. | caracter |
| string | cadena de texto | C | Secuencia de texto UTF-8. Los tipos `String` y `str` no se traducen. | string (en prosa), cuerda |
| string literal | literal de cadena | C | Texto entre comillas en el código fuente. | literal de string |
| string slice | slice de cadena | C | `&str`, vista de una cadena. | rebanada de cadena |
| byte | byte | B | Unidad de 8 bits; plural «bytes». | octeto |
| collection | colección | C | Estructura que agrupa varios valores, como `Vec`, `String` o `HashMap`. | colección |
| key | clave | C | Identificador que se asocia a un valor en un mapa. | llave |
| hashing function | función de hash | C | Función que transforma datos en un valor de tamaño fijo. | función hash (variante aceptada) |
| hasher | hasher | B | Tipo que implementa `BuildHasher` y calcula hashes. Primera mención: «*hasher* (calculador de hash)». | hashador |
| grapheme cluster | grupo de grafemas | C | Secuencia de uno o más puntos de código que forma un carácter visible. | clúster de grafemas |
| subslice | subslice | B | Slice que es parte de otro slice. | subrebanada |
| back office | trastienda | C | Zona interna de una organización, usada como metáfora de privacidad. | oficina trasera |
| to bring into scope | traer al ámbito | C | Hacer que un nombre sea visible en un ámbito mediante `use`. | traer al alcance |
| idiomatic | idiomático | C | Que sigue las convenciones y el estilo de la comunidad. | idiomático |
| alias | alias | C | Nombre alternativo para un elemento. | alias |
| ancestor module | módulo antecesor | C | Módulo que contiene a otro en la jerarquía. | módulo ancestro |
| best practices | buenas prácticas | C | Convenciones recomendadas por la comunidad. | mejores prácticas |
| unwind | desenrollar | C | Deshacer la pila de llamadas al producirse un panic. | desenrollar |
| to abort | abortar | C | Terminar el proceso sin desenrollar la pila. | abortar |
| buffer overread | sobrelectura de búfer | C | Lectura de memoria más allá de los límites de un búfer. Primera mención: «sobrelectura de búfer (*buffer overread*)». | lectura excesiva de búfer |
| bad state | estado defectuoso | C | Estado interno que viola una invariante del programa. Primera mención: «estado defectuoso (*bad state*)». | estado malo |
| parser | analizador sintáctico | C | Componente que convierte texto en una estructura sintáctica. | parser (en prosa) |
| to parse | analizar sintácticamente | C | Convertir texto en una estructura sintáctica. | parsear |
| rate limit | límite de frecuencia | C | Restricción del número de operaciones por unidad de tiempo. | límite de tasa |
| calling code | código que llama | C | Código que invoca una función o método. | código llamador |
| release mode | perfil release | C | Perfil de compilación optimizada de Cargo. | modo release |
| catch-all pattern | patrón de captura general | C | Patrón que coincide con cualquier valor restante. | patrón atrapatodo |
| catch-all arm | rama de captura general | C | Rama de `match` que cubre los casos restantes. | rama atrapatodo |
| syntax sugar | azúcar sintáctico | C | Sintaxis más cómoda que equivale a una construcción más detallada. | azúcar sintáctica |
| comprehensive type system | sistema de tipos integral | C | Sistema de tipos que cubre muchos casos y garantías. | sistema de tipos completo |
| null | null | A | Concepto de otros lenguajes; Rust no tiene un valor `null`. Se conserva en minúscula. | nulo (como valor) |
| return early | retorno anticipado | C | Salir de una función en cuanto se cumple una condición. | retornar temprano |
| tuple | tupla | C | Agrupación ordenada de valores de tipos posiblemente distintos. | tupla |
| array | array | B | Colección de longitud fija con elementos del mismo tipo. Primera mención: «*array* (arreglo)». | arreglo (como término único), matriz |
| slice | slice | B | Vista contigua de una secuencia. Primera mención: «*slice* (porción)». | rebanada, segmento |
| unit type | tipo unitario | C | El tipo `()`, con un único valor. | tipo unidad |
| unit struct | estructura unitaria | C | Estructura sin campos. | estructura unit |
| tuple struct | estructura de tupla | C | Estructura con campos sin nombre. | estructura tupla |
| field | campo | C | Componente con nombre de una estructura. | atributo (reservado para atributos de Rust) |
| variant | variante | C | Cada una de las alternativas de una enumeración. | variante |
| enum | enumeración | C | Tipo con un conjunto cerrado de variantes. La palabra clave `enum` no se traduce. | enum (en prosa) |
| pattern | patrón | C | Forma que se compara con un valor. | plantilla |
| pattern matching | coincidencia de patrones | C | Comparación de un valor con patrones. Primera mención: «coincidencia de patrones (*pattern matching*)». | emparejamiento de patrones |
| destructuring | desestructuración | C | Extracción de partes de un valor mediante un patrón. | destructuración |
| match arm | rama de `match` | C | Cada alternativa de una expresión `match`. | brazo, caso |
| guard | guarda | C | Condición adicional en una rama de `match`. | guardia |
| binding | enlace | C | Asociación de un nombre con un valor o patrón. | vinculación, binding (en prosa) |
| placeholder | marcador de posición | C | Valor temporal o patrón que ocupa un lugar. | placeholder (en prosa) |
| wildcard | comodín | C | El patrón `_`, que ignora un valor. | wildcard |
| refutable pattern | patrón refutable | C | Patrón que puede no coincidir. | patrón fallible |
| irrefutable pattern | patrón irrefutable | C | Patrón que siempre coincide. | patrón infalible |

## Términos generales de programación

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| Rustaceans | Rustaceans | B | Nombre que se da a sí misma la comunidad de Rust. Se conserva y no se traduce. | Rustáceos |
| identifier | identificador | C | Nombre de una función, variable, tipo, módulo u otro elemento. | identificador |
| raw identifier | identificador crudo | C | Identificador con prefijo `r#` que permite usar una palabra clave como nombre. Primera mención: «identificador crudo (*raw identifier*)». | identificador en bruto |
| primitive casting | conversión de tipos primitivos | C | Conversión explícita entre tipos escalares con `as`. | casting primitivo |
| higher ranked lifetime | tiempo de vida de rango superior | C | Tiempo de vida cuantificado sobre una función, usado en restricciones como `for<'a>`. | tiempo de vida de orden superior |
| inherent implementation | implementación inherente | C | Bloque `impl` que añade métodos directamente a un tipo, sin un trait. | implementación intrínseca |
| visibility | visibilidad | C | Grado de acceso público o privado de un elemento. | visibilidad |
| hardcoded | codificado directamente | C | Valor incorporado en el código fuente y fijado en tiempo de compilación. | hardcodeado |
| hash map | mapa hash | C | Colección que asocia claves con valores; `HashMap` no se traduce. | tabla hash (como término único) |
| test driven development (TDD) | desarrollo guiado por pruebas | C | Metodología que escribe primero una prueba que falla y después el código que la satisface. La sigla TDD se conserva. | desarrollo dirigido por tests |
| refutability | refutabilidad | C | Propiedad de un patrón que puede no coincidir. | refutación |
| sender | transmisor | C | Extremo que envía valores por un canal. | remitente |
| receiver side | lado receptor | C | Extremo que recibe valores de un canal. | lado del receptor |
| conditional loop | bucle condicional | C | Bucle que se repite mientras se cumpla una condición. | bucle condicionado |
| overall type | tipo general | C | Tipo resultante que debe coincidir en todas las ramas de una expresión. | tipo global |
| type error | error de tipos | C | Error de incompatibilidad entre tipos. | error de tipo |
| to destructure | desestructurar | C | Extraer partes de un valor mediante un patrón. | destructurar |
| function signature | firma de función | C | Declaración de parámetros y valor de retorno de una función. | signatura de función |
| graceful shutdown | apagado ordenado | C | Cierre que permite terminar el trabajo en curso antes de detenerse. | cierre elegante |
| guessing game | juego de adivinanzas | C | Programa en el que se intenta adivinar un número secreto. | juego de adivinar |
| guess | intento | C | Valor que introduce el jugador al intentar adivinar. | suposición |
| to guess | adivinar / acertar | C | Proponer un valor en un juego de adivinanzas; «acertar» si es correcto. | adivinar |
| secret number | número secreto | C | Valor que el juego elige y que el jugador debe adivinar. | número oculto |
| random number generator | generador de números aleatorios | C | Componente que produce valores aleatorios. | generador de aleatorios |
| to seed | inicializar con una semilla | C | Proporcionar un valor inicial al generador aleatorio. | sembrar |
| handle | manejador | C | Referencia que representa un recurso o extremo de un canal. | handle (en prosa) |
| range expression | expresión de rango | C | Expresión como `1..=100` que representa un intervalo. | expresión de intervalo |
| patch release | versión de parche | C | Publicación que corrige errores sin cambiar la API pública incompatible. | versión parche |
| reproducible build | compilación reproducible | C | Compilación que produce el mismo resultado a partir de las mismas entradas. | build reproducible |
| artifact | artefacto | C | Archivo generado por una compilación o herramienta. | artefacto |
| regression | regresión | C | Defecto que rompe funcionalidad que antes funcionaba. | regresión |
| newline | salto de línea | C | Carácter que marca el final de una línea. | nueva línea |
| catch-all value | valor comodín | C | Valor que coincide con cualquier caso restante. | valor atrapatodo |
| embedded devices | dispositivos embebidos | C | Sistemas con recursos limitados integrados en otros dispositivos. | dispositivos incrustados |
| Internet of Things (IoT) | Internet de las Cosas (IoT) | C | Red de dispositivos conectados. La sigla IoT se conserva. | Internet de las cosas (minúsculas) |
| machine learning | aprendizaje automático | C | Técnicas que permiten a un sistema aprender de datos. | aprendizaje de máquina |
| stakeholder | grupo de interés | C | Persona o grupo afectado por un proyecto. | interesado, stakeholder (en prosa) |
| constant expression | expresión constante | C | Expresión que el compilador puede evaluar en tiempo de compilación. | expresión constante |
| snake case | snake case | B | Convención de nombres en minúsculas separadas por guiones bajos. | caso serpiente |
| constant | constante | C | Valor inmutable declarado con `const`. | constante |
| function | función | C | Bloque de código con nombre que puede recibir y devolver valores. | función |
| method | método | C | Función asociada a un tipo que recibe `self`. | método |
| parameter | parámetro | C | Variable declarada en la firma de una función o método. | parámetro |
| argument | argumento | C | Valor concreto que se pasa a una función o método. | argumento |
| statement | sentencia | C | Instrucción que ejecuta una acción y no produce un valor. | declaración, instrucción |
| expression | expresión | C | Construcción que produce un valor. | expresión |
| block | bloque | C | Grupo de sentencias y expresiones delimitado por llaves. | bloque |
| comment | comentario | C | Texto ignorado por el compilador. | comentario |
| compiler | compilador | C | Programa que traduce código fuente a código ejecutable. Para el recorrido completo, véase [De los lenguajes interpretados a Rust](como-funciona-la-compilacion.html). | compilador |
| interpreter | intérprete | C | Programa que analiza y ejecuta código sin producir necesariamente un ejecutable independiente. | interpretador |
| bytecode | bytecode | B | Representación intermedia de instrucciones que ejecuta una máquina virtual, como en CPython. | código intermedio |
| just-in-time compilation | compilación JIT | C | Optimización y compilación de fragmentos mientras el programa se ejecuta, habitual en motores de JavaScript. Primera mención: «compilación JIT (*just-in-time*)». | compilación en caliente |
| linker | enlazador | C | Herramienta que combina código objeto y bibliotecas para producir un ejecutable o una biblioteca. | linkeador, enlazador de programas |
| linking | enlazado | C | Etapa que resuelve símbolos y reúne las piezas de un programa. | linkeo, enlace |
| compile time | tiempo de compilación | C | Momento en que el compilador analiza y traduce el código, antes de ejecutarlo. | tiempo de compilar |
| run time | tiempo de ejecución | C | Momento en que el programa ya se está ejecutando. Distinto del sustantivo *runtime* (entorno de ejecución). | runtime (para el momento) |
| static type checking | comprobación estática de tipos | C | Verificación de tipos antes de ejecutar, como en Rust. | chequeo estático |
| dynamic type checking | comprobación dinámica de tipos | C | Verificación de tipos mientras el programa se ejecuta, como en Python o JavaScript. | chequeo dinámico |
| runtime error | error en tiempo de ejecución | C | Fallo que ocurre con el programa ya en marcha, por ejemplo un pánico o un archivo ausente. | error de ejecución |
| logical error | error lógico | C | Programa que compila y termina, pero produce un resultado distinto del pretendido. | error de lógica |
| warning | advertencia | C | Aviso del compilador que no impide compilar. | aviso, warning |
| error message | mensaje de error | C | Texto que explica un error del compilador o del programa. | mensaje de error |
| input | entrada | C | Datos que recibe un programa o función. | entrada |
| output | salida | C | Datos que produce un programa o función. | salida |
| to build | compilar | C | Producir un binario o artefacto a partir del código fuente. | construir (en contextos de compilación) |
| to run | ejecutar | C | Iniciar un programa. | correr |
| to execute | ejecutar | C | Llevar a cabo una instrucción o programa. | ejecutar |
| to install | instalar | C | Incorporar una herramienta o paquete al sistema. | instalar |
| to update | actualizar | C | Reemplazar por una versión más reciente. | actualizar |
| version | versión | C | Identificador de una publicación del software. | versión |
| release | publicación / release | C | Versión lista para uso general. En Cargo se conserva `release` como nombre de perfil. | lanzamiento |
| dependency | dependencia | C | Paquete externo que necesita un proyecto. | dependencia |
| library | biblioteca | C | Conjunto de código reutilizable. | librería |
| source code | código fuente | C | Texto escrito en un lenguaje de programación. | código fuente |
| executable | ejecutable | C | Archivo binario que puede ejecutarse. | ejecutable |
| command | comando | C | Instrucción introducida en una terminal. | comando |
| terminal | terminal | C | Programa para introducir comandos. | terminal |
| shell | shell | B | Intérprete de comandos. Primera mención: «*shell* (intérprete de comandos)». | consola (cuando se refiere al intérprete) |
| environment variable | variable de entorno | C | Valor del entorno de un proceso. | variable de ambiente |
| standard output | salida estándar | C | Flujo de salida normal de un programa. | stdout (en prosa) |
| standard error | error estándar | C | Flujo de salida para mensajes de error. | stderr (en prosa) |
| to redirect | redirigir | C | Enviar un flujo a otro destino. | redireccionar |
| pipe | tubería | C | Conexión entre la salida de un proceso y la entrada de otro. | pipe (en prosa) |
| string | cadena de texto | C | Secuencia de texto. Los tipos `String` y `str` no se traducen. | string (en prosa) |
| integer | entero | C | Número sin parte fraccionaria. | integral |
| integer overflow | desbordamiento de enteros | C | Resultado de una operación entera que no cabe en el tipo. Primera mención: «desbordamiento de enteros (*integer overflow*)». | desbordamiento de enteros |
| two's complement | complemento a dos | C | Representación binaria de enteros con signo. | complemento de dos |
| wrapping | envolvente | C | Comportamiento que da la vuelta al rango de un entero; los métodos `wrapping_*` no se traducen. | wrapping (en prosa) |
| signed | con signo | C | Tipo entero que puede representar valores negativos. | firmado |
| unsigned | sin signo | C | Tipo entero que solo representa valores no negativos. | no firmado |
| loop label | etiqueta de bucle | C | Nombre como `'outer` que identifica un bucle para `break` o `continue`. | etiqueta de ciclo |
| unit value | valor unitario | C | El único valor del tipo `()`. | valor unidad |
| statically typed | de tipado estático | C | Lenguaje en el que los tipos se comprueban en tiempo de compilación. | tipado estático (como adjetivo) |
| index | índice | C | Posición de un elemento en una colección. | índice |
| indexing | indexación | C | Acceso a un elemento mediante un índice. | indexado |
| remainder | resto | C | Resultado del operador `%`. | residuo, módulo (como resultado) |
| floating-point | coma flotante | C | Representación de números con parte fraccionaria. | punto flotante |
| boolean | booleano | C | Valor de verdad. | lógico |
| character | carácter | C | Unidad de texto Unicode. El tipo `char` no se traduce. | caracter |
| tuple | tupla | C | Agrupación ordenada de valores. | tupla |
| array | array | B | Colección de tamaño fijo. Primera mención: «*array* (arreglo)». | matriz |
| struct | estructura | C | Tipo con campos con nombre. La palabra clave `struct` no se traduce. | registro |
| enum | enumeración | C | Tipo con variantes. La palabra clave `enum` no se traduce. | enumerado |
| field | campo | C | Componente de una estructura. | atributo |
| field init shorthand | sintaxis abreviada de inicialización de campos | C | Atajo que permite escribir `field` en lugar de `field: field`. | abreviatura de campo |
| struct update syntax | sintaxis de actualización de estructuras | C | Sintaxis `..other` para completar una estructura con los campos restantes. | sintaxis de actualización de struct |
| dot notation | notación de punto | C | Sintaxis `valor.campo` o `valor.método()`. | notación de punto |
| getter | getter | B | Método que devuelve el valor de un campo. Primera mención: «*getter* (método de acceso)». | captador |
| setter | setter | B | Método que modifica el valor de un campo. Primera mención: «*setter* (método de modificación)». | establecedor |
| automatic referencing and dereferencing | referenciación y desreferenciación automáticas | C | Ajuste automático de `&`, `&mut` y `*` al llamar a métodos. | referencia y desreferencia automáticas |
| receiver | receptor | C | Valor sobre el que se invoca un método, normalmente `self`. | receptor |
| outer attribute | atributo externo | C | Atributo aplicado a un elemento con `#[...]`; los internos usan `#![...]`. | atributo externo |
| pretty Debug formatting | formato `Debug` legible | C | Salida de `{:#?}`, con sangría y saltos de línea. | formato Debug bonito |
| variant | variante | C | Alternativa de una enumeración. | variante |
| module | módulo | C | Unidad de organización y visibilidad. | módulo |
| cheat sheet | hoja de referencia rápida | C | Resumen condensado de la sintaxis o los pasos esenciales. | chuleta |
| front of house | sala | C | Zona pública de un restaurante, usada como analogía de la API pública. Primera mención: «sala (*front of house*)». | front of house (en prosa) |
| back of house | zona interna | C | Zona de servicio de un restaurante, usada como analogía de los detalles internos. Primera mención: «zona interna (*back of house*)». | back of house (en prosa) |
| sibling module | módulo hermano | C | Módulo que comparte el mismo módulo padre. | módulo hermano |
| glob operator | operador glob | B | Operador `*` que importa todos los elementos públicos de un módulo. | operador comodín |
| signature | firma | C | Declaración de los parámetros y el valor de retorno de una función o método. | signatura |
| linter | linter | B | Herramienta de análisis estático que señala patrones problemáticos. Primera mención: «*linter* (analizador estático)». | lint (en prosa) |
| lint | lint | B | Advertencia o regla de análisis estático. Primera mención: «*lint* (aviso de análisis estático)». | aviso de lint |
| derivable trait | trait derivable | C | Trait que puede implementarse automáticamente con `derive`. | trait derivable |
| hash function | función hash | C | Función que asigna datos de tamaño arbitrario a un valor de tamaño fijo. | función de hash |
| not-a-number (NaN) | no es un número (NaN) | C | Valor especial de coma flotante que representa un resultado no numérico. | not-a-number (en prosa) |
| sort order | orden de clasificación | C | Orden en el que se comparan y ordenan los valores. | orden de ordenación |
| package | paquete | C | Unidad de Cargo. | paquete |
| crate | crate | B | Unidad de compilación de Rust. | caja |
| path | ruta | C | Secuencia que identifica un elemento o archivo. | camino |
| scope | ámbito | C | Región donde un nombre es válido. | alcance |
| lifetime | tiempo de vida | C | Validez de una referencia. | vida útil |
| trait | trait | B | Comportamiento compartido. | rasgo |
| generic | genérico | C | Parametrizado por tipos. | genérico |
| type mismatch | discrepancia de tipos | C | Error que ocurre cuando se espera un tipo y se proporciona otro incompatible. | desajuste de tipos |
| caller | quien llama | C | Función o código que invoca otra función. | llamador |
| item | elemento | C | Declaración de nivel superior: función, estructura, enumeración, módulo, etc. | ítem |
| closure | clausura | C | Función anónima que captura su entorno. | cierre |
| iterator | iterador | C | Secuencia perezosa de elementos. | iterador |
| smart pointer | puntero inteligente | C | Tipo que actúa como puntero y añade semántica. | puntero listo |
| thread | hilo | C | Unidad de ejecución del sistema. | thread (en prosa) |
| channel | canal | C | Medio de comunicación entre hilos o tareas. | canal |
| mutex | mutex | B | Exclusión mutua. | mutex |
| runtime | runtime | B | Entorno de ejecución. | tiempo de ejecución (para el sustantivo) |
| future | future | B | Cálculo asíncrono pendiente. | futuro (como término único) |
| stream | stream | B | Secuencia asíncrona de valores. | flujo (como término único) |
| task | tarea | C | Unidad de trabajo asíncrona. | tarea |
| executor | ejecutor | C | Componente que programa futuros. | ejecutor |
| macro | macro | C | Código que genera código. | macro |
| attribute | atributo | C | Metadato aplicado a un elemento con `#[...]`. | atributo |
| unsafe | unsafe | A | Contexto con garantías no verificadas por el compilador. | inseguro (como nombre del bloque) |
| undefined behavior | comportamiento indefinido | C | Comportamiento sin garantías semánticas. | comportamiento no definido |



| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| trait | trait | B | Colección de métodos que definen comportamiento compartido. Plural: «traits». | rasgo, interfaz |
| trait bound | restricción de trait | C | Requisito de que un tipo genérico implemente ciertos traits. | límite de trait, cota |
| trait object | objeto trait | B | Valor que representa un tipo que implementa un trait, tras `dyn`. | objeto de trait, objeto rasgo |
| supertrait | supertrait | B | Trait que exige la implementación de otro trait. | superrasgo |
| default method | método predeterminado | C | Implementación de método proporcionada por el trait. | método por defecto |
| associated type | tipo asociado | C | Tipo declarado dentro de un trait y definido por cada implementación. | tipo vinculado |
| associated constant | constante asociada | C | Constante declarada en un trait o implementación. | constante vinculada |
| associated function | función asociada | C | Función definida en un `impl` que no recibe `self`. | función estática |
| generic | genérico | C | Parametrizado por tipos, tiempos de vida o constantes. | genérico |
| monomorphization | monomorfización | C | Generación de código especializado para cada tipo concreto. | monomorfización |
| static dispatch | despacho estático | C | Resolución de llamadas en tiempo de compilación. | envío estático |
| dynamic dispatch | despacho dinámico | C | Resolución de llamadas en tiempo de ejecución mediante una vtable. | envío dinámico |
| vtable | vtable | B | Tabla de punteros a métodos usada por el despacho dinámico. Primera mención: «*vtable* (tabla de métodos virtuales)». | tabla virtual |
| object safety | object safety | B | Conjunto de condiciones para usar un trait como objeto trait. Primera mención: «*object safety* (seguridad para objetos)». | seguridad de objetos |
| coherence | coherencia | C | Reglas que garantizan que una implementación no sea ambigua. | consistencia |
| orphan rule | regla del huérfano | C | Regla que exige que el trait o el tipo sea local para implementar un trait. | regla de orfandad |
| blanket implementation | implementación blanket | B | Implementación genérica que cubre muchos tipos. Primera mención: «implementación *blanket* (general)». | implementación general (como término único) |
| newtype pattern | patrón newtype | B | Envolver un tipo en una estructura de un solo campo para añadir seguridad o traits. | patrón de tipo nuevo |
| zero-cost abstraction | abstracción de coste cero | C | Abstracción cuyo uso no añade sobrecoste en tiempo de ejecución. | abstracción sin costo |
| operator overloading | sobrecarga de operadores | C | Implementación de operadores para tipos propios mediante traits. | sobrecarga de operador |
| fully qualified syntax | sintaxis totalmente cualificada | C | Forma de llamar a un método indicando el trait y el tipo. | sintaxis plenamente cualificada |
| never type | tipo never | B | El tipo `!`, que representa una expresión que no devuelve un valor. Primera mención: «tipo *never* (`!`)». | tipo nunca |
| diverging function | función divergente | C | Función que nunca retorna normalmente. | función que no retorna |
| dynamically sized type | tipo de tamaño dinámico | C | Tipo cuyo tamaño no se conoce en tiempo de compilación, como `str`. | tipo de tamaño variable |
| sized | con tamaño conocido | C | Propiedad de los tipos que implementan `Sized`. El trait `Sized` no se traduce. | dimensionado |
| zero-sized type | tipo de tamaño cero | C | Tipo que no ocupa espacio, como `()`. | tipo de tamaño nulo |
| function pointer | puntero a función | C | Valor `fn` que apunta a código ejecutable. | apuntador a función |
| closure | clausura | C | Función anónima que captura su entorno. Primera mención: «clausura (*closure*)». | cierre, función lambda |
| giveaway | sorteo / regalo | C | Promoción en la que se regala algo; el contexto decide «sorteo» o «regalo». | giveaway (en prosa) |
| mailing list | lista de correo | C | Lista de suscriptores que reciben mensajes por correo electrónico. | lista de emails |
| limited-edition | de edición limitada | C | Producto producido en cantidad restringida. | edición limitada (adjetivo) |
| in stock | en existencias | C | Disponible para su venta o uso inmediato. | en stock |
| to capture | capturar | C | Tomar prestado o mover valores del entorno en una clausura. | capturar |
| iterator | iterador | C | Valor que produce una secuencia de elementos. | iterador |
| consuming adapter | adaptador consumidor | C | Método de iterador que lo agota, como `sum` o `collect`. | adaptador de consumo |
| benchmark | prueba de rendimiento | C | Medición comparativa del rendimiento. La salida `bench:` no se traduce. | benchmark (en prosa) |
| zero-overhead principle | principio de sobrecarga cero | C | Principio de que las abstracciones no deben añadir coste si no se usan. | principio de cero sobrecarga |
| loop unrolling | desenrollado de bucles | C | Transformación del compilador que replica el cuerpo de un bucle. | desenrollo de bucles |
| bounds checking | comprobación de límites | C | Verificación de que un índice está dentro de los límites. | chequeo de límites |
| assembly | código ensamblador | C | Representación de bajo nivel generada por el compilador. | ensamblador (como código) |
| iterator pattern | patrón iterador | C | Patrón de diseño que proporciona acceso secuencial a los elementos. | patrón de iterador |
| lazy | perezoso | C | Que no se evalúa hasta que se necesita. | vago |
| iterator adapter | adaptador de iterador | C | Método que transforma un iterador y devuelve otro. | adaptador |
| consumer | consumidor | C | Método que agota un iterador, como `collect` o `sum`. | consumidor |
| lazy evaluation | evaluación perezosa | C | Cálculo que se pospone hasta que se necesita el resultado. | evaluación diferida |
| turbofish | turbofish | B | Sintaxis `::<>` para especificar parámetros de tipo. Primera mención: «*turbofish* (`::<>`)». | pez turbina |

## Traits, genéricos y abstracción

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| trait | trait | B | Colección de métodos que definen comportamiento compartido. Plural: «traits». | rasgo, interfaz |
| trait bound | restricción de trait | C | Requisito de que un tipo genérico implemente ciertos traits. | límite de trait, cota |
| trait object | objeto trait | B | Valor que representa un tipo que implementa un trait, tras `dyn`. | objeto de trait, objeto rasgo |
| supertrait | supertrait | B | Trait que exige la implementación de otro trait. | superrasgo |
| default method | método predeterminado | C | Implementación de método proporcionada por el trait. | método por defecto |
| associated type | tipo asociado | C | Tipo declarado dentro de un trait y definido por cada implementación. | tipo vinculado |
| associated constant | constante asociada | C | Constante declarada en un trait o implementación. | constante vinculada |
| associated function | función asociada | C | Función definida en un `impl` que no recibe `self`. | función estática |
| generic | genérico | C | Parametrizado por tipos, tiempos de vida o constantes. | genérico |
| monomorphization | monomorfización | C | Generación de código especializado para cada tipo concreto. | monomorfización |
| static dispatch | despacho estático | C | Resolución de llamadas en tiempo de compilación. | envío estático |
| dynamic dispatch | despacho dinámico | C | Resolución de llamadas en tiempo de ejecución mediante una vtable. | envío dinámico |
| vtable | vtable | B | Tabla de punteros a métodos usada por el despacho dinámico. Primera mención: «*vtable* (tabla de métodos virtuales)». | tabla virtual |
| object safety | object safety | B | Conjunto de condiciones para usar un trait como objeto trait. Primera mención: «*object safety* (seguridad para objetos)». | seguridad de objetos |
| coherence | coherencia | C | Reglas que garantizan que una implementación no sea ambigua. | consistencia |
| orphan rule | regla del huérfano | C | Regla que exige que el trait o el tipo sea local para implementar un trait. | regla de orfandad |
| blanket implementation | implementación blanket | B | Implementación genérica que cubre muchos tipos. Primera mención: «implementación *blanket* (general)». | implementación general (como término único) |
| newtype pattern | patrón newtype | B | Envolver un tipo en una estructura de un solo campo para añadir seguridad o traits. | patrón de tipo nuevo |
| zero-cost abstraction | abstracción de coste cero | C | Abstracción cuyo uso no añade sobrecoste en tiempo de ejecución. | abstracción sin costo |
| operator overloading | sobrecarga de operadores | C | Implementación de operadores para tipos propios mediante traits. | sobrecarga de operador |
| fully qualified syntax | sintaxis totalmente cualificada | C | Forma de llamar a un método indicando el trait y el tipo. | sintaxis plenamente cualificada |
| never type | tipo never | B | El tipo `!`, que representa una expresión que no devuelve un valor. Primera mención: «tipo *never* (`!`)». | tipo nunca |
| diverging function | función divergente | C | Función que nunca retorna normalmente. | función que no retorna |
| dynamically sized type | tipo de tamaño dinámico | C | Tipo cuyo tamaño no se conoce en tiempo de compilación, como `str`. | tipo de tamaño variable |
| sized | con tamaño conocido | C | Propiedad de los tipos que implementan `Sized`. El trait `Sized` no se traduce. | dimensionado |
| zero-sized type | tipo de tamaño cero | C | Tipo que no ocupa espacio, como `()`. | tipo de tamaño nulo |
| function pointer | puntero a función | C | Valor `fn` que apunta a código ejecutable. | apuntador a función |
| closure | clausura | C | Función anónima que captura su entorno. Primera mención: «clausura (*closure*)». | cierre, función lambda |
| to capture | capturar | C | Tomar prestado o mover valores del entorno en una clausura. | capturar |
| iterator | iterador | C | Valor que produce una secuencia de elementos. | iterador |
| iterator adapter | adaptador de iterador | C | Método que transforma un iterador y devuelve otro. | adaptador |
| consumer | consumidor | C | Método que agota un iterador, como `collect` o `sum`. | consumidor |
| lazy evaluation | evaluación perezosa | C | Cálculo que se pospone hasta que se necesita el resultado. | evaluación diferida |
| turbofish | turbofish | B | Sintaxis `::<>` para especificar parámetros de tipo. Primera mención: «*turbofish* (`::<>`)». | pez turbina |

## Errores, pruebas y herramientas

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| error handling | manejo de errores | C | Estrategias para responder a fallos. | gestión de errores |
| file handle | manejador de archivo | C | Valor que representa un archivo abierto. | descriptor de archivo |
| helper method | método auxiliar | C | Método pequeño que facilita una tarea común. | método de ayuda |
| to chain method calls | encadenar llamadas a métodos | C | Escribir varias llamadas seguidas con `.`. | encadenar métodos |
| recoverable error | error recuperable | C | Error representado por `Result` que el programa puede manejar. | error subsanable |
| unrecoverable error | error irrecuperable | C | Error que provoca un `panic` o aborta el programa. | error fatal |
| to propagate | propagar | C | Devolver un error al llamador mediante `?` o `return`. | propagar |
| panic | panic | B | Aborto controlado del programa. Primera mención: «*panic* (pánico)». El macro `panic!` no se traduce. | pánico (como término único) |
| backtrace | backtrace | B | Traza de las llamadas activas al producirse un panic. Primera mención: «*backtrace* (traza de la pila)». | rastreo inverso |
| to unwrap | desenvolver | C | Obtener el valor de un `Option` o `Result`, con panic si no existe. El método `unwrap` no se traduce. | desempaquetar (válido, pero se prefiere «desenvolver») |
| assertion | aserción | C | Comprobación que debe cumplirse durante una prueba. | afirmación |
| unit test | prueba unitaria | C | Prueba de una unidad pequeña de código. | test unitario |
| integration test | prueba de integración | C | Prueba que usa la API pública de un crate. | test de integración |
| documentation test | prueba de documentación | C | Ejemplo de documentación que se compila y ejecuta con `cargo test`. | doctest |
| documentation comment | comentario de documentación | C | Comentario `///` o `//!` que genera documentación. | comentario doc |
| binary target | objetivo binario | C | Artefacto ejecutable de un paquete de Cargo. | target binario |
| library target | objetivo de biblioteca | C | Artefacto de biblioteca de un paquete de Cargo. | target de biblioteca |
| license identifier | identificador de licencia | C | Valor como `MIT` o `Apache-2.0` en los metadatos de un crate. | identificador de licencia |
| metadata | metadatos | C | Información descriptiva de un paquete. | metadatos |
| API token | token de API | C | Credencial para autenticarse ante un servicio. | clave de API (para token) |
| installation root | raíz de instalación | C | Directorio donde se instalan los binarios. | raíz de instalación |
| crate registry | registro de crates | C | Servicio que aloja y distribuye crates. | registro de cajas |
| to deprecate | marcar como obsoleto | C | Señalar que una API o versión ya no se recomienda. | deprecar |
| first-come, first-served | por orden de llegada | C | Orden de atención según el momento de llegada. | primero en llegar, primero en ser atendido |
| front page | página principal | C | Página inicial de un sitio o documentación. | portada (en contextos web) |
| to render | renderizar | C | Generar la representación final de un documento. | renderear |
| ungraceful shutdown | apagado no ordenado | C | Cierre abrupto que no espera a terminar el trabajo en curso. | cierre no elegante |
| job | trabajo | C | Unidad de trabajo enviada a un grupo de hilos; el tipo `Job` no se traduce. | tarea (para `Job`) |
| worker thread | hilo trabajador | C | Hilo de un grupo que espera y ejecuta trabajos. | hilo de trabajo |
| to disconnect | desconectar | C | Cerrar una conexión o canal. | desconectar |
| double panic | doble panic | C | Segundo panic producido mientras se maneja el primero. | pánico doble |
| duck typing | duck typing | B | Tipado dinámico basado en el comportamiento observable. Primera mención: «*duck typing* (tipado pato)». | tipado pato (como término único) |
| dyn compatibility | compatibilidad con `dyn` | C | Condiciones para usar un trait como objeto trait. | compatibilidad dinámica |
| to inline | insertar en línea | C | Sustituir una llamada por el cuerpo de la función. | inlinear |
| bounded parametric polymorphism | polimorfismo paramétrico acotado | C | Polimorfismo con restricciones sobre los tipos. | polimorfismo paramétrico limitado |
| subclass | subclase | C | Clase que hereda de otra. | subclase |
| type placeholder | marcador de posición de tipo | C | Marca `_` que pide al compilador inferir un tipo. | placeholder de tipo |
| to disambiguate | desambiguar | C | Resolver una ambigüedad entre nombres o implementaciones. | desambigüar |
| wrapper type | tipo envoltorio | C | Tipo que envuelve a otro para añadir comportamiento o seguridad. | tipo contenedor |
| thin wrapper | envoltura fina | C | Envoltorio mínimo sobre otro tipo. | envoltorio delgado |
| associated items | elementos asociados | C | Tipos, constantes y funciones declarados en un trait o `impl`. | ítems asociados |
| test harness | arnés de pruebas | B | Infraestructura que ejecuta y reporta pruebas. Primera mención: «arnés de pruebas (*test harness*)». | arnés de test |
| test suite | conjunto de pruebas | C | Grupo completo de pruebas de un proyecto. | suite de pruebas |
| test mode | modo de prueba | C | Configuración de Cargo para compilar y ejecutar pruebas. | modo test |
| test thread | hilo de prueba | C | Hilo que ejecuta una prueba en paralelo. | hilo de test |
| test summary | resumen de las pruebas | C | Recuento final de pruebas aprobadas, fallidas e ignoradas. | resumen de tests |
| command line tool | herramienta de línea de comandos | C | Programa que se ejecuta desde una terminal. | herramienta de línea de comando |
| file path | ruta de archivo | C | Ubicación de un archivo en el sistema de archivos. | ruta del fichero |
| debug macro | macro de depuración | C | Macro como `dbg!` que imprime información de depuración. | macro de debug |
| cross-platform | multiplataforma | C | Que funciona en varios sistemas operativos. | multiplataformas |
| query argument | argumento de búsqueda | C | Argumento que contiene el texto que se buscará. | argumento de consulta |
| case-sensitive | sensible a mayúsculas | C | Que distingue mayúsculas de minúsculas. | case-sensitive (en prosa) |
| case-insensitive | insensible a mayúsculas | C | Que no distingue mayúsculas de minúsculas. | case-insensitive (en prosa) |
| failing test | prueba que falla | C | Prueba que no satisface la aserción esperada. | test fallido |
| test coverage | cobertura de pruebas | C | Grado en que las pruebas ejercitan el código. | cobertura de tests |
| query string | cadena de consulta | C | Parte de una URL o argumento que contiene la búsqueda. | cadena de búsqueda |
| skeleton implementation | implementación esqueleto | C | Versión mínima que compila pero aún no implementa la lógica. | implementación esquelética |
| casing | uso de mayúsculas y minúsculas | C | Forma en que se escriben las letras de un texto. | capitalización |
| help text | texto de ayuda | C | Mensaje que explica cómo usar un comando o programa. | texto de asistencia |
| cmdlet | cmdlet | A | Tipo de comando de PowerShell. Se conserva. | comando de PowerShell |
| I/O | E/S | C | Entrada/salida. La sigla se escribe «E/S» en español; `std::io` no se traduce. | I/O (en prosa) |
| test binary | binario de pruebas | C | Ejecutable generado por Cargo para ejecutar pruebas. | binario de test |
| release profile | perfil de compilación | C | Conjunto de opciones de compilación; `release` y `dev` son nombres propios. | perfil de liberación |
| workspace | espacio de trabajo | C | Conjunto de paquetes gestionados por un mismo `Cargo.toml`. Primera mención: «espacio de trabajo (*workspace*)». | área de trabajo |
| separation of concerns | separación de responsabilidades | C | Principio de dividir el código según las responsabilidades de cada parte. | separación de preocupaciones |
| argument parser | analizador de argumentos | C | Componente que interpreta los argumentos de la línea de comandos. | parser de argumentos |
| exit status | estado de salida | C | Código que un proceso devuelve al terminar. | estado de terminación |
| error code | código de error | C | Valor numérico que indica el resultado de un proceso. | código de fallo |
| maintainer | quien mantiene el código | C | Persona responsable de mantener un proyecto. | mantenedor |
| side effect | efecto secundario | C | Cambio observable que una función produce además de devolver un valor. | efecto colateral |
| member package | paquete miembro | C | Paquete que forma parte de un espacio de trabajo de Cargo. | paquete miembro |
| output directory | directorio de salida | C | Directorio donde se escriben los artefactos generados. | carpeta de salida |
| path dependency | dependencia de ruta | C | Dependencia especificada mediante una ruta local en lugar de un registro. | dependencia local |
| top-level directory | directorio de nivel superior | C | Directorio raíz de un proyecto o espacio de trabajo. | directorio superior |
| strong reference | referencia fuerte | C | Referencia que incrementa el conteo de propiedad de `Rc` o `Arc`. | referencia fuerte |
| weak reference | referencia débil | C | Referencia que no incrementa el conteo de propiedad; puede no ser válida. | referencia débil |
| cons list | lista cons | B | Estructura recursiva de pares enlazados, tradicional en Lisp. Primera mención: «lista cons (*cons list*)». | lista de contras |
| registry | registro | C | Índice de paquetes, como crates.io. | registro |
| semantic versioning | versionado semántico | C | Esquema `MAJOR.MINOR.PATCH`. | versionado semántico |
| to yank | retirar | C | Marcar una versión publicada para que no se use en nuevas dependencias. | yankear |
| binary | binario | C | Programa ejecutable. | binario |
| library | biblioteca | C | Código reutilizable sin función `main`. | librería |
| package | paquete | C | Unidad de Cargo con uno o más crates. | paquete |
| crate | crate | B | Unidad de compilación de Rust. Plural: «crates». | caja, contenedor |
| crate root | raíz del crate | C | Archivo fuente que define el módulo raíz de un crate. | raíz de la caja |
| binary crate | crate binario | C | Crate con función `main`. | crate ejecutable |
| library crate | crate de biblioteca | C | Crate sin función `main`, pensado para reutilización. | crate de librería |
| module | módulo | C | Unidad de organización y privacidad del código. | módulo |
| path | ruta | C | Secuencia que identifica un elemento en el árbol de módulos o un archivo. | camino |
| privacy | privacidad | C | Control de acceso a elementos de un módulo. | privacidad |
| re-export | reexportación | C | Hacer público un elemento importado con `pub use`. | reexporte |
| prelude | prelude | B | Conjunto de elementos importados automáticamente. Primera mención: «*prelude* (preludio)». | preludio (como término único) |
| glob import | importación global | C | Importación con `*` de todos los elementos públicos. | importación comodín |
| command line | línea de comandos | C | Interfaz textual para ejecutar programas. | línea de comando |
| argument | argumento | C | Valor que se pasa a un programa o función. | argumento |
| flag | opción | C | Argumento que activa o configura un comportamiento. | bandera, flag |
| environment variable | variable de entorno | C | Valor del entorno del proceso. | variable de ambiente |
| standard output | salida estándar | C | Flujo `stdout`. | salida estándar |
| standard error | error estándar | C | Flujo `stderr`. | error estándar |
| to redirect | redirigir | C | Enviar un flujo a otro destino. | redireccionar |
| pipe | tubería | C | Conexión entre la salida de un proceso y la entrada de otro. | pipe (en prosa) |

## Punteros inteligentes y gestión de memoria

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| reference counting | conteo de referencias | C | Técnica que cuenta cuántas referencias fuertes existen a un valor. | conteo de referencias |
| strong count | conteo fuerte | C | Número de referencias `Rc` o `Arc` que poseen el valor. | conteo fuerte |
| weak count | conteo débil | C | Número de referencias `Weak` que observan el valor sin poseerlo. | conteo débil |
| reference cycle | ciclo de referencias | C | Referencias mutuas que impiden liberar memoria. | ciclo de referencias |
| memory leak | fuga de memoria | C | Memoria que deja de ser accesible sin liberarse. | pérdida de memoria |
| to leak | provocar una fuga | C | Hacer que un valor no se libere, por ejemplo con `Box::leak`. | filtrar, perder memoria |
| allocation | asignación de memoria | C | Reserva de memoria en el montículo. | alocación |
| to allocate | asignar | C | Reservar memoria. | alocar |
| deallocation | liberación de memoria | C | Devolución de memoria al sistema. | desalocación |
| destructor | destructor | C | Código que se ejecuta al liberar un valor. El trait `Drop` no se traduce. | destructor |
| drop | liberación | C | Acción de ejecutar `Drop` y liberar un valor. El método `drop` no se traduce. | caída, descarte |
| ownership transfer | transferencia de propiedad | C | Movimiento de la propiedad a otro enlace. | traspaso de propiedad |
| double free | doble liberación | C | Error de liberar la misma memoria dos veces. | doble liberación |
| use after free | uso después de liberar | C | Error de acceder a memoria ya liberada. | uso tras liberación |

## Concurrencia y asincronía

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| concurrency | concurrencia | C | Ejecución de tareas que progresan de forma intercalada. | concurrencia |
| parallelism | paralelismo | C | Ejecución simultánea real en varios núcleos. | paralelismo |
| thread | hilo | C | Unidad de ejecución dentro de un proceso. | thread (en prosa) |
| multithreading | multihilo | C | Uso de varios hilos. | multihilos |
| to spawn | lanzar / generar | C | Crear un hilo o una tarea. | engendrar |
| spawned thread | hilo generado | C | Hilo creado con `spawn`. | hilo lanzado |
| to join | esperar / unir | C | Bloquear hasta que un hilo termina. El método `join` no se traduce. | juntar |
| thread pool | grupo de hilos | C | Conjunto reutilizable de hilos trabajadores. Primera mención: «grupo de hilos (*thread pool*)». | piscina de hilos |
| message passing | paso de mensajes | C | Comunicación entre hilos mediante canales. | envío de mensajes |
| request | solicitud | C | Mensaje que un cliente envía a un servidor. | petición |
| response | respuesta | C | Mensaje que un servidor devuelve a un cliente. | respuesta |
| header | encabezado | C | Campo de metadatos de una solicitud o respuesta HTTP. | cabecera |
| status code | código de estado | C | Número que indica el resultado de una solicitud HTTP. | código de respuesta |
| status line | línea de estado | C | Primera línea de una respuesta HTTP. | línea de estado |
| reason phrase | frase de motivo | C | Texto descriptivo que acompaña al código de estado HTTP. | frase de razón |
| request line | línea de solicitud | C | Primera línea de una solicitud HTTP. | línea de petición |
| throughput | rendimiento | C | Cantidad de trabajo completado por unidad de tiempo. | caudal |
| URI | URI | A | Identificador uniforme de recursos. Se conserva la sigla. | URI |
| URL | URL | A | Localizador uniforme de recursos. Se conserva la sigla. | URL |
| CRLF | CRLF | A | Secuencia de fin de línea formada por retorno de carro y avance de línea. | CRLF |
| carriage return | retorno de carro | C | Carácter `\r`. | retorno de carro |
| line feed | avance de línea | C | Carácter `\n`. | salto de línea (para `\n`) |
| channel | canal | C | Conducto por el que se envían valores entre hilos. | canal |
| shared state | estado compartido | C | Datos accesibles por varios hilos. | estado compartido |
| mutex | mutex | B | Exclusión mutua que protege datos compartidos. Primera mención: «*mutex* (exclusión mutua)». | mutex |
| lock | bloqueo | C | Permiso de acceso exclusivo protegido por un mutex. | cerrojo |
| deadlock | deadlock | B | Situación en la que dos o más hilos esperan indefinidamente. Primera mención: «*deadlock* (bloqueo mutuo)». | abrazo mortal |
| atomic | atómico | C | Operación indivisible segura entre hilos. | atómico |
| data race | carrera de datos | C | Acceso concurrente no sincronizado a memoria, al menos una escritura. | carrera de datos |
| race condition | condición de carrera | C | Resultado incorrecto debido al orden impredecible de operaciones. | condición de carrera |
| thread safety | seguridad entre hilos | C | Propiedad de un tipo que puede usarse desde varios hilos sin errores. | seguridad de hilos |
| async | async | A | Palabra clave de Rust. En prosa: «asíncrono» o «programación asíncrona», nunca «async» como adjetivo suelto. | asíncrono como código |
| await | await | A | Palabra clave de Rust. En prosa: «esperar» o «punto de espera». | aguardar como código |
| CPU-bound | limitada por la CPU | C | Carga de trabajo dominada por el cálculo del procesador. | ligada a CPU |
| compute-bound | limitada por el cómputo | C | Carga dominada por operaciones de cálculo. | ligada a cómputo |
| I/O-bound | limitada por E/S | C | Carga dominada por operaciones de entrada/salida. | ligada a E/S |
| web scraper | web scraper | B | Programa que extrae datos de páginas web. Primera mención: «*web scraper* (extractor de datos web)». | raspador web |
| blocking | bloqueante | C | Que detiene la ejecución hasta completarse. | bloqueador |
| non-blocking | no bloqueante | C | Que permite seguir ejecutando mientras espera. | no bloqueador |
| await point | punto de espera | C | Lugar donde una función `async` cede el control al esperar un future. | punto de await |
| postfix keyword | palabra clave postfija | C | Palabra clave que se escribe después de una expresión, como `await`. | palabra clave posfija |
| promise | promise | B | Objeto que representa un valor futuro en otros lenguajes. Primera mención: «*promise* (promesa)». | promesa (como término único) |
| core | núcleo | C | Unidad de procesamiento de una CPU. | core (en prosa) |
| match guard | guarda de coincidencia | C | Condición adicional en una rama de `match`. Primera mención: «guarda de coincidencia (*match guard*)». | guarda de match |
| named variable | variable con nombre | C | Variable identificada por un nombre en un patrón. | variable nombrada |
| struct-like variant | variante similar a estructura | C | Variante de enumeración con campos con nombre. | variante tipo struct |
| tuple-like variant | variante similar a tupla | C | Variante de enumeración con campos sin nombre. | variante tipo tupla |
| asynchronous programming | programación asíncrona | C | Modelo de concurrencia cooperativa basado en futuros. | programación async |
| future | future | B | Valor que representa un cálculo que puede completarse más tarde. Primera mención: «*future* (futuro)». El trait `Future` no se traduce. | futuro (como término único) |
| stream | stream | B | Secuencia asíncrona de valores. Primera mención: «*stream* (flujo)». El trait `Stream` no se traduce. | flujo (como término único) |
| task | tarea | C | Unidad de trabajo programada por un ejecutor asíncrono. | tarea |
| scheduling | planificación | C | Asignación de tareas a recursos de ejecución. | programación (para scheduling) |
| executor | ejecutor | C | Componente que programa y ejecuta futuros. | ejecutor |
| runtime | runtime | B | Entorno de ejecución que provee un ejecutor y recursos. Primera mención: «*runtime* (entorno de ejecución)». | tiempo de ejecución |
| waker | waker | B | Objeto que notifica al ejecutor que un future puede progresar. Primera mención: «*waker* (despertador)». | despertador (como término único) |
| to poll | sondear | C | Consultar el estado de un future. El método `poll` no se traduce. | encuestar |
| polling | sondeo | C | Acción repetida de consultar un future. | polling (en prosa) |
| pinning | fijado | C | Garantía de que un valor no se mueve en memoria. Primera mención: «fijado (*pinning*)». | anclaje |
| work stealing | work stealing | B | Técnica de planificación en la que un hilo roba tareas a otro. Primera mención: «*work stealing* (robo de trabajo)». | robo de trabajo (como término único) |
| to pin | fijar | C | Garantizar que un valor no se mueve en memoria. El tipo `Pin` no se traduce. | anclar |
| pinned pointer | puntero fijado | C | Puntero a un valor que no se moverá en memoria. | puntero anclado |
| self-referential | autorreferencial | C | Que contiene una referencia a sí mismo. | autorreferente |
| streaming data type | tipo de datos de stream | C | Tipo que produce datos de forma incremental, como `Stream`. | tipo de datos en streaming |
| readiness | estar listo | C | Estado de un future que puede progresar; se vincula con `Poll::Ready`. | disponibilidad |
| rules of thumb | reglas prácticas | C | Pautas generales que no son absolutas. | reglas generales |
| fire and forget | lanzar y olvidar | C | Iniciar una tarea sin esperar su resultado. | disparar y olvidar |
| state machine | máquina de estados | C | Modelo de un future generado por el compilador. | autómata |
| to yield | ceder el control | C | Devolver el control al ejecutor. | rendir |
| backpressure | contrapresión | C | Mecanismo para que un productor no sature a un consumidor. | presión inversa |
| cancellation | cancelación | C | Abandono de un future antes de completarse. | cancelación |

## Programación orientada a objetos y patrones de diseño

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| object-oriented programming | programación orientada a objetos | C | Paradigma basado en objetos y mensajes. | POO (solo tras la primera mención) |
| encapsulation | encapsulación | C | Ocultación de detalles internos tras una interfaz. | encapsulamiento |
| inheritance | herencia | C | Reutilización de comportamiento mediante jerarquías de tipos. | herencia |
| polymorphism | polimorfismo | C | Capacidad de usar distintos tipos tras una interfaz común. | polimorfismo |
| state pattern | patrón de estado | C | Patrón que modela cambios de comportamiento según el estado. | patrón estado |
| state object | objeto de estado | C | Objeto que encapsula el comportamiento de un estado concreto. | objeto de estado |
| at operator | operador `@` | C | Operador de enlace de patrones que vincula un nombre y comprueba un patrón. Primera mención: «operador *at* (`@`)». | operador arroba |
| trait object | objeto trait | B | Véase «trait object». | objeto de trait |
| implementor | implementador | C | Tipo que implementa un trait. | implementante |
| media aggregator | agregador de medios | C | Aplicación que reúne contenido de distintas fuentes. | agregador multimedia |
| repost | republicación | C | Publicación que se comparte de nuevo. | reposteo |
| display formatting | formato de visualización | C | Representación de un valor para el usuario final mediante `Display`. | formato de presentación |
| type alias | alias de tipo | C | Nombre alternativo para un tipo mediante `type`. | alias del tipo |
| type synonym | sinónimo de tipo | C | Nombre alternativo para un tipo, equivalente a un alias. | sinónimo de tipo |
| unsized type | tipo sin tamaño conocido | C | Tipo cuyo tamaño no se conoce en tiempo de compilación; también DST. | tipo no dimensionado |
| dynamically sized type (DST) | tipo de tamaño dinámico (DST) | C | Tipo cuyo tamaño solo se conoce en tiempo de ejecución; la sigla DST se conserva. | tipo de tamaño variable |
| empty type | tipo vacío | C | Tipo sin valores, como `!` en su interpretación como never. | tipo vacío |
| opaque type | tipo opaco | C | Tipo cuya representación concreta no se expone, como `impl Trait`. | tipo opaco |
| initializer function | función inicializadora | C | Función que construye un valor nuevo. | función de inicialización |
| closure trait | trait de clausura | C | Trait que describe cómo se puede llamar a una clausura: `Fn`, `FnMut` o `FnOnce`. | trait de cierre |
| coercion | coerción | C | Conversión implícita de un tipo a otro compatible. | conversión forzada |
| overloadable | sobrecargable | C | Dicho de un operador que puede implementarse para tipos propios mediante un trait. | sobrecargable |
| short-circuit | cortocircuito | C | Evaluación que omite el segundo operando cuando el primero basta. | corto circuito |
| bitwise | bit a bit | C | Operación que actúa sobre los bits individuales de un valor. | a nivel de bits |
| range literal | literal de rango | C | Expresión como `1..=5` que representa un intervalo. | literal de intervalo |
| metavariable | metavariable | B | Variable que representa un fragmento de código en una macro. | meta-variable |
| namespace path | ruta de espacio de nombres | C | Ruta que incluye un espacio de nombres, como `std::io`. | ruta de namespaces |
| design pattern | patrón de diseño | C | Solución reutilizable a un problema de diseño. | patrón de diseño |

## Unsafe, macros y características avanzadas

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| unsafe | unsafe | A | Palabra clave y contexto de código con garantías que el compilador no verifica. En prosa: «código `unsafe`». | inseguro (como nombre del bloque) |
| undefined behavior | comportamiento indefinido | C | Comportamiento para el que Rust no garantiza semántica. | comportamiento no definido |
| soundness | solidez | C | Garantía de que una API segura no permite comportamiento indefinido. | sanidad |
| unsafe function | función `unsafe` | C | Función cuyo contrato debe cumplir el llamador. | función insegura |
| unsafe trait | trait `unsafe` | C | Trait cuya implementación debe cumplir garantías adicionales. | trait inseguro |
| static mutable | estática mutable | C | Variable `static mut`, insegura de modificar. | estático mutable |
| foreign function interface (FFI) | interfaz de función externa | C | Mecanismo para llamar código de otros lenguajes. La sigla FFI se conserva. | interfaz de funciones foráneas |
| application binary interface (ABI) | interfaz binaria de aplicación | C | Contrato binario entre código compilado. La sigla ABI se conserva. | interfaz binaria |
| union | unión | C | Tipo que superpone campos en memoria. La palabra clave `union` no se traduce. | unión |
| variadic | variádica | C | Función con número variable de argumentos. | variádica |
| macro | macro | C | Código que genera código. | macro |
| declarative macro | macro declarativa | C | Macro definida con `macro_rules!`. | macro declarativa |
| procedural macro | macro procedimental | C | Macro que opera sobre tokens en un crate separado. | macro procedimental |
| derive macro | macro derive | B | Macro que genera implementaciones automáticas. | macro de derivación |
| attribute macro | macro de atributo | C | Macro que transforma el elemento al que se aplica. | macro de atributos |
| function-like macro | macro similar a función | C | Macro procedimental invocada con `!`. | macro tipo función |
| hygiene | higiene | C | Propiedad de las macros que evita capturas accidentales de nombres. | higiene |
| token | token | B | Unidad léxica del código fuente. | token |
| token stream | flujo de tokens | C | Secuencia de tokens que recibe una macro. | corriente de tokens |
| fragment specifier | especificador de fragmento | C | Tipo de fragmento aceptado por una macro declarativa. | especificador de fragmentos |
| abstract syntax tree (AST) | árbol de sintaxis abstracta | C | Representación estructurada del código. La sigla AST se conserva. | árbol sintáctico abstracto |

## Ediciones, ecosistema y términos editoriales

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| edition | edición | C | Conjunto de cambios de Rust, como 2015, 2018, 2021 o 2024. | edición |
| nightly | nightly | B | Canal de desarrollo de Rust. Primera mención: «canal *nightly*». | nocturno |
| release channel | canal de publicación | C | Canal por el que se distribuye Rust: nightly, beta o stable. | canal de lanzamiento |
| release train | tren de publicaciones | C | Modelo de publicación periódica en el que cada versión «sale de la estación» cada seis semanas. | tren de lanzamiento |
| feature flag | flag de característica | B | Indicador que habilita una característica inestable. Primera mención: «*flag* de característica (*feature flag*)». | bandera de funcionalidad |
| feature gate | compuerta de característica | C | Mecanismo que impide usar una característica inestable salvo que se opte por ella. | puerta de característica |
| request for comments (RFC) | solicitud de comentarios (RFC) | C | Proceso de propuesta y revisión de cambios en Rust. La sigla RFC se conserva. | petición de comentarios |
| end of life (EOL) | fin de vida (EOL) | C | Momento en que una versión deja de recibir soporte. | fin de soporte |
| to backport | trasladar a una versión anterior | C | Aplicar una corrección de la rama principal a una rama de publicación anterior. | retroportar |
| release train schedule | horario de trenes | C | Calendario de publicaciones periódicas de Rust. | calendario de lanzamientos |
| stable | stable | B | Canal estable de Rust. Primera mención: «canal *stable*». | estable (como nombre del canal) |
| beta | beta | B | Canal de pruebas de Rust. | beta |
| toolchain | toolchain | B | Conjunto de herramientas de Rust para una versión. Primera mención: «*toolchain* (cadena de herramientas)». | cadena de herramientas (como término único) |
| crate | crate | B | Véase «crate». | caja |
| package manager | gestor de paquetes | C | Herramienta que descarga y gestiona dependencias. | manejador de paquetes |
| build tool | herramienta de compilación | C | Herramienta que compila y empaqueta código. | herramienta de build |
| dependency | dependencia | C | Paquete del que depende un proyecto. | dependencia |
| listing | listado | C | Bloque de código numerado y su explicación. En referencias: «listado 4-1». | listado de código, ejemplo |
| figure | figura | C | Imagen o diagrama numerado. | figura |
| filename | nombre de archivo | C | Ruta o nombre de un archivo. | nombre de fichero |
| file | archivo | C | Archivo del sistema de archivos. | fichero |
| directory | directorio | C | Contenedor de archivos. | carpeta (en contextos técnicos) |
| computer | computadora | C | Máquina que ejecuta programas. | ordenador |
| terminal | terminal | C | Interfaz de línea de comandos. | terminal |
| click | hacer clic | C | Acción de pulsar un botón. | cliquear |
| website | sitio web | C | Conjunto de páginas web. | página web (para todo el sitio) |
| link | enlace | C | Referencia a otro recurso. | link (en prosa) |
| online | en línea | C | Disponible a través de una red. | online |
| search | búsqueda | C | Función de búsqueda del sitio. | search |
| keyboard shortcut | atajo de teclado | C | Combinación de teclas. | shortcut |
| print | imprimir | C | Enviar la página a la impresora o generar una versión imprimible. | print |

## Edición interactiva

| Original | Decisión | Cat. | Definición y matices | Evitar |
|---|---|---|---|---|
| interactive mode | modo interactivo | C | Capa opcional de actividades y visualizaciones sobre el texto clásico. | modo interactivo |
| quiz | cuestionario | C | Actividad breve de recuperación o predicción. | quiz (en prosa), test |
| question | pregunta | C | Enunciado de una actividad. | pregunta |
| option | opción | C | Alternativa seleccionable de un cuestionario. | respuesta (cuando es una opción) |
| distractor | distractor | B | Opción incorrecta diseñada para revelar un error conceptual. Primera mención: «distractor (*distractor*)». | respuesta falsa |
| feedback | retroalimentación | C | Explicación que ayuda a comprender por qué una respuesta es válida o no. | feedback (en prosa) |
| explanation | explicación | C | Texto que conecta la respuesta con la regla de Rust. | justificación |
| visualization | visualización | C | Representación gráfica o por pasos de un estado o proceso. | gráfico (si es interactiva) |
| model | modelo | C | Abstracción pedagógica; no debe confundirse con la implementación literal. | simulación (cuando es conceptual) |
| progress | progreso | C | Estado local de capítulos y actividades completadas. | avance |
| completion | finalización | C | Acción de marcar una sección como completada. | completitud |
| toggle | interruptor | C | Control que activa o desactiva el modo interactivo. | toggle (en prosa) |
| localStorage | localStorage | A | API del navegador usada para guardar el progreso local. | almacenamiento local (como API) |
| accessibility | accesibilidad | C | Cualidad de un recurso usable por personas con distintas capacidades. | accesibilidad |
| screen reader | lector de pantalla | C | Tecnología de asistencia que lee la interfaz. | lector de pantalla |
| reduced motion | movimiento reducido | C | Preferencia del sistema para evitar animaciones. | movimiento reducido |

## Formas verbales y expresiones recurrentes

| Original | Decisión | Cat. | Nota |
|---|---|---|---|
| let's | vamos a + infinitivo | C | «Veamos», «analicemos», «probemos». No usar «Vamos a que…». |
| we | nosotros / se impersonal | C | Preferir la primera persona del plural o la voz activa; evitar el «nosotros» innecesario. |
| you | tú / te / tu | C | Segunda persona singular; nunca «usted» ni «vosotros». |
| your code | tu código | C | Concordancia en singular. |
| note that | ten en cuenta que | C | Alternativas: «observa que», «recuerda que». |
| for example | por ejemplo | C | No usar «p. ej.» en el cuerpo del texto. |
| in other words | en otras palabras | C | — |
| however | sin embargo | C | — |
| therefore | por lo tanto | C | — |
| keep in mind | ten en cuenta | C | — |
| this means that | esto significa que | C | — |
| at runtime | en tiempo de ejecución | C | No confundir con el sustantivo «runtime». |
| at compile time | en tiempo de compilación | C | — |
| out of bounds | fuera de los límites | C | — |
| thread-safe | seguro entre hilos | C | — |
| memory-safe | seguro en cuanto a memoria | C | — |
| zero-cost | de coste cero | C | — |
| fine-grained | de grano fino | C | — |
| trade-off | compromiso | C | No usar «tradeoff» en prosa. |
| boilerplate | código repetitivo | C | — |
| feature | característica / función | C | Para Cargo: «feature» se conserva (A). |
| bug | error | C | «Bug» solo si se cita el término original. |
| edge case | caso límite | C | — |
| happy path | caso ideal | C | — |
| under the hood | internamente | C | — |
| out of the box | de forma predeterminada | C | — |
| from scratch | desde cero | C | — |
| step by step | paso a paso | C | — |
| hands-on | práctico | C | — |
| source code | código fuente | C | — |
| binary | binario | C | — |
| executable | ejecutable | C | — |
| command | comando | C | — |
| shell | shell | B | Primera mención: «*shell* (intérprete de comandos)». |
| path | ruta | C | En sistemas de archivos y módulos. |
| root | raíz | C | — |
| parent | padre | C | Para módulos y directorios. |
| child | hijo | C | Para módulos y procesos. |
| default | predeterminado | C | — |
| custom | personalizado | C | — |
| built-in | integrado | C | — |
| standard library | biblioteca estándar | C | — |
| slice | slice | B | Véase «slice». |
| closure | clausura | C | Véase «closure». |
| iterator | iterador | C | Véase «iterator». |
| trait | trait | B | Véase «trait». |
| crate | crate | B | Véase «crate». |

## Términos que no deben confundirse

| Par | Diferencia | Decisión |
|---|---|---|
| ownership / borrowing | La propiedad determina quién libera; el préstamo permite usar sin poseer. | «propiedad» / «préstamo» |
| move / copy | Mover invalida el origen; copiar lo duplica. | «mover» / «copiar» |
| clone / copy | `Clone` es explícito y puede ser costoso; `Copy` es implícito y barato. | «clonar» / «copiar» |
| concurrency / parallelism | La concurrencia intercala tareas; el paralelismo las ejecuta a la vez. | «concurrencia» / «paralelismo» |
| data race / race condition | La carrera de datos es un acceso no sincronizado; la condición de carrera es un resultado dependiente del orden. | «carrera de datos» / «condición de carrera» |
| `String` / `str` | `String` posee y puede crecer; `str` es una secuencia inmutable, usada como `&str`. | No traducir los tipos |
| trait / type | Un trait define comportamiento; un type define datos. | «trait» / «tipo» |
| lifetime / scope | El tiempo de vida es la validez de una referencia; el ámbito es la región de un nombre. | «tiempo de vida» / «ámbito» |
| reference / pointer | Una referencia es un préstamo seguro; un puntero es una dirección, posiblemente cruda. | «referencia» / «puntero» |
| memory safety / thread safety | La primera evita accesos inválidos a memoria; la segunda evita errores entre hilos. | «seguridad de memoria» / «seguridad entre hilos» |
| async / multithreading | La asincronía es concurrencia cooperativa; el multihilo usa varios hilos del sistema. | «asíncrono» / «multihilo» |
| panic / error | Un panic es irrecuperable por defecto; un error `Result` es recuperable. | «panic» / «error» |
| `Option` / `Result` | `Option` representa ausencia; `Result` representa éxito o error. | No traducir los tipos |
| statement / expression | Una sentencia ejecuta una acción; una expresión produce un valor. | «sentencia» / «expresión» |
| parameter / argument | El parámetro se declara; el argumento se pasa. | «parámetro» / «argumento» |
| declaration / definition | La declaración introduce un nombre; la definición aporta el valor o cuerpo. | «declaración» / «definición» |

## Registro de cambios terminológicos

| Fecha | Término | Decisión anterior | Decisión nueva | Motivo | Capítulos revisados |
|---|---|---|---|---|---|
| 2026-12-08 | — | — | Versión inicial | Fundación del glosario | — |
| 2026-12-08 | signature | signatura | firma | «Firma» es el término habitual en programación en español; «signatura» suena libresco. | ch07, ch09, ch10 |
| 2026-12-08 | to leak | filtrar | provocar una fuga | «Filtrar memoria» se interpreta como filtrar, no como perder memoria. | ch15 |

> **Mantenimiento:** al añadir o cambiar un término, actualiza esta tabla, revisa los
> capítulos ya traducidos con `rg` y registra la revisión en `PROGRESS.md`.
