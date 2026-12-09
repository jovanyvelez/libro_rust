# De los lenguajes interpretados a Rust: cómo funciona la compilación {#de-los-interpretados-a-rust}

> **Recurso adicional de la edición en español.** Esta página no forma parte del libro
> original. Amplía la explicación del capítulo 1 para quienes llegan de Python,
> JavaScript, PHP o Ruby, o para quienes aprenden a programar por primera vez. El texto
> clásico sigue siendo la referencia; aquí solo se añade el modelo mental necesario para
> leerlo con comodidad.

## Para qué sirve esta página {#para-que-sirve-esta-pagina}

El capítulo 1 ya muestra cómo compilar y ejecutar un programa, y el capítulo 2 introduce
`cargo`. Esta página responde a una pregunta anterior: **¿qué ocurre entre el archivo que
escribes y el programa que se ejecuta?** Entender ese recorrido hace que los mensajes del
compilador dejen de parecer un muro de texto: cada diagnóstico señala una parte concreta
de ese proceso.

No necesitas saber cómo está construido un compilador por dentro. Basta con distinguir
cuatro momentos: escribir, compilar, enlazar y ejecutar.

## Código fuente, compilador e intérprete {#codigo-fuente-compilador-e-interprete}

El **código fuente** es el texto que escribes, normalmente en un archivo con extensión
`.rs`. Es una instrucción para una herramienta, no algo que el procesador ejecute tal cual.

Un **compilador** lee el código fuente y lo traduce a otra representación. Un
**intérprete** también lee y ejecuta el código, pero suele hacerlo sin generar primero un
ejecutable independiente. La diferencia importante no es «uno traduce y el otro no»:
ambos procesan el texto. La diferencia está en **cuándo** se realiza cada paso y **qué
artefacto** se obtiene.

Rust usa un compilador, `rustc`, que produce código máquina y, tras el enlazado, un
**archivo ejecutable**. Ese archivo se puede copiar a otra máquina compatible y ejecutar
sin necesidad de tener el código fuente ni el compilador de Rust.

## No hay dos bandos: intérpretes, bytecode y JIT {#no-hay-dos-bandos}

Decir «Python es interpretado y Rust es compilado» es una simplificación útil al
principio, pero inexacta si se toma como una dicotomía rígida.

- **CPython**, la implementación más habitual de Python, no se limita a leer el texto
  línea por línea. Primero lo compila a **bytecode**, una representación intermedia de
  instrucciones sencillas, y después una máquina virtual ejecuta ese bytecode. Los
  archivos `.pyc` de `__pycache__` son una muestra de ese paso intermedio.
- **JavaScript** se ejecuta en motores como V8, SpiderMonkey o JavaScriptCore. Estos
  motores analizan el código, generan bytecode y, para las partes que se usan mucho,
  pueden aplicar compilación **JIT** (*just-in-time*): optimizan el código mientras el
  programa ya se está ejecutando.
- **Rust** compila por adelantado (*ahead-of-time*): el binario se produce antes de
  ejecutarlo. Aun así, un programa Rust también tiene un tiempo de ejecución: el sistema
  operativo lo carga, se ejecutan comprobaciones como la de índices de un array, y puede
  haber pánicos, errores de entrada/salida y errores de lógica.

El **bytecode** es código para una máquina virtual, no para el procesador directamente.
El **código máquina** son instrucciones que el procesador de destino entiende. Un
ejecutable contiene código máquina más datos y metadatos que el sistema operativo
necesita para cargarlo.

> **Idea clave:** el modelo de ejecución (intérprete, bytecode, JIT, compilación
> anticipada) y el sistema de tipos (estático o dinámico) son decisiones distintas,
> aunque a menudo se confundan. CPython compila a bytecode y tiene tipos dinámicos; Rust
> compila a código máquina y comprueba tipos de forma estática.

## El recorrido completo {#el-recorrido-completo}

El camino habitual de un programa Rust es:

1. **Escribes el código fuente.** Varios archivos `.rs`, organizados por Cargo.
2. **`rustc` analiza y comprueba.** Traduce el texto a una representación interna,
   verifica la sintaxis, resuelve nombres y comprueba tipos y reglas del lenguaje.
3. **Se genera código objeto.** Es código máquina parcial: todavía puede referirse a
   funciones de tu proyecto o a bibliotecas externas.
