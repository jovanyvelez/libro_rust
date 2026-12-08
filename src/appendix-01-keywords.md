## Apéndice A: Palabras clave {#appendix-a-keywords}

Las siguientes listas contienen palabras clave reservadas para uso actual o
futuro del lenguaje Rust. Por ello, no pueden usarse como identificadores (salvo
como identificadores crudos, como explicamos en la sección [«Identificadores
crudos»][raw-identifiers]<!-- ignore -->). Los _identificadores_ son nombres de
funciones, variables, parámetros, campos de estructuras, módulos, crates,
constantes, macros, valores estáticos, atributos, tipos, traits o tiempos de
vida.

[raw-identifiers]: #raw-identifiers

### Palabras clave en uso {#keywords-currently-in-use}

La siguiente es una lista de las palabras clave actualmente en uso, con una
descripción de su funcionalidad.

- **`as`**: Realiza conversiones entre tipos primitivos, desambigua el trait
  concreto que contiene un elemento o cambia el nombre de elementos en las
  sentencias `use`.
- **`async`**: Devuelve un `Future` en lugar de bloquear el hilo actual.
- **`await`**: Suspende la ejecución hasta que el resultado de un `Future` esté
  listo.
- **`break`**: Sale de un bucle inmediatamente.
- **`const`**: Define elementos constantes o punteros crudos constantes.
- **`continue`**: Continúa con la siguiente iteración del bucle.
- **`crate`**: En una ruta de módulo, se refiere a la raíz del crate.
- **`dyn`**: Despacho dinámico a un objeto trait.
- **`else`**: Rama alternativa para las construcciones de control `if` e
  `if let`.
- **`enum`**: Define una enumeración.
- **`extern`**: Enlaza una función o variable externa.
- **`false`**: Literal booleano falso.
- **`fn`**: Define una función o el tipo de puntero a función.
- **`for`**: Recorre los elementos de un iterador, implementa un trait o
  especifica un tiempo de vida de rango superior.
- **`if`**: Ramifica según el resultado de una expresión condicional.
- **`impl`**: Implementa funcionalidad inherente o de un trait.
- **`in`**: Parte de la sintaxis del bucle `for`.
- **`let`**: Vincula una variable.
- **`loop`**: Repite un bucle incondicionalmente.
- **`match`**: Hace coincidir un valor con patrones.
- **`mod`**: Define un módulo.
- **`move`**: Hace que una clausura tome la propiedad de todas sus capturas.
- **`mut`**: Indica mutabilidad en referencias, punteros crudos o enlaces de
  patrones.
- **`pub`**: Indica visibilidad pública en campos de estructuras, bloques `impl`
  o módulos.
- **`ref`**: Vincula por referencia.
- **`return`**: Regresa de una función.
- **`Self`**: Alias del tipo que estamos definiendo o implementando.
- **`self`**: Receptor del método o módulo actual.
- **`static`**: Variable global o tiempo de vida que dura toda la ejecución del
  programa.
- **`struct`**: Define una estructura.
- **`super`**: Módulo padre del módulo actual.
- **`trait`**: Define un trait.
- **`true`**: Literal booleano verdadero.
- **`type`**: Define un alias de tipo o un tipo asociado.
- **`union`**: Define una [unión][union]<!-- ignore -->; es una palabra clave
  solo cuando se usa en una declaración de unión.
- **`unsafe`**: Indica código, funciones, traits o implementaciones `unsafe`.
- **`use`**: Trae símbolos al ámbito.
- **`where`**: Indica cláusulas que restringen un tipo.
- **`while`**: Repite un bucle condicionalmente según el resultado de una
  expresión.

[union]: ../reference/items/unions.html

### Palabras clave reservadas para uso futuro {#keywords-reserved-for-future-use}

Las siguientes palabras clave todavía no tienen ninguna funcionalidad, pero Rust
las reserva para un posible uso futuro:

- `abstract`
- `become`
- `box`
- `do`
- `final`
- `gen`
- `macro`
- `override`
- `priv`
- `try`
- `typeof`
- `unsized`
- `virtual`
- `yield`

### Identificadores crudos {#raw-identifiers}

Los _identificadores crudos_ (*raw identifiers*) son la sintaxis que te permite
usar palabras clave donde normalmente no estarían permitidas. Se usa un
identificador crudo anteponiendo `r#` a una palabra clave.

Por ejemplo, `match` es una palabra clave. Si intentas compilar la siguiente
función que usa `match` como nombre:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore,does_not_compile
fn match(needle: &str, haystack: &str) -> bool {
    haystack.contains(needle)
}
```

obtendrás este error:

```text
error: expected identifier, found keyword `match`
 --> src/main.rs:4:4
  |
4 | fn match(needle: &str, haystack: &str) -> bool {
  |    ^^^^^ expected identifier, found keyword
```

El error muestra que no puedes usar la palabra clave `match` como identificador
de función. Para usar `match` como nombre de función, necesitas usar la sintaxis
de identificador crudo, así:

<span class="filename">Archivo: src/main.rs</span>

```rust
fn r#match(needle: &str, haystack: &str) -> bool {
    haystack.contains(needle)
}

fn main() {
    assert!(r#match("foo", "foobar"));
}
```

Este código compilará sin errores. Observa el prefijo `r#` en el nombre de la
función tanto en su definición como donde se llama a la función en `main`.

Los identificadores crudos te permiten usar cualquier palabra que elijas como
identificador, incluso si esa palabra resulta ser una palabra clave reservada.
Esto nos da más libertad para elegir nombres de identificadores y también nos
permite integrarnos con programas escritos en un lenguaje donde esas palabras no
son palabras clave. Además, los identificadores crudos te permiten usar
bibliotecas escritas en una edición de Rust distinta de la que usa tu crate. Por
ejemplo, `try` no es una palabra clave en la edición 2015, pero sí en las
ediciones 2018, 2021 y 2024. Si dependes de una biblioteca escrita con la edición
2015 que tiene una función `try`, necesitarás usar la sintaxis de identificador
crudo, `r#try` en este caso, para llamar a esa función desde tu código en
ediciones posteriores. Consulta el [apéndice E][appendix-e]<!-- ignore --> para
obtener más información sobre las ediciones.

[appendix-e]: appendix-05-editions.html
