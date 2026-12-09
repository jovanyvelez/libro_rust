# Glosario de la edición en español {#glosario-edicion-espanola}

> **Recurso adicional de la edición en español.** Este glosario no forma parte del libro original. Reúne las decisiones terminológicas de la traducción para que puedas consultar cómo se ha vertido cada concepto y por qué. La fuente de verdad del proyecto es `GLOSSARY.md`; esta página se genera automáticamente.

Los términos de la **categoría A** no se traducen nunca: son palabras clave, tipos, funciones, comandos, rutas o APIs. Los de la **categoría B** se conservan en inglés porque su traducción resultaría artificial o dificultaría el uso del ecosistema; suelen explicarse la primera vez que aparecen. Los de la **categoría C** se traducen, con el término inglés entre paréntesis cuando es pedagógicamente útil. Esta página sigue el orden temático del glosario de trabajo.

## Índice temático

- [Términos fundamentales: propiedad, préstamos y tipos](#glosario-1-terminos-fundamentales-propiedad-prestamos-y-tipos)
- [Términos generales de programación](#glosario-2-terminos-generales-de-programacion)
- [Traits, genéricos y abstracción](#glosario-3-traits-genericos-y-abstraccion)
- [Errores, pruebas y herramientas](#glosario-4-errores-pruebas-y-herramientas)
- [Punteros inteligentes y gestión de memoria](#glosario-5-punteros-inteligentes-y-gestion-de-memoria)
- [Concurrencia y asincronía](#glosario-6-concurrencia-y-asincronia)
- [Programación orientada a objetos y patrones de diseño](#glosario-7-programacion-orientada-a-objetos-y-patrones-de-diseno)
- [Unsafe, macros y características avanzadas](#glosario-8-unsafe-macros-y-caracteristicas-avanzadas)
- [Ediciones, ecosistema y términos editoriales](#glosario-9-ediciones-ecosistema-y-terminos-editoriales)
- [Edición interactiva](#glosario-10-edicion-interactiva)
- [Formas verbales y expresiones recurrentes](#glosario-11-formas-verbales-y-expresiones-recurrentes)

También puedes usar la búsqueda del sitio (tecla `S` o `/`) para localizar un término en todo el libro.

## Términos fundamentales: propiedad, préstamos y tipos {#glosario-1-terminos-fundamentales-propiedad-prestamos-y-tipos}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| ownership | propiedad | C | Conjunto de reglas que determina qué variable posee un valor y cuándo se libera. Primera mención: «propiedad (*ownership*)». |
| owner | propietario | C | Variable o valor responsable de liberar un recurso. |
| borrowing | préstamo | C | Acceso a un valor mediante una referencia sin tomar su propiedad. Primera mención: «préstamo (*borrowing*)». |
| borrow checker | borrow checker | B | Componente del compilador que verifica las reglas de propiedad y préstamo. Primera mención: «el *borrow checker* (verificador de préstamos)». |
| to borrow | tomar prestado / prestar | C | «Una referencia toma prestado el valor»; «el propietario presta el valor». Se evita la voz pasiva innecesaria. |
| mutable reference | referencia mutable | C | Referencia `&mut T`; permite modificar el valor prestado. |
| immutable reference | referencia inmutable | C | Referencia `&T`; no permite modificar el valor. |
| shared reference | referencia compartida | C | `&T`: permite accesos compartidos; ciertos tipos ofrecen mutabilidad interior. Véase [Referencias y préstamos](ch04-02-references-and-borrowing.html). |
| exclusive reference | referencia exclusiva | C | `&mut T`: concede acceso exclusivo, de lectura y escritura, mientras está activo el préstamo. Véase [Referencias mutables](ch04-02-references-and-borrowing.html#mutable-references). |
| move semantics | semántica de movimiento | C | Transferencia de la propiedad a otro enlace; el origen deja de ser válido. |
| to move | mover | C | Transferir la propiedad de un valor. |
| copy semantics | semántica de copia | C | Duplicación de datos para tipos que implementan `Copy`. |
| to copy | copiar | C | Duplicar un valor sin invalidar el original. |
| clone | clonar / clon | C | Obtención explícita de otro valor mediante `Clone`. Un `String` tiene búfer independiente tras `s.clone()`; otros tipos pueden compartir recursos. Véase [clonación](ch04-01-what-is-ownership.html#variables-and-data-interacting-with-clone). |
| shadowing | sombreado | C | Declaración de un nuevo enlace con el mismo nombre que uno anterior. Primera mención: «sombreado (*shadowing*)». |
| to shadow | sombrear | C | Declarar una variable que oculta otra del mismo nombre. |
| stack | pila | C | Región de memoria de crecimiento automático; también «pila de llamadas». |
| heap | montículo | C | Región de memoria para asignaciones dinámicas. Primera mención: «montículo (*heap*)». |
| pointer | puntero | C | Dirección de memoria. |
| smart pointer | puntero inteligente | C | Tipo que actúa como puntero y añade propiedad o metadatos, como `Box<T>`. |
| box | caja | C | Contenedor que almacena un valor en el montículo; el tipo `Box<T>` no se traduce. |
| graph | grafo | C | Estructura de nodos conectados por aristas. |
| node | nodo | C | Elemento de un grafo o estructura enlazada. |
| edge | arista | C | Conexión entre dos nodos de un grafo. |
| socket | socket | B | Extremo de una conexión de red. Primera mención: «*socket* (conexión)». |
| single-threaded | de un solo hilo | C | Que se ejecuta en un único hilo. |
| multithreaded | multihilo | C | Que usa varios hilos. |
| marker trait | trait marcador | C | Trait sin métodos que indica una propiedad del tipo, como `Send` o `Sync`. |
| concurrency primitive | primitiva de concurrencia | C | Tipo o mecanismo básico para coordinar hilos. |
| to unlock | desbloquear | C | Liberar un bloqueo adquirido previamente. |
| single ownership | propiedad única | C | Modelo en el que un valor tiene un solo propietario. |
| multiple ownership | propiedad múltiple | C | Modelo en el que varios valores comparten la propiedad, como con `Rc<T>`. El verbo «compartir la propiedad» es válido en prosa. |
| join handle | manejador de hilo | C | Valor devuelto por `spawn` que permite esperar a un hilo; el tipo `JoinHandle<T>` no se traduce. |
| reference | referencia | C | Préstamo de un valor mediante `&` o `&mut`. |
| raw pointer | puntero crudo | B | `*const T` o `*mut T`; no garantiza seguridad. Primera mención: «puntero crudo (*raw pointer*)». |
| raw borrow operator | operador de préstamo crudo | C | Sintaxis `&raw const` y `&raw mut` que crea un puntero crudo sin crear una referencia. |
| dangling reference | referencia colgante | C | Referencia a memoria ya liberada; Rust la impide en código seguro. |
| dereferencing | desreferenciación | C | Acceso al valor apuntado mediante `*`. |
| deref coercion | coerción de desreferencia | C | Conversión automática de `&T` a `&U` cuando `T: Deref<Target=U>`. Primera mención: «coerción de desreferencia (*deref coercion*)». |
| indirection | indirección | C | Acceso a un valor a través de un puntero o referencia. |
| recursive type | tipo recursivo | C | Tipo que contiene un valor de su propio tipo. |
| regular reference | referencia normal | C | Referencia `&T` en contraste con un puntero inteligente. |
| owned value | valor con propietario | C | Valor que tiene un propietario y se libera cuando este sale del ámbito. |
| dangling pointer | puntero colgante | C | Puntero a memoria que ya se liberó. |
| multibyte | multibyte | B | Que ocupa más de un byte. |
| to dereference | desreferenciar | C | Aplicar el operador `*` a una referencia o puntero. |
| aliasing | aliasing | B | Existencia de dos referencias utilizables al mismo dato. Primera mención: «*aliasing* (solapamiento de referencias)». |
| mutability | mutabilidad | C | Capacidad de modificar un valor. |
| interior mutability | mutabilidad interior | C | Patrón que permite mutar datos a través de una referencia compartida, con reglas en tiempo de ejecución. |
| test double | doble de prueba | C | Objeto que sustituye a otro en una prueba. Primera mención: «doble de prueba (*test double*)». |
| mock object | objeto simulado | C | Objeto de prueba que registra llamadas y devuelve respuestas preparadas. Primera mención: «objeto simulado (*mock object*)». |
| halting problem | problema de la parada | C | Problema indecidible de determinar si un programa termina. |
| runtime borrowing checks | préstamos comprobados en tiempo de ejecución | C | Reglas de préstamo verificadas mientras el programa se ejecuta, como en `RefCell<T>`. |
| stunt double | doble de riesgo | C | Persona que sustituye a un actor en escenas peligrosas; analogía de `RefCell<T>`. |
| lifetime | tiempo de vida | C | Validez de una referencia; no es lo mismo que el ámbito. Primera mención: «tiempo de vida (*lifetime*)». |
| scope | ámbito | C | Región del programa donde un nombre es válido. |
| lifetime elision | elisión de tiempos de vida | C | Reglas que permiten omitir anotaciones de tiempo de vida. |
| lifetime parameter | parámetro de tiempo de vida | C | Parámetro como `'a` que relaciona la validez de referencias. |
| input lifetime | tiempo de vida de entrada | C | Tiempo de vida asociado a un parámetro de función. |
| output lifetime | tiempo de vida de salida | C | Tiempo de vida asociado al valor de retorno. |
| lifetime annotation | anotación de tiempo de vida | C | Sintaxis como `'a` que declara una relación de tiempos de vida. |
| lifetime contract | contrato de tiempos de vida | C | Relación que una firma garantiza entre las referencias de entrada y salida. |
| owned type | tipo propietario | C | Tipo que posee sus datos, como `String`, a diferencia de `&str`. |
| test runner | ejecutor de pruebas | C | Componente que descubre y ejecuta las pruebas. |
| benchmark test | prueba de rendimiento | C | Prueba que mide el rendimiento de un fragmento de código. |
| test framework | marco de prueba | C | Conjunto de herramientas y convenciones para escribir pruebas. |
| failure message | mensaje de fallo | C | Mensaje que explica por qué falló una prueba. |
| format string | cadena de formato | C | Cadena con marcadores que se sustituyen por valores. |
| to pass | pasar | C | Dicho de una prueba, satisfacer sus aserciones. |
| to fail | fallar | C | Dicho de una prueba, no satisfacer sus aserciones. |
| generic type | tipo genérico | C | Tipo parametrizado por otros tipos. |
| type inference | inferencia de tipos | C | Deducción automática de tipos por parte del compilador. |
| type annotation | anotación de tipo | C | Indicación explícita del tipo de un enlace o expresión. |
| scalar type | tipo escalar | C | Enteros, coma flotante, booleanos y caracteres. |
| compound type | tipo compuesto | C | Tuplas y arrays. |
| integer | entero | C | Tipo numérico sin parte fraccionaria. |
| floating-point number | número de coma flotante | C | Tipo con parte fraccionaria, como `f64`. |
| boolean | booleano | C | Valor `true` o `false`. |
| character | carácter | C | Valor escalar Unicode representado por `char`. |
| string | cadena de texto | C | Secuencia de texto UTF-8. Los tipos `String` y `str` no se traducen. |
| string literal | literal de cadena | C | Texto entre comillas en el código fuente. |
| string slice | slice de cadena | C | `&str`, vista de una cadena. |
| byte | byte | B | Unidad de 8 bits; plural «bytes». |
| collection | colección | C | Estructura que agrupa varios valores, como `Vec`, `String` o `HashMap`. |
| key | clave | C | Identificador que se asocia a un valor en un mapa. |
| hashing function | función de hash | C | Función que transforma datos en un valor de tamaño fijo. |
| hasher | hasher | B | Tipo que implementa `BuildHasher` y calcula hashes. Primera mención: «*hasher* (calculador de hash)». |
| grapheme cluster | grupo de grafemas | C | Secuencia de uno o más puntos de código que forma un carácter visible. |
| subslice | subslice | B | Slice que es parte de otro slice. |
| back office | trastienda | C | Zona interna de una organización, usada como metáfora de privacidad. |
| to bring into scope | traer al ámbito | C | Hacer que un nombre sea visible en un ámbito mediante `use`. |
| idiomatic | idiomático | C | Que sigue las convenciones y el estilo de la comunidad. |
| alias | alias | C | Nombre alternativo para un elemento. |
| ancestor module | módulo antecesor | C | Módulo que contiene a otro en la jerarquía. |
| best practices | buenas prácticas | C | Convenciones recomendadas por la comunidad. |
| unwind | desenrollar | C | Deshacer la pila de llamadas al producirse un panic. |
| to abort | abortar | C | Terminar el proceso sin desenrollar la pila. |
| buffer overread | sobrelectura de búfer | C | Lectura de memoria más allá de los límites de un búfer. Primera mención: «sobrelectura de búfer (*buffer overread*)». |
| bad state | estado defectuoso | C | Estado interno que viola una invariante del programa. Primera mención: «estado defectuoso (*bad state*)». |
| parser | analizador sintáctico | C | Componente que convierte texto en una estructura sintáctica. |
| to parse | analizar sintácticamente | C | Convertir texto en una estructura sintáctica. |
| rate limit | límite de frecuencia | C | Restricción del número de operaciones por unidad de tiempo. |
| calling code | código que llama | C | Código que invoca una función o método. |
| release mode | perfil release | C | Perfil de compilación optimizada de Cargo. |
| catch-all pattern | patrón de captura general | C | Patrón que coincide con cualquier valor restante. |
| catch-all arm | rama de captura general | C | Rama de `match` que cubre los casos restantes. |
| syntax sugar | azúcar sintáctico | C | Sintaxis más cómoda que equivale a una construcción más detallada. |
| comprehensive type system | sistema de tipos integral | C | Sistema de tipos que cubre muchos casos y garantías. |
| null | null | A | Concepto de otros lenguajes; Rust no tiene un valor `null`. Se conserva en minúscula. |
| return early | retorno anticipado | C | Salir de una función en cuanto se cumple una condición. |
| tuple | tupla | C | Agrupación ordenada de valores de tipos posiblemente distintos. |
| array | array | B | Colección de longitud fija con elementos del mismo tipo. Primera mención: «*array* (arreglo)». |
| slice | slice | B | Vista contigua de una secuencia. Primera mención: «*slice* (porción)». |
| unit type | tipo unitario | C | El tipo `()`, con un único valor. |
| unit struct | estructura unitaria | C | Estructura sin campos. |
| tuple struct | estructura de tupla | C | Estructura con campos sin nombre. |
| field | campo | C | Componente con nombre de una estructura. |
| variant | variante | C | Cada una de las alternativas de una enumeración. |
| enum | enumeración | C | Tipo con un conjunto cerrado de variantes. La palabra clave `enum` no se traduce. |
| pattern | patrón | C | Forma que se compara con un valor. |
| pattern matching | coincidencia de patrones | C | Comparación de un valor con patrones. Primera mención: «coincidencia de patrones (*pattern matching*)». |
| destructuring | desestructuración | C | Extracción de partes de un valor mediante un patrón. |
| match arm | rama de `match` | C | Cada alternativa de una expresión `match`. |
| guard | guarda | C | Condición adicional en una rama de `match`. |
| binding | enlace | C | Asociación de un nombre con un valor o patrón. |
| placeholder | marcador de posición | C | Valor temporal o patrón que ocupa un lugar. |
| wildcard | comodín | C | El patrón `_`, que ignora un valor. |
| refutable pattern | patrón refutable | C | Patrón que puede no coincidir. |
| irrefutable pattern | patrón irrefutable | C | Patrón que siempre coincide. |

## Términos generales de programación {#glosario-2-terminos-generales-de-programacion}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| Rustaceans | Rustaceans | B | Nombre que se da a sí misma la comunidad de Rust. Se conserva y no se traduce. |
| identifier | identificador | C | Nombre de una función, variable, tipo, módulo u otro elemento. |
| raw identifier | identificador crudo | C | Identificador con prefijo `r#` que permite usar una palabra clave como nombre. Primera mención: «identificador crudo (*raw identifier*)». |
| primitive casting | conversión de tipos primitivos | C | Conversión explícita entre tipos escalares con `as`. |
| higher ranked lifetime | tiempo de vida de rango superior | C | Tiempo de vida cuantificado sobre una función, usado en restricciones como `for<'a>`. |
| inherent implementation | implementación inherente | C | Bloque `impl` que añade métodos directamente a un tipo, sin un trait. |
| visibility | visibilidad | C | Grado de acceso público o privado de un elemento. |
| hardcoded | codificado directamente | C | Valor incorporado en el código fuente y fijado en tiempo de compilación. |
| hash map | mapa hash | C | Colección que asocia claves con valores; `HashMap` no se traduce. |
| test driven development (TDD) | desarrollo guiado por pruebas | C | Metodología que escribe primero una prueba que falla y después el código que la satisface. La sigla TDD se conserva. |
| refutability | refutabilidad | C | Propiedad de un patrón que puede no coincidir. |
| sender | transmisor | C | Extremo que envía valores por un canal. |
| receiver side | lado receptor | C | Extremo que recibe valores de un canal. |
| conditional loop | bucle condicional | C | Bucle que se repite mientras se cumpla una condición. |
| overall type | tipo general | C | Tipo resultante que debe coincidir en todas las ramas de una expresión. |
| type error | error de tipos | C | Error de incompatibilidad entre tipos. |
| to destructure | desestructurar | C | Extraer partes de un valor mediante un patrón. |
| function signature | firma de función | C | Declaración de parámetros y valor de retorno de una función. |
| graceful shutdown | apagado ordenado | C | Cierre que permite terminar el trabajo en curso antes de detenerse. |
| guessing game | juego de adivinanzas | C | Programa en el que se intenta adivinar un número secreto. |
| guess | intento | C | Valor que introduce el jugador al intentar adivinar. |
| to guess | adivinar / acertar | C | Proponer un valor en un juego de adivinanzas; «acertar» si es correcto. |
| secret number | número secreto | C | Valor que el juego elige y que el jugador debe adivinar. |
| random number generator | generador de números aleatorios | C | Componente que produce valores aleatorios. |
| to seed | inicializar con una semilla | C | Proporcionar un valor inicial al generador aleatorio. |
| handle | manejador | C | Referencia que representa un recurso o extremo de un canal. |
| range expression | expresión de rango | C | Expresión como `1..=100` que representa un intervalo. |
| patch release | versión de parche | C | Publicación que corrige errores sin cambiar la API pública incompatible. |
| reproducible build | compilación reproducible | C | Compilación que produce el mismo resultado a partir de las mismas entradas. |
| artifact | artefacto | C | Archivo generado por una compilación o herramienta. |
| regression | regresión | C | Defecto que rompe funcionalidad que antes funcionaba. |
| newline | salto de línea | C | Carácter que marca el final de una línea. |
| catch-all value | valor comodín | C | Valor que coincide con cualquier caso restante. |
| embedded devices | dispositivos embebidos | C | Sistemas con recursos limitados integrados en otros dispositivos. |
| Internet of Things (IoT) | Internet de las Cosas (IoT) | C | Red de dispositivos conectados. La sigla IoT se conserva. |
| machine learning | aprendizaje automático | C | Técnicas que permiten a un sistema aprender de datos. |
| stakeholder | grupo de interés | C | Persona o grupo afectado por un proyecto. |
| constant expression | expresión constante | C | Expresión que el compilador puede evaluar en tiempo de compilación. |
| snake case | snake case | B | Convención de nombres en minúsculas separadas por guiones bajos. |
| constant | constante | C | Valor inmutable declarado con `const`. |
| function | función | C | Bloque de código con nombre que puede recibir y devolver valores. |
| method | método | C | Función asociada a un tipo que recibe `self`. |
| parameter | parámetro | C | Variable declarada en la firma de una función o método. |
| argument | argumento | C | Valor concreto que se pasa a una función o método. |
| statement | sentencia | C | Instrucción que ejecuta una acción y no produce un valor. |
| expression | expresión | C | Construcción que produce un valor. |
| block | bloque | C | Grupo de sentencias y expresiones delimitado por llaves. |
| comment | comentario | C | Texto ignorado por el compilador. |
| compiler | compilador | C | Programa que traduce código fuente a código ejecutable. Para el recorrido completo, véase [De los lenguajes interpretados a Rust](como-funciona-la-compilacion.html). |
| interpreter | intérprete | C | Programa que analiza y ejecuta código sin producir necesariamente un ejecutable independiente. |
| bytecode | bytecode | B | Representación intermedia de instrucciones que ejecuta una máquina virtual, como en CPython. |
| just-in-time compilation | compilación JIT | C | Optimización y compilación de fragmentos mientras el programa se ejecuta, habitual en motores de JavaScript. Primera mención: «compilación JIT (*just-in-time*)». |
| linker | enlazador | C | Herramienta que combina código objeto y bibliotecas para producir un ejecutable o una biblioteca. |
| linking | enlazado | C | Etapa que resuelve símbolos y reúne las piezas de un programa. |
| compile time | tiempo de compilación | C | Momento en que el compilador analiza y traduce el código, antes de ejecutarlo. |
| run time | tiempo de ejecución | C | Momento en que el programa ya se está ejecutando. Distinto del sustantivo *runtime* (entorno de ejecución). |
| static type checking | comprobación estática de tipos | C | Verificación de tipos antes de ejecutar, como en Rust. |
| dynamic type checking | comprobación dinámica de tipos | C | Verificación de tipos mientras el programa se ejecuta, como en Python o JavaScript. |
| runtime error | error en tiempo de ejecución | C | Fallo que ocurre con el programa ya en marcha, por ejemplo un pánico o un archivo ausente. |
| logical error | error lógico | C | Programa que compila y termina, pero produce un resultado distinto del pretendido. |
| warning | advertencia | C | Aviso del compilador que no impide compilar. |
| error message | mensaje de error | C | Texto que explica un error del compilador o del programa. |
| input | entrada | C | Datos que recibe un programa o función. |
| output | salida | C | Datos que produce un programa o función. |
| to build | compilar | C | Producir un binario o artefacto a partir del código fuente. |
| to run | ejecutar | C | Iniciar un programa. |
| to execute | ejecutar | C | Llevar a cabo una instrucción o programa. |
| to install | instalar | C | Incorporar una herramienta o paquete al sistema. |
| to update | actualizar | C | Reemplazar por una versión más reciente. |
| version | versión | C | Identificador de una publicación del software. |
| release | publicación / release | C | Versión lista para uso general. En Cargo se conserva `release` como nombre de perfil. |
| dependency | dependencia | C | Paquete externo que necesita un proyecto. |
| library | biblioteca | C | Conjunto de código reutilizable. |
| source code | código fuente | C | Texto escrito en un lenguaje de programación. |
| executable | ejecutable | C | Archivo binario que puede ejecutarse. |
| command | comando | C | Instrucción introducida en una terminal. |
| terminal | terminal | C | Programa para introducir comandos. |
| shell | shell | B | Intérprete de comandos. Primera mención: «*shell* (intérprete de comandos)». |
| environment variable | variable de entorno | C | Valor del entorno de un proceso. |
| standard output | salida estándar | C | Flujo de salida normal de un programa. |
| standard error | error estándar | C | Flujo de salida para mensajes de error. |
| to redirect | redirigir | C | Enviar un flujo a otro destino. |
| pipe | tubería | C | Conexión entre la salida de un proceso y la entrada de otro. |
| integer overflow | desbordamiento de enteros | C | Resultado de una operación entera que no cabe en el tipo. Primera mención: «desbordamiento de enteros (*integer overflow*)». |
| two's complement | complemento a dos | C | Representación binaria de enteros con signo. |
| wrapping | envolvente | C | Comportamiento que da la vuelta al rango de un entero; los métodos `wrapping_*` no se traducen. |
| signed | con signo | C | Tipo entero que puede representar valores negativos. |
| unsigned | sin signo | C | Tipo entero que solo representa valores no negativos. |
| loop label | etiqueta de bucle | C | Nombre como `'outer` que identifica un bucle para `break` o `continue`. |
| unit value | valor unitario | C | El único valor del tipo `()`. |
| statically typed | de tipado estático | C | Lenguaje en el que los tipos se comprueban en tiempo de compilación. |
| index | índice | C | Posición de un elemento en una colección. |
| indexing | indexación | C | Acceso a un elemento mediante un índice. |
| remainder | resto | C | Resultado del operador `%`. |
| floating-point | coma flotante | C | Representación de números con parte fraccionaria. |
| struct | estructura | C | Tipo con campos con nombre. La palabra clave `struct` no se traduce. |
| field init shorthand | sintaxis abreviada de inicialización de campos | C | Atajo que permite escribir `field` en lugar de `field: field`. |
| struct update syntax | sintaxis de actualización de estructuras | C | Sintaxis `..other` para completar una estructura con los campos restantes. |
| dot notation | notación de punto | C | Sintaxis `valor.campo` o `valor.método()`. |
| getter | getter | B | Método que devuelve el valor de un campo. Primera mención: «*getter* (método de acceso)». |
| setter | setter | B | Método que modifica el valor de un campo. Primera mención: «*setter* (método de modificación)». |
| automatic referencing and dereferencing | referenciación y desreferenciación automáticas | C | Ajuste automático de `&`, `&mut` y `*` al llamar a métodos. |
| receiver | receptor | C | Valor sobre el que se invoca un método, normalmente `self`. |
| outer attribute | atributo externo | C | Atributo aplicado a un elemento con `#[...]`; los internos usan `#![...]`. |
| pretty Debug formatting | formato `Debug` legible | C | Salida de `{:#?}`, con sangría y saltos de línea. |
| module | módulo | C | Unidad de organización y visibilidad. |
| cheat sheet | hoja de referencia rápida | C | Resumen condensado de la sintaxis o los pasos esenciales. |
| front of house | sala | C | Zona pública de un restaurante, usada como analogía de la API pública. Primera mención: «sala (*front of house*)». |
| back of house | zona interna | C | Zona de servicio de un restaurante, usada como analogía de los detalles internos. Primera mención: «zona interna (*back of house*)». |
| sibling module | módulo hermano | C | Módulo que comparte el mismo módulo padre. |
| glob operator | operador glob | B | Operador `*` que importa todos los elementos públicos de un módulo. |
| signature | firma | C | Declaración de los parámetros y el valor de retorno de una función o método. |
| linter | linter | B | Herramienta de análisis estático que señala patrones problemáticos. Primera mención: «*linter* (analizador estático)». |
| lint | lint | B | Advertencia o regla de análisis estático. Primera mención: «*lint* (aviso de análisis estático)». |
| derivable trait | trait derivable | C | Trait que puede implementarse automáticamente con `derive`. |
| hash function | función hash | C | Función que asigna datos de tamaño arbitrario a un valor de tamaño fijo. |
| not-a-number (NaN) | no es un número (NaN) | C | Valor especial de coma flotante que representa un resultado no numérico. |
| sort order | orden de clasificación | C | Orden en el que se comparan y ordenan los valores. |
| package | paquete | C | Unidad de Cargo. |
| crate | crate | B | Unidad de compilación de Rust. |
| path | ruta | C | Secuencia que identifica un elemento o archivo. |
| trait | trait | B | Comportamiento compartido. |
| generic | genérico | C | Parametrizado por tipos. |
| type mismatch | discrepancia de tipos | C | Error que ocurre cuando se espera un tipo y se proporciona otro incompatible. |
| caller | quien llama | C | Función o código que invoca otra función. |
| item | elemento | C | Declaración de nivel superior: función, estructura, enumeración, módulo, etc. |
| closure | clausura | C | Función anónima que captura su entorno. |
| iterator | iterador | C | Secuencia perezosa de elementos. |
| thread | hilo | C | Unidad de ejecución del sistema. |
| channel | canal | C | Medio de comunicación entre hilos o tareas. |
| mutex | mutex | B | Exclusión mutua. |
| runtime | runtime | B | Entorno de ejecución. |
| future | future | B | Cálculo asíncrono pendiente. |
| stream | stream | B | Secuencia asíncrona de valores. |
| task | tarea | C | Unidad de trabajo asíncrona. |
| executor | ejecutor | C | Componente que programa futuros. |
| macro | macro | C | Código que genera código. |
| attribute | atributo | C | Metadato aplicado a un elemento con `#[...]`. |
| unsafe | unsafe | A | Contexto con garantías no verificadas por el compilador. |
| undefined behavior | comportamiento indefinido | C | Comportamiento sin garantías semánticas. |
| trait bound | restricción de trait | C | Requisito de que un tipo genérico implemente ciertos traits. |
| trait object | objeto trait | B | Valor que representa un tipo que implementa un trait, tras `dyn`. |
| supertrait | supertrait | B | Trait que exige la implementación de otro trait. |
| default method | método predeterminado | C | Implementación de método proporcionada por el trait. |
| associated type | tipo asociado | C | Tipo declarado dentro de un trait y definido por cada implementación. |
| associated constant | constante asociada | C | Constante declarada en un trait o implementación. |
| associated function | función asociada | C | Función definida en un `impl` que no recibe `self`. |
| monomorphization | monomorfización | C | Generación de código especializado para cada tipo concreto. |
| static dispatch | despacho estático | C | Resolución de llamadas en tiempo de compilación. |
| dynamic dispatch | despacho dinámico | C | Resolución de llamadas en tiempo de ejecución mediante una vtable. |
| vtable | vtable | B | Tabla de punteros a métodos usada por el despacho dinámico. Primera mención: «*vtable* (tabla de métodos virtuales)». |
| object safety | object safety | B | Conjunto de condiciones para usar un trait como objeto trait. Primera mención: «*object safety* (seguridad para objetos)». |
| coherence | coherencia | C | Reglas que garantizan que una implementación no sea ambigua. |
| orphan rule | regla del huérfano | C | Regla que exige que el trait o el tipo sea local para implementar un trait. |
| blanket implementation | implementación blanket | B | Implementación genérica que cubre muchos tipos. Primera mención: «implementación *blanket* (general)». |
| newtype pattern | patrón newtype | B | Envolver un tipo en una estructura de un solo campo para añadir seguridad o traits. |
| zero-cost abstraction | abstracción de coste cero | C | Abstracción cuyo uso no añade sobrecoste en tiempo de ejecución. |
| operator overloading | sobrecarga de operadores | C | Implementación de operadores para tipos propios mediante traits. |
| fully qualified syntax | sintaxis totalmente cualificada | C | Forma de llamar a un método indicando el trait y el tipo. |
| never type | tipo never | B | El tipo `!`, que representa una expresión que no devuelve un valor. Primera mención: «tipo *never* (`!`)». |
| diverging function | función divergente | C | Función que nunca retorna normalmente. |
| dynamically sized type | tipo de tamaño dinámico | C | Tipo cuyo tamaño no se conoce en tiempo de compilación, como `str`. |
| sized | con tamaño conocido | C | Propiedad de los tipos que implementan `Sized`. El trait `Sized` no se traduce. |
| zero-sized type | tipo de tamaño cero | C | Tipo que no ocupa espacio, como `()`. |
| function pointer | puntero a función | C | Valor `fn` que apunta a código ejecutable. |
| giveaway | sorteo / regalo | C | Promoción en la que se regala algo; el contexto decide «sorteo» o «regalo». |
| mailing list | lista de correo | C | Lista de suscriptores que reciben mensajes por correo electrónico. |
| limited-edition | de edición limitada | C | Producto producido en cantidad restringida. |
| in stock | en existencias | C | Disponible para su venta o uso inmediato. |
| to capture | capturar | C | Tomar prestado o mover valores del entorno en una clausura. |
| consuming adapter | adaptador consumidor | C | Método de iterador que lo agota, como `sum` o `collect`. |
| benchmark | prueba de rendimiento | C | Medición comparativa del rendimiento. La salida `bench:` no se traduce. |
| zero-overhead principle | principio de sobrecarga cero | C | Principio de que las abstracciones no deben añadir coste si no se usan. |
| loop unrolling | desenrollado de bucles | C | Transformación del compilador que replica el cuerpo de un bucle. |
| bounds checking | comprobación de límites | C | Verificación de que un índice está dentro de los límites. |
| assembly | código ensamblador | C | Representación de bajo nivel generada por el compilador. |
| iterator pattern | patrón iterador | C | Patrón de diseño que proporciona acceso secuencial a los elementos. |
| lazy | perezoso | C | Que no se evalúa hasta que se necesita. |
| iterator adapter | adaptador de iterador | C | Método que transforma un iterador y devuelve otro. |
| consumer | consumidor | C | Método que agota un iterador, como `collect` o `sum`. |
| lazy evaluation | evaluación perezosa | C | Cálculo que se pospone hasta que se necesita el resultado. |
| turbofish | turbofish | B | Sintaxis `::<>` para especificar parámetros de tipo. Primera mención: «*turbofish* (`::<>`)». |

## Traits, genéricos y abstracción {#glosario-3-traits-genericos-y-abstraccion}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|

## Errores, pruebas y herramientas {#glosario-4-errores-pruebas-y-herramientas}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| error handling | manejo de errores | C | Estrategias para responder a fallos. |
| file handle | manejador de archivo | C | Valor que representa un archivo abierto. |
| helper method | método auxiliar | C | Método pequeño que facilita una tarea común. |
| to chain method calls | encadenar llamadas a métodos | C | Escribir varias llamadas seguidas con `.`. |
| recoverable error | error recuperable | C | Error representado por `Result` que el programa puede manejar. |
| unrecoverable error | error irrecuperable | C | Error que provoca un `panic` o aborta el programa. |
| to propagate | propagar | C | Devolver un error al llamador mediante `?` o `return`. |
| panic | panic | B | Aborto controlado del programa. Primera mención: «*panic* (pánico)». El macro `panic!` no se traduce. |
| backtrace | backtrace | B | Traza de las llamadas activas al producirse un panic. Primera mención: «*backtrace* (traza de la pila)». |
| to unwrap | desenvolver | C | Obtener el valor de un `Option` o `Result`, con panic si no existe. El método `unwrap` no se traduce. |
| assertion | aserción | C | Comprobación que debe cumplirse durante una prueba. |
| unit test | prueba unitaria | C | Prueba de una unidad pequeña de código. |
| integration test | prueba de integración | C | Prueba que usa la API pública de un crate. |
| documentation test | prueba de documentación | C | Ejemplo de documentación que se compila y ejecuta con `cargo test`. |
| documentation comment | comentario de documentación | C | Comentario `///` o `//!` que genera documentación. |
| binary target | objetivo binario | C | Artefacto ejecutable de un paquete de Cargo. |
| library target | objetivo de biblioteca | C | Artefacto de biblioteca de un paquete de Cargo. |
| license identifier | identificador de licencia | C | Valor como `MIT` o `Apache-2.0` en los metadatos de un crate. |
| metadata | metadatos | C | Información descriptiva de un paquete. |
| API token | token de API | C | Credencial para autenticarse ante un servicio. |
| installation root | raíz de instalación | C | Directorio donde se instalan los binarios. |
| crate registry | registro de crates | C | Servicio que aloja y distribuye crates. |
| to deprecate | marcar como obsoleto | C | Señalar que una API o versión ya no se recomienda. |
| first-come, first-served | por orden de llegada | C | Orden de atención según el momento de llegada. |
| front page | página principal | C | Página inicial de un sitio o documentación. |
| to render | renderizar | C | Generar la representación final de un documento. |
| ungraceful shutdown | apagado no ordenado | C | Cierre abrupto que no espera a terminar el trabajo en curso. |
| job | trabajo | C | Unidad de trabajo enviada a un grupo de hilos; el tipo `Job` no se traduce. |
| worker thread | hilo trabajador | C | Hilo de un grupo que espera y ejecuta trabajos. |
| to disconnect | desconectar | C | Cerrar una conexión o canal. |
| double panic | doble panic | C | Segundo panic producido mientras se maneja el primero. |
| duck typing | duck typing | B | Tipado dinámico basado en el comportamiento observable. Primera mención: «*duck typing* (tipado pato)». |
| dyn compatibility | compatibilidad con `dyn` | C | Condiciones para usar un trait como objeto trait. |
| to inline | insertar en línea | C | Sustituir una llamada por el cuerpo de la función. |
| bounded parametric polymorphism | polimorfismo paramétrico acotado | C | Polimorfismo con restricciones sobre los tipos. |
| subclass | subclase | C | Clase que hereda de otra. |
| type placeholder | marcador de posición de tipo | C | Marca `_` que pide al compilador inferir un tipo. |
| to disambiguate | desambiguar | C | Resolver una ambigüedad entre nombres o implementaciones. |
| wrapper type | tipo envoltorio | C | Tipo que envuelve a otro para añadir comportamiento o seguridad. |
| thin wrapper | envoltura fina | C | Envoltorio mínimo sobre otro tipo. |
| associated items | elementos asociados | C | Tipos, constantes y funciones declarados en un trait o `impl`. |
| test harness | arnés de pruebas | B | Infraestructura que ejecuta y reporta pruebas. Primera mención: «arnés de pruebas (*test harness*)». |
| test suite | conjunto de pruebas | C | Grupo completo de pruebas de un proyecto. |
| test mode | modo de prueba | C | Configuración de Cargo para compilar y ejecutar pruebas. |
| test thread | hilo de prueba | C | Hilo que ejecuta una prueba en paralelo. |
| test summary | resumen de las pruebas | C | Recuento final de pruebas aprobadas, fallidas e ignoradas. |
| command line tool | herramienta de línea de comandos | C | Programa que se ejecuta desde una terminal. |
| file path | ruta de archivo | C | Ubicación de un archivo en el sistema de archivos. |
| debug macro | macro de depuración | C | Macro como `dbg!` que imprime información de depuración. |
| cross-platform | multiplataforma | C | Que funciona en varios sistemas operativos. |
| query argument | argumento de búsqueda | C | Argumento que contiene el texto que se buscará. |
| case-sensitive | sensible a mayúsculas | C | Que distingue mayúsculas de minúsculas. |
| case-insensitive | insensible a mayúsculas | C | Que no distingue mayúsculas de minúsculas. |
| failing test | prueba que falla | C | Prueba que no satisface la aserción esperada. |
| test coverage | cobertura de pruebas | C | Grado en que las pruebas ejercitan el código. |
| query string | cadena de consulta | C | Parte de una URL o argumento que contiene la búsqueda. |
| skeleton implementation | implementación esqueleto | C | Versión mínima que compila pero aún no implementa la lógica. |
| casing | uso de mayúsculas y minúsculas | C | Forma en que se escriben las letras de un texto. |
| help text | texto de ayuda | C | Mensaje que explica cómo usar un comando o programa. |
| cmdlet | cmdlet | A | Tipo de comando de PowerShell. Se conserva. |
| I/O | E/S | C | Entrada/salida. La sigla se escribe «E/S» en español; `std::io` no se traduce. |
| test binary | binario de pruebas | C | Ejecutable generado por Cargo para ejecutar pruebas. |
| release profile | perfil de compilación | C | Conjunto de opciones de compilación; `release` y `dev` son nombres propios. |
| workspace | espacio de trabajo | C | Conjunto de paquetes gestionados por un mismo `Cargo.toml`. Primera mención: «espacio de trabajo (*workspace*)». |
| separation of concerns | separación de responsabilidades | C | Principio de dividir el código según las responsabilidades de cada parte. |
| argument parser | analizador de argumentos | C | Componente que interpreta los argumentos de la línea de comandos. |
| exit status | estado de salida | C | Código que un proceso devuelve al terminar. |
| error code | código de error | C | Valor numérico que indica el resultado de un proceso. |
| maintainer | quien mantiene el código | C | Persona responsable de mantener un proyecto. |
| side effect | efecto secundario | C | Cambio observable que una función produce además de devolver un valor. |
| member package | paquete miembro | C | Paquete que forma parte de un espacio de trabajo de Cargo. |
| output directory | directorio de salida | C | Directorio donde se escriben los artefactos generados. |
| path dependency | dependencia de ruta | C | Dependencia especificada mediante una ruta local en lugar de un registro. |
| top-level directory | directorio de nivel superior | C | Directorio raíz de un proyecto o espacio de trabajo. |
| strong reference | referencia fuerte | C | Referencia que incrementa el conteo de propiedad de `Rc` o `Arc`. |
| weak reference | referencia débil | C | Referencia que no incrementa el conteo de propiedad; puede no ser válida. |
| cons list | lista cons | B | Estructura recursiva de pares enlazados, tradicional en Lisp. Primera mención: «lista cons (*cons list*)». |
| registry | registro | C | Índice de paquetes, como crates.io. |
| semantic versioning | versionado semántico | C | Esquema `MAJOR.MINOR.PATCH`. |
| to yank | retirar | C | Marcar una versión publicada para que no se use en nuevas dependencias. |
| binary | binario | C | Programa ejecutable. |
| crate root | raíz del crate | C | Archivo fuente que define el módulo raíz de un crate. |
| binary crate | crate binario | C | Crate con función `main`. |
| library crate | crate de biblioteca | C | Crate sin función `main`, pensado para reutilización. |
| privacy | privacidad | C | Control de acceso a elementos de un módulo. |
| re-export | reexportación | C | Hacer público un elemento importado con `pub use`. |
| prelude | prelude | B | Conjunto de elementos importados automáticamente. Primera mención: «*prelude* (preludio)». |
| glob import | importación global | C | Importación con `*` de todos los elementos públicos. |
| command line | línea de comandos | C | Interfaz textual para ejecutar programas. |
| flag | opción | C | Argumento que activa o configura un comportamiento. |

## Punteros inteligentes y gestión de memoria {#glosario-5-punteros-inteligentes-y-gestion-de-memoria}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| reference counting | conteo de referencias | C | Técnica que cuenta cuántas referencias fuertes existen a un valor. |
| strong count | conteo fuerte | C | Número de referencias `Rc` o `Arc` que poseen el valor. |
| weak count | conteo débil | C | Número de referencias `Weak` que observan el valor sin poseerlo. |
| reference cycle | ciclo de referencias | C | Referencias mutuas que impiden liberar memoria. |
| memory leak | fuga de memoria | C | Memoria que deja de ser accesible sin liberarse. |
| to leak | provocar una fuga | C | Hacer que un valor no se libere, por ejemplo con `Box::leak`. |
| allocation | asignación de memoria | C | Reserva de memoria en el montículo. |
| to allocate | asignar | C | Reservar memoria. |
| deallocation | liberación de memoria | C | Devolución de memoria al sistema. |
| destructor | destructor | C | Código que se ejecuta al liberar un valor. El trait `Drop` no se traduce. |
| drop | liberación | C | Acción de ejecutar `Drop` y liberar un valor. El método `drop` no se traduce. |
| ownership transfer | transferencia de propiedad | C | Movimiento de la propiedad a otro enlace. |
| double free | doble liberación | C | Error de liberar la misma memoria dos veces. |
| use after free | uso después de liberar | C | Error de acceder a memoria ya liberada. |

## Concurrencia y asincronía {#glosario-6-concurrencia-y-asincronia}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| concurrency | concurrencia | C | Ejecución de tareas que progresan de forma intercalada. |
| parallelism | paralelismo | C | Ejecución simultánea real en varios núcleos. |
| multithreading | multihilo | C | Uso de varios hilos. |
| to spawn | lanzar / generar | C | Crear un hilo o una tarea. |
| spawned thread | hilo generado | C | Hilo creado con `spawn`. |
| to join | esperar / unir | C | Bloquear hasta que un hilo termina. El método `join` no se traduce. |
| thread pool | grupo de hilos | C | Conjunto reutilizable de hilos trabajadores. Primera mención: «grupo de hilos (*thread pool*)». |
| message passing | paso de mensajes | C | Comunicación entre hilos mediante canales. |
| request | solicitud | C | Mensaje que un cliente envía a un servidor. |
| response | respuesta | C | Mensaje que un servidor devuelve a un cliente. |
| header | encabezado | C | Campo de metadatos de una solicitud o respuesta HTTP. |
| status code | código de estado | C | Número que indica el resultado de una solicitud HTTP. |
| status line | línea de estado | C | Primera línea de una respuesta HTTP. |
| reason phrase | frase de motivo | C | Texto descriptivo que acompaña al código de estado HTTP. |
| request line | línea de solicitud | C | Primera línea de una solicitud HTTP. |
| throughput | rendimiento | C | Cantidad de trabajo completado por unidad de tiempo. |
| URI | URI | A | Identificador uniforme de recursos. Se conserva la sigla. |
| URL | URL | A | Localizador uniforme de recursos. Se conserva la sigla. |
| CRLF | CRLF | A | Secuencia de fin de línea formada por retorno de carro y avance de línea. |
| carriage return | retorno de carro | C | Carácter `\r`. |
| line feed | avance de línea | C | Carácter `\n`. |
| shared state | estado compartido | C | Datos accesibles por varios hilos. |
| lock | bloqueo | C | Permiso de acceso exclusivo protegido por un mutex. |
| deadlock | deadlock | B | Situación en la que dos o más hilos esperan indefinidamente. Primera mención: «*deadlock* (bloqueo mutuo)». |
| atomic | atómico | C | Operación indivisible segura entre hilos. |
| data race | carrera de datos | C | Acceso concurrente no sincronizado a memoria, al menos una escritura. |
| race condition | condición de carrera | C | Resultado incorrecto debido al orden impredecible de operaciones. |
| thread safety | seguridad entre hilos | C | Propiedad de un tipo que puede usarse desde varios hilos sin errores. |
| async | async | A | Palabra clave de Rust. En prosa: «asíncrono» o «programación asíncrona», nunca «async» como adjetivo suelto. |
| await | await | A | Palabra clave de Rust. En prosa: «esperar» o «punto de espera». |
| CPU-bound | limitada por la CPU | C | Carga de trabajo dominada por el cálculo del procesador. |
| compute-bound | limitada por el cómputo | C | Carga dominada por operaciones de cálculo. |
| I/O-bound | limitada por E/S | C | Carga dominada por operaciones de entrada/salida. |
| web scraper | web scraper | B | Programa que extrae datos de páginas web. Primera mención: «*web scraper* (extractor de datos web)». |
| blocking | bloqueante | C | Que detiene la ejecución hasta completarse. |
| non-blocking | no bloqueante | C | Que permite seguir ejecutando mientras espera. |
| await point | punto de espera | C | Lugar donde una función `async` cede el control al esperar un future. |
| postfix keyword | palabra clave postfija | C | Palabra clave que se escribe después de una expresión, como `await`. |
| promise | promise | B | Objeto que representa un valor futuro en otros lenguajes. Primera mención: «*promise* (promesa)». |
| core | núcleo | C | Unidad de procesamiento de una CPU. |
| match guard | guarda de coincidencia | C | Condición adicional en una rama de `match`. Primera mención: «guarda de coincidencia (*match guard*)». |
| named variable | variable con nombre | C | Variable identificada por un nombre en un patrón. |
| struct-like variant | variante similar a estructura | C | Variante de enumeración con campos con nombre. |
| tuple-like variant | variante similar a tupla | C | Variante de enumeración con campos sin nombre. |
| asynchronous programming | programación asíncrona | C | Modelo de concurrencia cooperativa basado en futuros. |
| scheduling | planificación | C | Asignación de tareas a recursos de ejecución. |
| waker | waker | B | Objeto que notifica al ejecutor que un future puede progresar. Primera mención: «*waker* (despertador)». |
| to poll | sondear | C | Consultar el estado de un future. El método `poll` no se traduce. |
| polling | sondeo | C | Acción repetida de consultar un future. |
| pinning | fijado | C | Garantía de que un valor no se mueve en memoria. Primera mención: «fijado (*pinning*)». |
| work stealing | work stealing | B | Técnica de planificación en la que un hilo roba tareas a otro. Primera mención: «*work stealing* (robo de trabajo)». |
| to pin | fijar | C | Garantizar que un valor no se mueve en memoria. El tipo `Pin` no se traduce. |
| pinned pointer | puntero fijado | C | Puntero a un valor que no se moverá en memoria. |
| self-referential | autorreferencial | C | Que contiene una referencia a sí mismo. |
| streaming data type | tipo de datos de stream | C | Tipo que produce datos de forma incremental, como `Stream`. |
| readiness | estar listo | C | Estado de un future que puede progresar; se vincula con `Poll::Ready`. |
| rules of thumb | reglas prácticas | C | Pautas generales que no son absolutas. |
| fire and forget | lanzar y olvidar | C | Iniciar una tarea sin esperar su resultado. |
| state machine | máquina de estados | C | Modelo de un future generado por el compilador. |
| to yield | ceder el control | C | Devolver el control al ejecutor. |
| backpressure | contrapresión | C | Mecanismo para que un productor no sature a un consumidor. |
| cancellation | cancelación | C | Abandono de un future antes de completarse. |

## Programación orientada a objetos y patrones de diseño {#glosario-7-programacion-orientada-a-objetos-y-patrones-de-diseno}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| object-oriented programming | programación orientada a objetos | C | Paradigma basado en objetos y mensajes. |
| encapsulation | encapsulación | C | Ocultación de detalles internos tras una interfaz. |
| inheritance | herencia | C | Reutilización de comportamiento mediante jerarquías de tipos. |
| polymorphism | polimorfismo | C | Capacidad de usar distintos tipos tras una interfaz común. |
| state pattern | patrón de estado | C | Patrón que modela cambios de comportamiento según el estado. |
| state object | objeto de estado | C | Objeto que encapsula el comportamiento de un estado concreto. |
| at operator | operador `@` | C | Operador de enlace de patrones que vincula un nombre y comprueba un patrón. Primera mención: «operador *at* (`@`)». |
| implementor | implementador | C | Tipo que implementa un trait. |
| media aggregator | agregador de medios | C | Aplicación que reúne contenido de distintas fuentes. |
| repost | republicación | C | Publicación que se comparte de nuevo. |
| display formatting | formato de visualización | C | Representación de un valor para el usuario final mediante `Display`. |
| type alias | alias de tipo | C | Nombre alternativo para un tipo mediante `type`. |
| type synonym | sinónimo de tipo | C | Nombre alternativo para un tipo, equivalente a un alias. |
| unsized type | tipo sin tamaño conocido | C | Tipo cuyo tamaño no se conoce en tiempo de compilación; también DST. |
| dynamically sized type (DST) | tipo de tamaño dinámico (DST) | C | Tipo cuyo tamaño solo se conoce en tiempo de ejecución; la sigla DST se conserva. |
| empty type | tipo vacío | C | Tipo sin valores, como `!` en su interpretación como never. |
| opaque type | tipo opaco | C | Tipo cuya representación concreta no se expone, como `impl Trait`. |
| initializer function | función inicializadora | C | Función que construye un valor nuevo. |
| closure trait | trait de clausura | C | Trait que describe cómo se puede llamar a una clausura: `Fn`, `FnMut` o `FnOnce`. |
| coercion | coerción | C | Conversión implícita de un tipo a otro compatible. |
| overloadable | sobrecargable | C | Dicho de un operador que puede implementarse para tipos propios mediante un trait. |
| short-circuit | cortocircuito | C | Evaluación que omite el segundo operando cuando el primero basta. |
| bitwise | bit a bit | C | Operación que actúa sobre los bits individuales de un valor. |
| range literal | literal de rango | C | Expresión como `1..=5` que representa un intervalo. |
| metavariable | metavariable | B | Variable que representa un fragmento de código en una macro. |
| namespace path | ruta de espacio de nombres | C | Ruta que incluye un espacio de nombres, como `std::io`. |
| design pattern | patrón de diseño | C | Solución reutilizable a un problema de diseño. |

## Unsafe, macros y características avanzadas {#glosario-8-unsafe-macros-y-caracteristicas-avanzadas}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| soundness | solidez | C | Garantía de que una API segura no permite comportamiento indefinido. |
| unsafe function | función `unsafe` | C | Función cuyo contrato debe cumplir el llamador. |
| unsafe trait | trait `unsafe` | C | Trait cuya implementación debe cumplir garantías adicionales. |
| static mutable | estática mutable | C | Variable `static mut`, insegura de modificar. |
| foreign function interface (FFI) | interfaz de función externa | C | Mecanismo para llamar código de otros lenguajes. La sigla FFI se conserva. |
| application binary interface (ABI) | interfaz binaria de aplicación | C | Contrato binario entre código compilado. La sigla ABI se conserva. |
| union | unión | C | Tipo que superpone campos en memoria. La palabra clave `union` no se traduce. |
| variadic | variádica | C | Función con número variable de argumentos. |
| declarative macro | macro declarativa | C | Macro definida con `macro_rules!`. |
| procedural macro | macro procedimental | C | Macro que opera sobre tokens en un crate separado. |
| derive macro | macro derive | B | Macro que genera implementaciones automáticas. |
| attribute macro | macro de atributo | C | Macro que transforma el elemento al que se aplica. |
| function-like macro | macro similar a función | C | Macro procedimental invocada con `!`. |
| hygiene | higiene | C | Propiedad de las macros que evita capturas accidentales de nombres. |
| token | token | B | Unidad léxica del código fuente. |
| token stream | flujo de tokens | C | Secuencia de tokens que recibe una macro. |
| fragment specifier | especificador de fragmento | C | Tipo de fragmento aceptado por una macro declarativa. |
| abstract syntax tree (AST) | árbol de sintaxis abstracta | C | Representación estructurada del código. La sigla AST se conserva. |

## Ediciones, ecosistema y términos editoriales {#glosario-9-ediciones-ecosistema-y-terminos-editoriales}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| edition | edición | C | Conjunto de cambios de Rust, como 2015, 2018, 2021 o 2024. |
| nightly | nightly | B | Canal de desarrollo de Rust. Primera mención: «canal *nightly*». |
| release channel | canal de publicación | C | Canal por el que se distribuye Rust: nightly, beta o stable. |
| release train | tren de publicaciones | C | Modelo de publicación periódica en el que cada versión «sale de la estación» cada seis semanas. |
| feature flag | flag de característica | B | Indicador que habilita una característica inestable. Primera mención: «*flag* de característica (*feature flag*)». |
| feature gate | compuerta de característica | C | Mecanismo que impide usar una característica inestable salvo que se opte por ella. |
| request for comments (RFC) | solicitud de comentarios (RFC) | C | Proceso de propuesta y revisión de cambios en Rust. La sigla RFC se conserva. |
| end of life (EOL) | fin de vida (EOL) | C | Momento en que una versión deja de recibir soporte. |
| to backport | trasladar a una versión anterior | C | Aplicar una corrección de la rama principal a una rama de publicación anterior. |
| release train schedule | horario de trenes | C | Calendario de publicaciones periódicas de Rust. |
| stable | stable | B | Canal estable de Rust. Primera mención: «canal *stable*». |
| beta | beta | B | Canal de pruebas de Rust. |
| toolchain | toolchain | B | Conjunto de herramientas de Rust para una versión. Primera mención: «*toolchain* (cadena de herramientas)». |
| package manager | gestor de paquetes | C | Herramienta que descarga y gestiona dependencias. |
| build tool | herramienta de compilación | C | Herramienta que compila y empaqueta código. |
| listing | listado | C | Bloque de código numerado y su explicación. En referencias: «listado 4-1». |
| figure | figura | C | Imagen o diagrama numerado. |
| filename | nombre de archivo | C | Ruta o nombre de un archivo. |
| file | archivo | C | Archivo del sistema de archivos. |
| directory | directorio | C | Contenedor de archivos. |
| computer | computadora | C | Máquina que ejecuta programas. |
| click | hacer clic | C | Acción de pulsar un botón. |
| website | sitio web | C | Conjunto de páginas web. |
| link | enlace | C | Referencia a otro recurso. |
| online | en línea | C | Disponible a través de una red. |
| search | búsqueda | C | Función de búsqueda del sitio. |
| keyboard shortcut | atajo de teclado | C | Combinación de teclas. |
| print | imprimir | C | Enviar la página a la impresora o generar una versión imprimible. |

## Edición interactiva {#glosario-10-edicion-interactiva}

| Inglés | Español | Cat. | Definición y matices |
|---|---|---|---|
| interactive mode | modo interactivo | C | Capa opcional de actividades y visualizaciones sobre el texto clásico. |
| quiz | cuestionario | C | Actividad breve de recuperación o predicción. |
| question | pregunta | C | Enunciado de una actividad. |
| option | opción | C | Alternativa seleccionable de un cuestionario. |
| distractor | distractor | B | Opción incorrecta diseñada para revelar un error conceptual. Primera mención: «distractor (*distractor*)». |
| feedback | retroalimentación | C | Explicación que ayuda a comprender por qué una respuesta es válida o no. |
| explanation | explicación | C | Texto que conecta la respuesta con la regla de Rust. |
| visualization | visualización | C | Representación gráfica o por pasos de un estado o proceso. |
| model | modelo | C | Abstracción pedagógica; no debe confundirse con la implementación literal. |
| progress | progreso | C | Estado local de capítulos y actividades completadas. |
| completion | finalización | C | Acción de marcar una sección como completada. |
| toggle | interruptor | C | Control que activa o desactiva el modo interactivo. |
| localStorage | localStorage | A | API del navegador usada para guardar el progreso local. |
| accessibility | accesibilidad | C | Cualidad de un recurso usable por personas con distintas capacidades. |
| screen reader | lector de pantalla | C | Tecnología de asistencia que lee la interfaz. |
| reduced motion | movimiento reducido | C | Preferencia del sistema para evitar animaciones. |

## Formas verbales y expresiones recurrentes {#glosario-11-formas-verbales-y-expresiones-recurrentes}

| Inglés | Español | Cat. | Definición y matices |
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
| root | raíz | C | — |
| parent | padre | C | Para módulos y directorios. |
| child | hijo | C | Para módulos y procesos. |
| default | predeterminado | C | — |
| custom | personalizado | C | — |
| built-in | integrado | C | — |
| standard library | biblioteca estándar | C | — |

---

Si detectas una inconsistencia entre esta página y el texto del libro, consulta el capítulo correspondiente y abre una incidencia en el repositorio de la edición española. Las decisiones terminológicas se revisan de forma retrospectiva en todos los capítulos.
