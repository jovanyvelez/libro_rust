## Apéndice B: Operadores y símbolos {#appendix-b-operators-and-symbols}

Este apéndice contiene un glosario de la sintaxis de Rust, incluidos los
operadores y otros símbolos que aparecen por sí solos o en el contexto de rutas,
genéricos, restricciones de trait, macros, atributos, comentarios, tuplas y
corchetes.

### Operadores {#operators}

La tabla B-1 contiene los operadores de Rust, un ejemplo de cómo aparecería el
operador en contexto, una explicación breve y si el operador es sobrecargable. Si
un operador es sobrecargable, se indica el trait correspondiente que debe usarse
para sobrecargarlo.

<span class="caption">Tabla B-1: Operadores</span>

| Operador                  | Ejemplo                                                 | Explicación                                                           | ¿Sobrecargable? |
| ------------------------- | ------------------------------------------------------- | --------------------------------------------------------------------- | --------------- |
| `!`                       | `ident!(...)`, `ident!{...}`, `ident![...]`             | Expansión de macro                                                    |                 |
| `!`                       | `!expr`                                                 | Complemento bit a bit o lógico                                        | `Not`           |
| `!=`                      | `expr != expr`                                          | Comparación de desigualdad                                            | `PartialEq`     |
| `%`                       | `expr % expr`                                           | Resto aritmético                                                      | `Rem`           |
| `%=`                      | `var %= expr`                                           | Resto aritmético y asignación                                         | `RemAssign`     |
| `&`                       | `&expr`, `&mut expr`                                    | Préstamo                                                              |                 |
| `&`                       | `&type`, `&mut type`, `&'a type`, `&'a mut type`        | Tipo de puntero prestado                                              |                 |
| `&`                       | `expr & expr`                                           | AND bit a bit                                                        | `BitAnd`        |
| `&=`                      | `var &= expr`                                           | AND bit a bit y asignación                                           | `BitAndAssign`  |
| `&&`                      | `expr && expr`                                          | AND lógico con cortocircuito                                          |                 |
| `*`                       | `expr * expr`                                           | Multiplicación aritmética                                            | `Mul`           |
| `*=`                      | `var *= expr`                                           | Multiplicación aritmética y asignación                               | `MulAssign`     |
| `*`                       | `*expr`                                                 | Desreferenciación                                                    | `Deref`         |
| `*`                       | `*const type`, `*mut type`                              | Puntero crudo                                                        |                 |
| `+`                       | `trait + trait`, `'a + trait`                           | Restricción de tipo compuesto                                        |                 |
| `+`                       | `expr + expr`                                           | Suma aritmética                                                      | `Add`           |
| `+=`                      | `var += expr`                                           | Suma aritmética y asignación                                         | `AddAssign`     |
| `,`                       | `expr, expr`                                            | Separador de argumentos y elementos                                  |                 |
| `-`                       | `- expr`                                                | Negación aritmética                                                  | `Neg`           |
| `-`                       | `expr - expr`                                           | Resta aritmética                                                     | `Sub`           |
| `-=`                      | `var -= expr`                                           | Resta aritmética y asignación                                        | `SubAssign`     |
| `->`                      | `fn(...) -> type`, <code>&vert;...&vert; -> type</code> | Tipo de retorno de función y clausura                                |                 |
| `.`                       | `expr.ident`                                            | Acceso a campo                                                       |                 |
| `.`                       | `expr.ident(expr, ...)`                                 | Llamada a método                                                     |                 |
| `.`                       | `expr.0`, `expr.1`, etc.                                | Indexación de tuplas                                                 |                 |
| `..`                      | `..`, `expr..`, `..expr`, `expr..expr`                  | Literal de rango exclusivo por la derecha                            | `PartialOrd`    |
| `..=`                     | `..=expr`, `expr..=expr`                                | Literal de rango inclusivo por la derecha                            | `PartialOrd`    |
| `..`                      | `..expr`                                                | Sintaxis de actualización de un literal de estructura                |                 |
| `..`                      | `variant(x, ..)`, `struct_type { x, .. }`               | Enlace de patrón «y el resto»                                        |                 |
| `...`                     | `expr...expr`                                           | (Obsoleto; usa `..=` en su lugar) En un patrón: patrón de rango inclusivo |             |
| `/`                       | `expr / expr`                                           | División aritmética                                                  | `Div`           |
| `/=`                      | `var /= expr`                                           | División aritmética y asignación                                     | `DivAssign`     |
| `:`                       | `pat: type`, `ident: type`                              | Restricciones                                                        |                 |
| `:`                       | `ident: expr`                                           | Inicializador de campo de estructura                                |                 |
| `:`                       | `'a: loop {...}`                                        | Etiqueta de bucle                                                    |                 |
| `;`                       | `expr;`                                                 | Terminador de sentencias y elementos                                 |                 |
| `;`                       | `[...; len]`                                            | Parte de la sintaxis de arrays de tamaño fijo                        |                 |
| `<<`                      | `expr << expr`                                          | Desplazamiento a la izquierda                                        | `Shl`           |
| `<<=`                     | `var <<= expr`                                          | Desplazamiento a la izquierda y asignación                          | `ShlAssign`     |
| `<`                       | `expr < expr`                                           | Comparación menor que                                                | `PartialOrd`    |
| `<=`                      | `expr <= expr`                                          | Comparación menor o igual que                                        | `PartialOrd`    |
| `=`                       | `var = expr`, `ident = type`                            | Asignación/equivalencia                                              |                 |
| `==`                      | `expr == expr`                                          | Comparación de igualdad                                              | `PartialEq`     |
| `=>`                      | `pat => expr`                                           | Parte de la sintaxis de una rama de `match`                          |                 |
| `>`                       | `expr > expr`                                           | Comparación mayor que                                                | `PartialOrd`    |
| `>=`                      | `expr >= expr`                                          | Comparación mayor o igual que                                        | `PartialOrd`    |
| `>>`                      | `expr >> expr`                                          | Desplazamiento a la derecha                                          | `Shr`           |
| `>>=`                     | `var >>= expr`                                          | Desplazamiento a la derecha y asignación                            | `ShrAssign`     |
| `@`                       | `ident @ pat`                                           | Enlace de patrón                                                     |                 |
| `^`                       | `expr ^ expr`                                           | OR exclusivo bit a bit                                               | `BitXor`        |
| `^=`                      | `var ^= expr`                                           | OR exclusivo bit a bit y asignación                                  | `BitXorAssign`  |
| <code>&vert;</code>       | <code>pat &vert; pat</code>                             | Alternativas de patrón                                               |                 |
| <code>&vert;</code>       | <code>expr &vert; expr</code>                           | OR bit a bit                                                         | `BitOr`         |
| <code>&vert;=</code>      | <code>var &vert;= expr</code>                           | OR bit a bit y asignación                                            | `BitOrAssign`   |
| <code>&vert;&vert;</code> | <code>expr &vert;&vert; expr</code>                     | OR lógico con cortocircuito                                           |                 |
| `?`                       | `expr?`                                                 | Propagación de errores                                               |                 |