4. **El enlazador reúne las piezas.** El **enlazado** (*linking*) conecta tu código con la
   biblioteca estándar, los crates y el arranque que espera el sistema operativo. El
   resultado es un ejecutable o una biblioteca.
5. **Ejecutas el programa.** El sistema operativo carga el archivo, reserva memoria y
   empieza por un punto de entrada que termina llamando a `main`.
6. **El programa se ejecuta.** Durante ese tiempo de ejecución puede leer datos, crear
   hilos, fallar por un índice fuera de rango o terminar con un error lógico.

Las etapas 2–4 son el **tiempo de compilación**. Las etapas 5–6 son el **tiempo de
ejecución**. Algunas cosas ocurren en ambos: un cálculo puede hacerse al compilar
(como `const TWO: u32 = 1 + 1;`) o al ejecutar (como sumar dos valores leídos del usuario).

El compilador y el enlazador tienen responsabilidades distintas: `rustc` comprueba y
genera código objeto; el enlazador combina ese código con las bibliotecas y produce el
archivo final. Cargo no sustituye a ninguno de los dos: coordina ambos pasos, resuelve
dependencias y decide qué compilar.

## Comparación breve con Python y JavaScript {#comparacion-python-javascript-rust}

| Aspecto | Python (CPython) | JavaScript (motor V8) | Rust |
|---|---|---|---|
| Cómo se prepara | Se compila a bytecode y lo ejecuta una máquina virtual. | Se analiza, se genera bytecode y los fragmentos calientes pueden optimizarse con JIT. | `rustc` compila a código máquina; el enlazador produce un ejecutable. |
| Qué sueles distribuir | El archivo `.py` (y, a veces, el `.pyc`). | El archivo `.js`. | Un binario o una biblioteca; también puedes distribuir el código fuente. |
| Tipos | Dinámicos; se comprueban al ejecutar. Las anotaciones son opcionales y herramientas externas pueden revisarlas. | Dinámicos; se comprueban al ejecutar. TypeScript añade comprobación estática opcional. | Estáticos; se comprueban al compilar. |
| Un nombre inexistente | `NameError` al ejecutar esa línea. | `ReferenceError` al ejecutar esa línea. | Error de compilación. |
| Una operación incompatible | `TypeError` al ejecutar. | Puede fallar con `TypeError` o convertirse silenciosamente en otro valor. | Error de compilación, salvo las comprobaciones que quedan para el tiempo de ejecución. |
| Qué errores quedan | Ejecución y lógica. | Ejecución y lógica. | Ejecución (pánicos, E/S) y lógica. |

Un ejemplo de operación incompatible:

```python
# Python: el error aparece al ejecutar esta línea.
numero = "uno"
print(numero + 1)
```

```javascript
// JavaScript: también falla al ejecutar, aunque algunas sumas se convierten en texto.
const numero = "uno";
console.log(numero.toFixed(2));
```

```rust,compile_fail,E0308,noplayground
// Rust: el compilador rechaza la operación antes de crear un ejecutable.
fn main() {
    let numero: u8 = "uno";
}
```

La diferencia no es que Python «no compruebe» nada: CPython detecta errores de sintaxis
antes de ejecutar la primera instrucción y comprueba tipos en cada operación. La
diferencia es que Rust puede comprobar muchas de esas operaciones **sin ejecutar el
programa**, porque los tipos forman parte de la firma y se verifican de forma estática.
Eso no garantiza que el programa sea correcto: un índice fuera de rango, una división
entre cero o una condición mal planteada siguen siendo posibles.

## Errores, advertencias y fallos {#errores-advertencias-y-fallos}

- Una **advertencia** (*warning*) no impide generar el programa. Señala algo sospechoso,
  como una variable sin usar o una comparación que siempre es falsa.
- Un **error de compilación** impide terminar la construcción. No hay ejecutable nuevo
  (o el anterior no se actualiza) y el proceso se detiene.
- Un **error durante la ejecución** (*runtime error*) ocurre cuando el programa ya está
  funcionando: un archivo que no existe, un índice fuera de rango, una división entre
  cero o un `panic`.
- Un **error lógico** es el más difícil: el programa compila, no falla, pero hace algo
  distinto de lo que pretendías. Por ejemplo, redondear cuando querías truncar.

