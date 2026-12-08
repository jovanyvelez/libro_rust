## Organización de las pruebas {#test-organization}

Como se mencionó al principio del capítulo, las pruebas son una disciplina
compleja, y distintas personas usan terminología y organización distintas. La
comunidad de Rust piensa en las pruebas en términos de dos categorías
principales: pruebas unitarias y pruebas de integración. Las _pruebas unitarias_
son pequeñas y más específicas, prueban un módulo de forma aislada cada vez y
pueden probar interfaces privadas. Las _pruebas de integración_ son
completamente externas a tu biblioteca y usan tu código de la misma manera que
lo haría cualquier otro código externo, usando solo la interfaz pública y
potencialmente ejercitando varios módulos por prueba.

Escribir ambos tipos de pruebas es importante para asegurar que las piezas de tu
biblioteca hacen lo que esperas, por separado y en conjunto.

### Pruebas unitarias {#unit-tests}

El propósito de las pruebas unitarias es probar cada unidad de código de forma
aislada del resto del código para localizar rápidamente dónde el código funciona
como se espera y dónde no. Colocarás las pruebas unitarias en el
directorio _src_, en cada archivo con el código que prueban. La convención es
crear un módulo llamado `tests` en cada archivo para contener las funciones de
prueba y anotar el módulo con `cfg(test)`.

#### El módulo `tests` y `#[cfg(test)]` {#the-tests-module-and-cfgtest}

La anotación `#[cfg(test)]` en el módulo `tests` indica a Rust que compile y
ejecute el código de prueba solo cuando ejecutes `cargo test`, no cuando
ejecutes `cargo build`. Esto ahorra tiempo de compilación cuando solo quieres
compilar la biblioteca y ahorra espacio en el artefacto compilado resultante,
porque las pruebas no se incluyen. Verás que, como las pruebas de integración
van en un directorio distinto, no necesitan la anotación `#[cfg(test)]`. Sin
embargo, como las pruebas unitarias van en los mismos archivos que el código,
usarás `#[cfg(test)]` para especificar que no deben incluirse en el resultado
compilado.

Recuerda que, cuando generamos el nuevo proyecto `adder` en la primera sección
de este capítulo, Cargo generó este código por nosotros:

<span class="filename">Archivo: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-01/src/lib.rs}}
```

En el módulo `tests` generado automáticamente, el atributo `cfg` significa
_configuration_ («configuración») e indica a Rust que el elemento siguiente solo
debe incluirse si se da una determinada opción de configuración. En este caso,
la opción de configuración es `test`, que Rust proporciona para compilar y
ejecutar pruebas. Al usar el atributo `cfg`, Cargo compila nuestro código de
prueba solo si ejecutamos activamente las pruebas con `cargo test`. Esto incluye
cualquier función auxiliar que pueda haber dentro de este módulo, además de las
funciones anotadas con `#[test]`.

<!-- Old headings. Do not remove or links may break. -->

<a id="testing-private-functions"></a>

#### Pruebas de funciones privadas {#private-function-tests}

Existe un debate dentro de la comunidad de pruebas sobre si las funciones
privadas deben probarse directamente, y otros lenguajes dificultan o hacen
imposible probar funciones privadas. Independientemente de la ideología de
pruebas que sigas, las reglas de privacidad de Rust sí te permiten probar
funciones privadas. Considera el código del listado 11-12, con la función
privada `internal_adder`.

<Listing number="11-12" file-name="src/lib.rs" caption="Probar una función privada">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-12/src/lib.rs}}
```

</Listing>

Ten en cuenta que la función `internal_adder` no está marcada como `pub`. Las
pruebas son solo código Rust, y el módulo `tests` es solo otro módulo. Como
analizamos en [«Rutas para hacer referencia a un elemento en el árbol de
módulos»][paths]<!-- ignore -->, los elementos de los módulos hijos pueden usar
los elementos de sus módulos antecesores. En esta prueba, traemos todos los
elementos que pertenecen al padre del módulo `tests` al ámbito con
`use super::*`, y entonces la prueba puede llamar a `internal_adder`. Si no
crees que deban probarse las funciones privadas, no hay nada en Rust que te
obligue a hacerlo.

### Pruebas de integración {#integration-tests}

En Rust, las pruebas de integración son completamente externas a tu biblioteca.
Usan tu biblioteca de la misma manera que lo haría cualquier otro código, lo que
significa que solo pueden llamar a funciones que forman parte de la API pública
de tu biblioteca. Su propósito es probar si muchas partes de tu biblioteca
funcionan juntas correctamente. Las unidades de código que funcionan
correctamente por sí solas podrían tener problemas al integrarse, así que la
cobertura de pruebas del código integrado también es importante. Para crear
pruebas de integración, primero necesitas un directorio _tests_.

#### El directorio _tests_ {#the-tests-directory}

Creamos un directorio _tests_ en el nivel superior del directorio de nuestro
proyecto, junto a _src_. Cargo sabe buscar archivos de pruebas de integración en
este directorio. Después podemos crear tantos archivos de prueba como queramos,
y Cargo compilará cada uno de los archivos como un crate individual.

Creemos una prueba de integración. Con el código del listado 11-12 todavía en el
archivo _src/lib.rs_, crea un directorio _tests_ y un archivo nuevo llamado
_tests/integration_test.rs_. La estructura de tu directorio debería ser así:

```text
adder
├── Cargo.lock
├── Cargo.toml
├── src
│   └── lib.rs
└── tests
    └── integration_test.rs