### Símbolos que no son operadores {#non-operator-symbols}

Las siguientes tablas contienen todos los símbolos que no funcionan como
operadores; es decir, que no se comportan como una llamada a función o método.

La tabla B-2 muestra símbolos que aparecen por sí solos y son válidos en
diversos lugares.

<span class="caption">Tabla B-2: Sintaxis independiente</span>

| Símbolo                                                                | Explicación                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `'ident`                                                               | Tiempo de vida con nombre o etiqueta de bucle                          |
| Dígitos seguidos inmediatamente de `u8`, `i32`, `f64`, `usize`, etc.   | Literal numérico de un tipo específico                                 |
| `"..."`                                                                | Literal de cadena                                                     |
| `r"..."`, `r#"..."#`, `r##"..."##`, etc.                               | Literal de cadena crudo; los caracteres de escape no se procesan        |
| `b"..."`                                                               | Literal de cadena de bytes; construye un array de bytes en vez de una cadena |
| `br"..."`, `br#"..."#`, `br##"..."##`, etc.                            | Literal de cadena de bytes crudo; combinación de cadena cruda y de bytes |
| `'...'`                                                                | Literal de carácter                                                   |
| `b'...'`                                                               | Literal de byte ASCII                                                 |
| <code>&vert;...&vert; expr</code>                                      | Clausura                                                              |
| `!`                                                                    | Tipo inferior siempre vacío para funciones divergentes                 |
| `_`                                                                    | Enlace de patrón «ignorado»; también se usa para hacer legibles los literales enteros |

La tabla B-3 muestra símbolos que aparecen en el contexto de una ruta a través
de la jerarquía de módulos hasta un elemento.

<span class="caption">Tabla B-3: Sintaxis relacionada con rutas</span>

| Símbolo                                 | Explicación                                                                                                  |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `ident::ident`                          | Ruta de espacio de nombres                                                                                   |
| `::path`                                | Ruta relativa a la raíz del crate (es decir, una ruta explícitamente absoluta)                               |
| `self::path`                            | Ruta relativa al módulo actual (es decir, una ruta explícitamente relativa)                                  |
| `super::path`                           | Ruta relativa al padre del módulo actual                                                                     |
| `type::ident`, `<type as trait>::ident` | Constantes, funciones y tipos asociados                                                                      |
| `<type>::...`                           | Elemento asociado de un tipo que no se puede nombrar directamente (por ejemplo, `<&T>::...`, `<[T]>::...`, etc.) |
| `trait::method(...)`                    | Desambiguar una llamada a método nombrando el trait que lo define                                            |
| `type::method(...)`                     | Desambiguar una llamada a método nombrando el tipo para el que se define                                     |
| `<type as trait>::method(...)`          | Desambiguar una llamada a método nombrando el trait y el tipo                                                 |

La tabla B-4 muestra símbolos que aparecen en el contexto del uso de parámetros
de tipo genéricos.

<span class="caption">Tabla B-4: Genéricos</span>