Un programa puede compilar correctamente y aun así no hacer lo que esperas. El compilador
demuestra que se cumplen ciertas reglas, no que tu intención sea correcta.

## Las herramientas de Rust {#las-herramientas-de-rust}

| Herramienta | Responsabilidad |
|---|---|
| `rustup` | Instala, actualiza y selecciona cadenas de herramientas (`toolchains`), componentes como `rust-docs` y objetivos de compilación. También decide qué `rustc` y qué `cargo` usas. |
| `rustc` | Es el compilador de Rust. Comprueba el código, genera código objeto y lo enlaza con el arranque y las bibliotecas necesarias. |
| `cargo` | Es el gestor de paquetes y el sistema de construcción. Lee `Cargo.toml`, resuelve dependencias, invoca a `rustc` con los argumentos adecuados y organiza los artefactos en `target/`. |

Puedes comprobar qué tienes instalado con `rustup show`, `rustc --version` y
`cargo --version`.

### Comandos prácticos {#comandos-practicos}

| Comando | ¿Comprueba? | ¿Genera artefactos? | ¿Ejecuta? |
|---|---|---|---|
| `rustc main.rs` | Sí | Sí: `main` o `main.exe` | No |
| `cargo check` | Sí | Metadatos en `target/`, pero no el ejecutable final | No |
| `cargo build` | Sí | Sí: `target/debug/<nombre>` | No |
| `cargo run` | Sí | Sí, si hace falta | Sí |
| `cargo build --release` | Sí | Sí, optimizado: `target/release/<nombre>` | No |
| `cargo test` | Sí | Sí: un ejecutable de pruebas | Sí: ejecuta las pruebas |
| `rustc --explain E0308` | No compila nada | No | No: muestra la explicación oficial del código de error |

`cargo check` es útil mientras escribes porque evita el enlazado y suele ser más rápido
que `cargo build`. `cargo run` compila si el código cambió y después ejecuta. `cargo test`
compila el arnés de pruebas y lo ejecuta; no es lo mismo que `cargo check`.

### Ejecutar el archivo generado {#ejecutar-archivo-generado}

En Linux o macOS, si `rustc main.rs` generó `main` en el directorio actual:

```console
$ ./main
```

En Windows, el archivo suele llamarse `main.exe` y se ejecuta con:

```console
> .\main.exe
```

Con Cargo, la ruta depende del perfil y del sistema operativo:

```console
# Linux o macOS
$ ./target/debug/hello_cargo

# Windows (PowerShell o cmd)
> .\target\debug\hello_cargo.exe
```

El comando `cargo run` evita tener que recordar esa ruta y funciona igual en los tres
sistemas. El capítulo 1 desarrolla estos comandos con el proyecto `hello_cargo`.

## Consultar la explicación de un error {#consultar-explicacion-de-error}

Cada error del compilador tiene un identificador, como `E0308`. Puedes ver la explicación
oficial, en inglés, con:

```console
$ rustc --explain E0308
```

El comando no compila tu programa: muestra la documentación del error y suele incluir ejemplos. Es útil después de entender el mensaje concreto de tu archivo. La guía
[Cómo leer los errores del compilador](acerca-de-esta-edicion.html#diagnosticos-rust)
explica la anatomía de un diagnóstico y recoge varios errores habituales.

## Qué llevarte de esta página {#que-llevarte-de-esta-pagina}

- El código fuente no es el programa: hay una traducción y un enlazado de por medio.
- Compilar y ejecutar son momentos distintos; los errores también se reparten entre ambos.
- Rust detecta muchos errores antes de ejecutar, pero no todos.
- Python y JavaScript también tienen pasos de compilación (bytecode, JIT); no son
  «intérpretes puros».
- Cargo, `rustc` y `rustup` tienen responsabilidades distintas.
- Leer un diagnóstico es seguir una pista, no obedecer la primera sugerencia.

Puedes continuar con [la compilación y ejecución de tu primer programa](ch01-02-hello-world.html#compilation-and-execution),
[los comandos de Cargo](ch01-03-hello-cargo.html#building-and-running-a-cargo-project)
o el [glosario de la edición](appendix-08-glosario.html#glosario-edicion-espanola).