```

Introduce el código del listado 11-13 en el archivo _tests/integration_test.rs_.

<Listing number="11-13" file-name="tests/integration_test.rs" caption="Una prueba de integración de una función del crate `adder`">

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-13/tests/integration_test.rs}}
```

</Listing>

Cada archivo del directorio _tests_ es un crate independiente, así que
necesitamos traer nuestra biblioteca al ámbito de cada crate de pruebas. Por ese
motivo, añadimos `use adder::add_two;` al principio del código, algo que no
necesitábamos en las pruebas unitarias.

No necesitamos anotar ningún código de _tests/integration_test.rs_ con
`#[cfg(test)]`. Cargo trata el directorio _tests_ de forma especial y compila
los archivos de este directorio solo cuando ejecutamos `cargo test`. Ejecuta
`cargo test` ahora:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-13/output.txt}}
```

Las tres secciones de la salida incluyen las pruebas unitarias, la prueba de
integración y las pruebas de documentación. Ten en cuenta que, si alguna prueba
de una sección falla, no se ejecutarán las secciones siguientes. Por ejemplo, si
falla una prueba unitaria, no habrá salida para las pruebas de integración ni de
documentación, porque esas pruebas solo se ejecutarán si pasan todas las pruebas
unitarias.

La primera sección, la de las pruebas unitarias, es la misma que hemos estado
viendo: una línea por cada prueba unitaria (una llamada `internal` que añadimos
en el listado 11-12) y después una línea de resumen para las pruebas unitarias.

La sección de pruebas de integración comienza con la línea `Running
tests/integration_test.rs`. Después hay una línea por cada función de prueba de
esa prueba de integración y una línea de resumen de los resultados de la prueba
de integración justo antes de que empiece la sección `Doc-tests adder`.

Cada archivo de prueba de integración tiene su propia sección, así que si
añadimos más archivos al directorio _tests_, habrá más secciones de pruebas de
integración.

Podemos seguir ejecutando una función de prueba de integración concreta
especificando el nombre de la función de prueba como argumento de `cargo test`.
Para ejecutar todas las pruebas de un archivo de prueba de integración concreto,
usa el argumento `--test` de `cargo test` seguido del nombre del archivo:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-05-single-integration/output.txt}}
```

Este comando ejecuta solo las pruebas del archivo _tests/integration_test.rs_.

#### Submódulos en las pruebas de integración {#submodules-in-integration-tests}

A medida que añadas más pruebas de integración, es posible que quieras crear más
archivos en el directorio _tests_ para organizarlas mejor; por ejemplo, puedes
agrupar las funciones de prueba por la funcionalidad que prueban. Como se
mencionó antes, cada archivo del directorio _tests_ se compila como un crate
independiente, lo cual es útil para crear ámbitos separados que imiten más
fielmente la forma en que los usuarios finales usarán tu crate. Sin embargo,
esto significa que los archivos del directorio _tests_ no comparten el mismo
comportamiento que los archivos de _src_, como aprendiste en el capítulo 7 sobre
cómo separar el código en módulos y archivos.

El comportamiento diferente de los archivos del directorio _tests_ se nota sobre
todo cuando tienes un conjunto de funciones auxiliares que quieres usar en
varios archivos de pruebas de integración y tratas de seguir los pasos de la
sección [«Separar módulos en
distintos archivos»][separating-modules-into-files]<!-- ignore --> del capítulo 7
para extraerlas a un módulo común. Por ejemplo, si creamos _tests/common.rs_ y
colocamos en él una función llamada `setup`, podemos añadir a `setup` algo de
código que queramos llamar desde varias funciones de prueba en varios archivos
de prueba:

<span class="filename">Archivo: tests/common.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-12-shared-test-code-problem/tests/common.rs}}
```

Cuando ejecutemos las pruebas de nuevo, veremos una nueva sección en la salida
de las pruebas para el archivo _common.rs_, aunque este archivo no contiene
ninguna función de prueba ni llamamos a la función `setup` desde ningún sitio:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-12-shared-test-code-problem/output.txt}}
```

Que `common` aparezca en los resultados de las pruebas con `running 0 tests`
mostrado para él no es lo que queríamos. Solo queríamos compartir algo de código
con los otros archivos de pruebas de integración. Para evitar que `common`
aparezca en la salida de las pruebas, en lugar de crear _tests/common.rs_,
crearemos _tests/common/mod.rs_. El directorio del proyecto ahora tiene este
aspecto:

```text
├── Cargo.lock
├── Cargo.toml
├── src
│   └── lib.rs
└── tests
    ├── common
    │   └── mod.rs
    └── integration_test.rs
```

Esta es la convención de nombres más antigua que Rust también entiende y que
mencionamos en [«Rutas de archivo alternativas»][alt-paths]<!-- ignore --> en el
capítulo 7. Nombrar el archivo de esta manera indica a Rust que no trate el
módulo `common` como un archivo de pruebas de integración. Cuando movemos el
código de la función `setup` a _tests/common/mod.rs_ y eliminamos el archivo
_tests/common.rs_, la sección ya no aparecerá en la salida de las pruebas. Los
archivos de los subdirectorios del directorio _tests_ no se compilan como crates
independientes ni tienen secciones en la salida de las pruebas.

Después de crear _tests/common/mod.rs_, podemos usarlo como módulo desde
cualquiera de los archivos de pruebas de integración. Aquí tienes un ejemplo de
llamada a la función `setup` desde la prueba `it_adds_two` en
_tests/integration_test.rs_:

<span class="filename">Archivo: tests/integration_test.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-13-fix-shared-test-code-problem/tests/integration_test.rs}}
```

Ten en cuenta que la declaración `mod common;` es la misma que la declaración de
módulo que mostramos en el listado 7-21. Después, en la función de prueba,
podemos llamar a la función `common::setup()`.

#### Pruebas de integración para crates binarios {#integration-tests-for-binary-crates}

Si nuestro proyecto es un crate binario que solo contiene un archivo
_src/main.rs_ y no tiene un archivo _src/lib.rs_, no podemos crear pruebas de
integración en el directorio _tests_ ni traer las funciones definidas en el
archivo _src/main.rs_ al ámbito con una sentencia `use`. Solo los crates de
biblioteca exponen funciones que otros crates pueden usar; los crates binarios
están pensados para ejecutarse por sí solos.

Esta es una de las razones por las que los proyectos de Rust que proporcionan un
binario tienen un archivo _src/main.rs_ sencillo que llama a la lógica que vive
en el archivo _src/lib.rs_. Con esa estructura, las pruebas de integración _sí
pueden_ probar el crate de biblioteca con `use` para que la funcionalidad
importante esté disponible. Si la funcionalidad importante funciona, la pequeña
cantidad de código del archivo _src/main.rs_ también funcionará, y esa pequeña
cantidad de código no necesita ser probada.

## Resumen {#summary}

Las características de prueba de Rust ofrecen una forma de especificar cómo debe
funcionar el código para asegurar que siga funcionando como esperas, incluso
cuando haces cambios. Las pruebas unitarias ejercitan distintas partes de una
biblioteca por separado y pueden probar detalles de implementación privados. Las
pruebas de integración comprueban que muchas partes de la biblioteca funcionan
juntas correctamente y usan la API pública de la biblioteca para probar el
código de la misma manera en que lo usará el código externo. Aunque el sistema
de tipos y las reglas de propiedad de Rust ayudan a prevenir algunos tipos de
errores, las pruebas siguen siendo importantes para reducir los errores de
lógica relacionados con el comportamiento esperado de tu código.

¡Combinemos los conocimientos que aprendiste en este capítulo y en los
anteriores para trabajar en un proyecto!

[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
[separating-modules-into-files]: ch07-05-separating-modules-into-different-files.html
[alt-paths]: ch07-05-separating-modules-into-different-files.html#alternate-file-paths