| Símbolo                        | Explicación                                                                                                                                         |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `path<...>`                    | Especifica parámetros de un tipo genérico en un tipo (por ejemplo, `Vec<u8>`)                                                                       |
| `path::<...>`, `method::<...>` | Especifica parámetros de un tipo, función o método genérico en una expresión; a menudo se le llama _turbofish_ (por ejemplo, `"42".parse::<i32>()`) |
| `fn ident<...> ...`            | Define una función genérica                                                                                                                         |
| `struct ident<...> ...`        | Define una estructura genérica                                                                                                                      |
| `enum ident<...> ...`          | Define una enumeración genérica                                                                                                                     |
| `impl<...> ...`                | Define una implementación genérica                                                                                                                  |
| `for<...> type`                | Restricciones de tiempo de vida de rango superior                                                                                                   |
| `type<ident=type>`             | Un tipo genérico en el que uno o más tipos asociados tienen asignaciones concretas (por ejemplo, `Iterator<Item=T>`)                                |

La tabla B-5 muestra símbolos que aparecen en el contexto de restringir
parámetros de tipo genéricos con restricciones de trait.

<span class="caption">Tabla B-5: Restricciones de trait</span>

| Símbolo                       | Explicación                                                                                                                                |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `T: U`                        | El parámetro genérico `T` se restringe a tipos que implementan `U`                                                                         |
| `T: 'a`                       | El tipo genérico `T` debe vivir más que el tiempo de vida `'a` (es decir, el tipo no puede contener transitivamente referencias con tiempos de vida más cortos que `'a`) |
| `T: 'static`                  | El tipo genérico `T` no contiene referencias prestadas distintas de las `'static`                                                          |
| `'b: 'a`                      | El tiempo de vida genérico `'b` debe vivir más que el tiempo de vida `'a`                                                                  |
| `T: ?Sized`                   | Permite que el parámetro de tipo genérico sea un tipo de tamaño dinámico                                                                   |
| `'a + trait`, `trait + trait` | Restricción de tipo compuesto                                                                                                              |

La tabla B-6 muestra símbolos que aparecen en el contexto de llamar o definir
macros y especificar atributos en un elemento.

<span class="caption">Tabla B-6: Macros y atributos</span>

| Símbolo                                     | Explicación         |
| ------------------------------------------- | ------------------- |
| `#[meta]`                                   | Atributo externo    |
| `#![meta]`                                  | Atributo interno    |
| `$ident`                                    | Sustitución de macro |
| `$ident:kind`                               | Metavariable de macro |
| `$(...)...`                                 | Repetición de macro |
| `ident!(...)`, `ident!{...}`, `ident![...]` | Invocación de macro |

La tabla B-7 muestra los símbolos que crean comentarios.

<span class="caption">Tabla B-7: Comentarios</span>

| Símbolo     | Explicación                 |
| ----------- | --------------------------- |
| `//`        | Comentario de línea         |
| `//!`       | Comentario de documentación de línea interno |
| `///`       | Comentario de documentación de línea externo |
| `/*...*/`   | Comentario de bloque        |
| `/*!...*/`  | Comentario de documentación de bloque interno |
| `/**...*/`  | Comentario de documentación de bloque externo |

La tabla B-8 muestra los contextos en los que se usan paréntesis.

<span class="caption">Tabla B-8: Paréntesis</span>

| Símbolo                  | Explicación                                                                                 |
| ------------------------ | ------------------------------------------------------------------------------------------- |
| `()`                     | Tupla vacía (también llamada unit), tanto literal como tipo                                 |
| `(expr)`                 | Expresión entre paréntesis                                                                  |
| `(expr,)`                | Expresión de tupla de un solo elemento                                                      |
| `(type,)`                | Tipo de tupla de un solo elemento                                                           |
| `(expr, ...)`            | Expresión de tupla                                                                          |
| `(type, ...)`            | Tipo de tupla                                                                               |
| `expr(expr, ...)`        | Expresión de llamada a función; también se usa para inicializar `struct`s de tupla y variantes de `enum` de tupla |

La tabla B-9 muestra los contextos en los que se usan llaves.

<span class="caption">Tabla B-9: Llaves</span>

| Contexto     | Explicación        |
| ------------ | ------------------ |
| `{...}`      | Expresión de bloque |
| `Type {...}` | Literal de estructura |

La tabla B-10 muestra los contextos en los que se usan corchetes.

<span class="caption">Tabla B-10: Corchetes</span>

| Contexto                                           | Explicación                                                                                                                   |
| -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `[...]`                                            | Literal de array                                                                                                              |
| `[expr; len]`                                      | Literal de array que contiene `len` copias de `expr`                                                                          |
| `[type; len]`                                      | Tipo de array que contiene `len` instancias de `type`                                                                         |
| `expr[expr]`                                       | Indexación de colecciones; sobrecargable (`Index`, `IndexMut`)                                                                |
| `expr[..]`, `expr[a..]`, `expr[..b]`, `expr[a..b]` | Indexación de colecciones que simula el slicing de colecciones, usando `Range`, `RangeFrom`, `RangeTo` o `RangeFull` como «índice» |
