<!-- Old headings. Do not remove or links may break. -->

<a id="defining-modules-to-control-scope-and-privacy"></a>

## Controlar el ámbito y la privacidad con módulos {#control-scope-and-privacy-with-modules}

En esta sección, hablaremos de los módulos y de otras partes del sistema de
módulos, concretamente de las _rutas_, que te permiten nombrar elementos; de la
palabra clave `use`, que trae una ruta al ámbito; y de la palabra clave `pub`,
que hace públicos los elementos. También hablaremos de la palabra clave `as`, de
los paquetes externos y del operador glob.

### Hoja de referencia rápida de los módulos {#modules-cheat-sheet}

Antes de entrar en los detalles de los módulos y las rutas, aquí ofrecemos una
referencia rápida sobre cómo funcionan en el compilador los módulos, las rutas y
las palabras clave `use` y `pub`, y sobre cómo la mayoría de los desarrolladores
organizan su código. A lo largo de este capítulo veremos ejemplos de cada una de
estas reglas, pero este es un buen lugar al que recurrir para recordar cómo
funcionan los módulos.

- **Empieza por la raíz del crate**: al compilar un crate, el compilador busca
  primero el código que va a compilar en el archivo raíz del crate (normalmente
  _src/lib.rs_ para un crate de biblioteca y _src/main.rs_ para un crate
  binario).
- **Declarar módulos**: en el archivo raíz del crate puedes declarar módulos
  nuevos; supongamos que declaras un módulo `garden` con `mod garden;`. El
  compilador buscará el código del módulo en estos lugares:
  - Dentro del propio archivo, entre las llaves que sustituyen al punto y coma
    que sigue a `mod garden`
  - En el archivo _src/garden.rs_
  - En el archivo _src/garden/mod.rs_
- **Declarar submódulos**: en cualquier archivo que no sea la raíz del crate
  puedes declarar submódulos. Por ejemplo, podrías declarar `mod vegetables;`
  en _src/garden.rs_. El compilador buscará el código del submódulo en el
  directorio que lleva el nombre del módulo padre, en estos lugares:
  - Dentro del propio archivo, directamente después de `mod vegetables`, entre
    llaves en lugar del punto y coma
  - En el archivo _src/garden/vegetables.rs_
  - En el archivo _src/garden/vegetables/mod.rs_
- **Rutas al código de los módulos**: una vez que un módulo forma parte de tu
  crate, puedes referirte al código de ese módulo desde cualquier otro lugar
  del mismo crate, siempre que las reglas de privacidad lo permitan, usando la
  ruta al código. Por ejemplo, un tipo `Asparagus` del módulo de verduras del
  jardín se encontraría en `crate::garden::vegetables::Asparagus`.
- **Privado frente a público**: de forma predeterminada, el código de un módulo
  es privado respecto a sus módulos padres. Para hacer público un módulo,
  decláralo con `pub mod` en lugar de `mod`. Para que los elementos de un
  módulo público también sean públicos, usa `pub` antes de sus declaraciones.
- **La palabra clave `use`**: dentro de un ámbito, la palabra clave `use` crea
  atajos a elementos para reducir la repetición de rutas largas. En cualquier
  ámbito desde el que puedas hacer referencia a
  `crate::garden::vegetables::Asparagus`, puedes crear un atajo con
  `use crate::garden::vegetables::Asparagus;` y, a partir de entonces, solo
  tendrás que escribir `Asparagus` para usar ese tipo en el ámbito.

Aquí creamos un crate binario llamado `backyard` que ilustra estas reglas. El
directorio del crate, que también se llama _backyard_, contiene estos archivos y
directorios:

```text
backyard
├── Cargo.lock
├── Cargo.toml
└── src
    ├── garden
    │   └── vegetables.rs
    ├── garden.rs
    └── main.rs
```

En este caso, el archivo raíz del crate es _src/main.rs_ y contiene:

<Listing file-name="src/main.rs">

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/main.rs}}
```

</Listing>

La línea `pub mod garden;` indica al compilador que incluya el código que
encuentra en _src/garden.rs_, que es:

<Listing file-name="src/garden.rs">

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/garden.rs}}
```

</Listing>

Aquí, `pub mod vegetables;` significa que también se incluye el código de
_src/garden/vegetables.rs_. Ese código es:

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/garden/vegetables.rs}}
```

¡Ahora entremos en los detalles de estas reglas y veámoslas en acción!

### Agrupar código relacionado en módulos {#grouping-related-code-in-modules}

Los _módulos_ nos permiten organizar el código dentro de un crate para que sea
legible y fácil de reutilizar. Los módulos también nos permiten controlar la
_privacidad_ de los elementos, ya que, de forma predeterminada, el código de un
módulo es privado. Los elementos privados son detalles internos de
implementación que no están disponibles para su uso externo. Podemos optar por
hacer públicos los módulos y los elementos que contienen, lo que los expone para
que el código externo pueda usarlos y depender de ellos.

Como ejemplo, escribamos un crate de biblioteca que proporcione la funcionalidad
de un restaurante. Definiremos las firmas de las funciones, pero dejaremos
sus cuerpos vacíos para centrarnos en la organización del código en lugar de en
la implementación de un restaurante.

En el sector de la restauración, algunas partes de un restaurante se denominan
*front of house* (sala) y otras *back of house* (zona interna). La _sala_ es
donde están los clientes: los anfitriones los acomodan, el personal de sala toma
los pedidos y gestiona los pagos, y quienes atienden la barra preparan las
bebidas. La _zona interna_ es donde los chefs y cocineros trabajan en la
cocina, los lavaplatos limpian la vajilla y los gerentes realizan tareas
administrativas.

Para estructurar nuestro crate de esta manera, podemos organizar sus funciones
en módulos anidados. Crea una nueva biblioteca llamada `restaurant` ejecutando
`cargo new restaurant --lib`. Después, introduce el código del listado 7-1 en
_src/lib.rs_ para definir algunos módulos y firmas de funciones; este código
es la sección de sala.

<Listing number="7-1" file-name="src/lib.rs" caption="Un módulo `front_of_house` que contiene otros módulos, los cuales contienen funciones">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-01/src/lib.rs}}
```

</Listing>

Definimos un módulo con la palabra clave `mod`, seguida del nombre del módulo
(en este caso, `front_of_house`). El cuerpo del módulo va a continuación entre
llaves. Dentro de los módulos podemos colocar otros módulos, como en este caso
con los módulos `hosting` y `serving`. Los módulos también pueden contener
definiciones de otros elementos, como estructuras, enumeraciones, constantes,
traits y, como en el listado 7-1, funciones.

Al usar módulos, podemos agrupar definiciones relacionadas y dejar claro por qué
están relacionadas. Quienes usan este código pueden navegar por él basándose en
los grupos en lugar de tener que leer todas las definiciones, lo que facilita
encontrar las definiciones que les interesan. Quienes añadan nueva funcionalidad
a este código sabrán dónde colocar el código para mantener el programa
organizado.

Antes mencionamos que _src/main.rs_ y _src/lib.rs_ son lo que se denomina la
_raíz del crate_. Su nombre se debe a que el contenido de cualquiera de estos
dos archivos forma un módulo llamado `crate` en la raíz de la estructura de
módulos del crate, conocida como el _árbol de módulos_.

El listado 7-2 muestra el árbol de módulos de la estructura del listado 7-1.

<Listing number="7-2" caption="El árbol de módulos del código del listado 7-1">

```text
crate
 └── front_of_house
     ├── hosting
     │   ├── add_to_waitlist
     │   └── seat_at_table
     └── serving
         ├── take_order
         ├── serve_order
         └── take_payment
```

</Listing>

Este árbol muestra cómo algunos módulos se anidan dentro de otros; por ejemplo,
`hosting` se anida dentro de `front_of_house`. El árbol también muestra que
algunos módulos son _hermanos_, es decir, están definidos en el mismo módulo;
`hosting` y `serving` son hermanos definidos dentro de `front_of_house`. Si el
módulo A está contenido dentro del módulo B, decimos que el módulo A es el
_hijo_ del módulo B y que el módulo B es el _padre_ del módulo A. Observa que
todo el árbol de módulos tiene su raíz en el módulo implícito llamado `crate`.

Es posible que el árbol de módulos te recuerde al árbol de directorios del
sistema de archivos de tu computadora; ¡es una comparación muy acertada! Al
igual que los directorios de un sistema de archivos, usas módulos para organizar
tu código. Y, al igual que los archivos de un directorio, necesitamos una forma
de encontrar nuestros módulos.
