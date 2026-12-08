## Publicar un crate en Crates.io {#publishing-a-crate-to-cratesio}

Hemos usado paquetes de [crates.io](https://crates.io/)<!-- ignore --> como
dependencias de nuestro proyecto, pero también puedes compartir tu código con
otras personas publicando tus propios paquetes. El registro de crates de
[crates.io](https://crates.io/)<!-- ignore --> distribuye el código fuente de
tus paquetes, por lo que su contenido es principalmente código abierto.

Rust y Cargo tienen características que hacen que a otras personas les resulte
más fácil encontrar y usar el paquete que publiques. A continuación, hablaremos
de algunas de estas características y después explicaremos cómo publicar un
paquete.

### Crear comentarios de documentación útiles {#making-useful-documentation-comments}

Documentar tus paquetes con precisión ayudará a otras personas usuarias a saber
cómo y cuándo usarlos, así que vale la pena dedicar tiempo a escribir
documentación. En el capítulo 3, analizamos cómo comentar código Rust usando
dos barras inclinadas, `//`. Rust también tiene un tipo particular de comentario
para documentación, conocido convenientemente como _comentario de documentación_
(*documentation comment*), que genera documentación HTML. El HTML muestra el
contenido de los comentarios de documentación de los elementos de la API
pública, comentarios destinados a quienes programan y quieren saber cómo _usar_
tu crate, en lugar de cómo está _implementado_.

Los comentarios de documentación usan tres barras inclinadas, `///`, en lugar de
dos, y admiten la notación Markdown para dar formato al texto. Coloca los
comentarios de documentación justo antes del elemento que documentan. El listado
14-1 muestra los comentarios de documentación de una función `add_one` en un
crate llamado `my_crate`.

<Listing number="14-1" file-name="src/lib.rs" caption="Un comentario de documentación para una función">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-01/src/lib.rs}}
```

</Listing>

Aquí damos una descripción de lo que hace la función `add_one`, iniciamos una
sección con el encabezado `Examples` y después proporcionamos código que
demuestra cómo usar la función `add_one`. Podemos generar la documentación HTML
a partir de este comentario de documentación ejecutando `cargo doc`. Este
comando ejecuta la herramienta `rustdoc` distribuida con Rust y coloca la
documentación HTML generada en el directorio _target/doc_.

Por comodidad, ejecutar `cargo doc --open` generará el HTML de la documentación
de tu crate actual (así como la documentación de todas las dependencias de tu
crate) y abrirá el resultado en un navegador web. Navega hasta la función
`add_one` y verás cómo se representa el texto de los comentarios de
documentación, como se muestra en la figura 14-1.

<img alt="Documentación HTML renderizada de la función `add_one` de `my_crate`" src="img/trpl14-01.png" class="center" />

<span class="caption">Figura 14-1: La documentación HTML de la función
`add_one`</span>

#### Secciones de uso habitual {#commonly-used-sections}

Usamos el encabezado Markdown `# Examples` del listado 14-1 para crear una
sección en el HTML con el título «Examples». Estas son otras secciones que
quienes escriben crates suelen usar en su documentación:

- **Panics**: son los escenarios en los que la función documentada podría
  provocar un panic. Quienes llaman a la función y no quieren que sus programas
  entren en panic deben asegurarse de no llamarla en estas situaciones.
- **Errors**: si la función devuelve un `Result`, describir los tipos de errores
  que podrían ocurrir y qué condiciones podrían hacer que se devolvieran esos
  errores puede resultar útil para quienes llaman a la función, de modo que
  puedan escribir código para manejar los distintos tipos de errores de formas
  distintas.
- **Safety**: si llamar a la función es `unsafe` (analizamos la falta de
  seguridad en el capítulo 20), debería haber una sección que explique por qué
  la función es unsafe y que cubra las invariantes que la función espera que
  quienes la llaman respeten.

La mayoría de los comentarios de documentación no necesitan todas estas
secciones, pero esta es una buena lista de comprobación para recordarte los
aspectos de tu código que interesarán a quienes lo usan.

#### Comentarios de documentación como pruebas {#documentation-comments-as-tests}

Añadir bloques de código de ejemplo a los comentarios de documentación puede
ayudar a demostrar cómo usar tu biblioteca y tiene una ventaja adicional:
¡ejecutar `cargo test` ejecutará los ejemplos de código de tu documentación como
pruebas! No hay nada mejor que la documentación con ejemplos. Pero no hay nada
peor que ejemplos que no funcionan porque el código ha cambiado desde que se
escribió la documentación. Si ejecutamos `cargo test` con la documentación de la
función `add_one` del listado 14-1, veremos una sección en los resultados de las
pruebas como esta:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-01/
cargo test
copy just the doc-tests section below
-->

```text
   Doc-tests my_crate

running 1 test
test src/lib.rs - add_one (line 5) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.27s
```

Ahora, si cambiamos la función o el ejemplo para que el `assert_eq!` del ejemplo
provoque un panic, y ejecutamos `cargo test` de nuevo, veremos que las pruebas
de documentación detectan que el ejemplo y el código ya no están sincronizados
entre sí.

<!-- Old headings. Do not remove or links may break. -->

<a id="commenting-contained-items"></a>

#### Comentarios de elementos contenedores {#contained-item-comments}

El estilo de comentario de documentación `//!` añade documentación al elemento
que *contiene* los comentarios, en lugar de a los elementos que *siguen* a los
comentarios. Normalmente usamos estos comentarios de documentación dentro del
archivo raíz del crate (_src/lib.rs_ por convención) o dentro de un módulo, para
documentar el crate o el módulo en su conjunto.

Por ejemplo, para añadir documentación que describa el propósito del crate
`my_crate` que contiene la función `add_one`, añadimos comentarios de
documentación que empiezan por `//!` al principio del archivo _src/lib.rs_, como
se muestra en el listado 14-2.

<Listing number="14-2" file-name="src/lib.rs" caption="La documentación del crate `my_crate` en su conjunto">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-02/src/lib.rs:here}}
```

</Listing>

Observa que no hay código después de la última línea que empieza con `//!`.
Como empezamos los comentarios con `//!` en lugar de `///`, estamos documentando
el elemento que contiene este comentario, en lugar de un elemento que sigue a
este comentario. En este caso, ese elemento es el archivo _src/lib.rs_, que es
la raíz del crate. Estos comentarios describen todo el crate.

Cuando ejecutemos `cargo doc --open`, estos comentarios se mostrarán en la
página principal de la documentación de `my_crate`, encima de la lista de
elementos públicos del crate, como se muestra en la figura 14-2.

Los comentarios de documentación dentro de los elementos son útiles sobre todo
para describir crates y módulos. Úsalos para explicar el propósito general del
contenedor y ayudar a quienes usan tu crate a entender su organización.

<img alt="Documentación HTML renderizada con un comentario para todo el crate" src="img/trpl14-02.png" class="center" />

<span class="caption">Figura 14-2: La documentación renderizada de `my_crate`,
incluido el comentario que describe el crate en su conjunto</span>

<!-- Old headings. Do not remove or links may break. -->

<a id="exporting-a-convenient-public-api-with-pub-use"></a>

### Exportar una API pública cómoda {#exporting-a-convenient-public-api}

La estructura de tu API pública es una consideración importante al publicar un
crate. Quienes usan tu crate están menos familiarizados con la estructura que
tú y podrían tener dificultades para encontrar las piezas que quieren usar si
tu crate tiene una jerarquía de módulos grande.

En el capítulo 7, vimos cómo hacer públicos los elementos con la palabra clave
`pub` y cómo traer elementos a un ámbito con la palabra clave `use`. Sin
embargo, la estructura que tiene sentido para ti mientras desarrollas un crate
puede no ser muy cómoda para quienes lo usan. Puede que quieras organizar tus
estructuras en una jerarquía con varios niveles, pero entonces quienes quieran
usar un tipo que has definido en lo más profundo de la jerarquía podrían tener
problemas para descubrir que ese tipo existe. También podría molestarles tener
que escribir `use my_crate::some_module::another_module::UsefulType;` en lugar
de `use my_crate::UsefulType;`.

La buena noticia es que, si la estructura _no_ es cómoda para que otras
personas la usen desde otra biblioteca, no tienes que cambiar tu organización
interna: en su lugar, puedes reexportar elementos para crear una estructura
pública distinta de tu estructura privada usando `pub use`. *Reexportar* toma
un elemento público de una ubicación y lo hace público en otra, como si se
hubiera definido en esa otra ubicación.

Por ejemplo, supongamos que creamos una biblioteca llamada `art` para modelar
conceptos artísticos. Dentro de esta biblioteca hay dos módulos: un módulo
`kinds` que contiene dos enumeraciones llamadas `PrimaryColor` y
`SecondaryColor`, y un módulo `utils` que contiene una función llamada `mix`,
como se muestra en el listado 14-3.

<Listing number="14-3" file-name="src/lib.rs" caption="Una biblioteca `art` con los elementos organizados en los módulos `kinds` y `utils`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-03/src/lib.rs:here}}
```

</Listing>

La figura 14-3 muestra cómo sería la página principal de la documentación de
este crate generada por `cargo doc`.

<img alt="Documentación renderizada del crate `art` que enumera los módulos `kinds` y `utils`" src="img/trpl14-03.png" class="center" />

<span class="caption">Figura 14-3: La página principal de la documentación de
`art`, que enumera los módulos `kinds` y `utils`</span>

Ten en cuenta que los tipos `PrimaryColor` y `SecondaryColor` no aparecen en la
página principal, ni tampoco la función `mix`. Tenemos que hacer clic en `kinds`
y `utils` para verlos.

Otro crate que dependa de esta biblioteca necesitaría sentencias `use` que
traigan los elementos de `art` al ámbito, especificando la estructura de
módulos definida actualmente. El listado 14-4 muestra un ejemplo de un crate que
usa los elementos `PrimaryColor` y `mix` del crate `art`.

<Listing number="14-4" file-name="src/main.rs" caption="Un crate que usa los elementos del crate `art` con su estructura interna exportada">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-04/src/main.rs}}
```

</Listing>

Quien escribió el código del listado 14-4, que usa el crate `art`, tuvo que
averiguar que `PrimaryColor` está en el módulo `kinds` y que `mix` está en el
módulo `utils`. La estructura de módulos del crate `art` es más relevante para
quienes trabajan en el crate `art` que para quienes lo usan. La estructura
interna no contiene información útil para alguien que intente entender cómo
usar el crate `art`; más bien causa confusión, porque quienes lo usan tienen
que averiguar dónde buscar y deben especificar los nombres de los módulos en
las sentencias `use`.

Para eliminar la organización interna de la API pública, podemos modificar el
código del crate `art` del listado 14-3 y añadir sentencias `pub use` que
reexporten los elementos en el nivel superior, como se muestra en el listado
14-5.

<Listing number="14-5" file-name="src/lib.rs" caption="Añadir sentencias `pub use` para reexportar elementos">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-05/src/lib.rs:here}}
```

</Listing>

La documentación de la API que `cargo doc` genera para este crate ahora
enumerará y enlazará las reexportaciones en la página principal, como se
muestra en la figura 14-4, lo que hace que los tipos `PrimaryColor` y
`SecondaryColor` y la función `mix` sean más fáciles de encontrar.

<img alt="Documentación renderizada del crate `art` con las reexportaciones en la página principal" src="img/trpl14-04.png" class="center" />

<span class="caption">Figura 14-4: La página principal de la documentación de
`art`, que enumera las reexportaciones</span>

Quienes usan el crate `art` todavía pueden ver y usar la estructura interna del
listado 14-3, como se muestra en el listado 14-4, o pueden usar la estructura
más cómoda del listado 14-5, como se muestra en el listado 14-6.

<Listing number="14-6" file-name="src/main.rs" caption="Un programa que usa los elementos reexportados del crate `art`">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-06/src/main.rs:here}}
```

</Listing>

En casos en los que hay muchos módulos anidados, reexportar los tipos en el
nivel superior con `pub use` puede suponer una diferencia significativa en la
experiencia de quienes usan el crate. Otro uso habitual de `pub use` es
reexportar las definiciones de una dependencia en el crate actual para que las
definiciones de esa dependencia formen parte de la API pública de tu crate.

Crear una estructura de API pública útil es más un arte que una ciencia, y
puedes iterar hasta encontrar la API que funcione mejor para quienes usan tu
crate. Elegir `pub use` te da flexibilidad para estructurar tu crate
internamente y desacopla esa estructura interna de lo que presentas a quienes
lo usan. Examina parte del código de los crates que hayas instalado para ver si
su estructura interna difiere de su API pública.

### Configurar una cuenta de Crates.io {#setting-up-a-cratesio-account}

Antes de poder publicar cualquier crate, necesitas crear una cuenta en
[crates.io](https://crates.io/)<!-- ignore --> y obtener un token de API. Para
ello, visita la página principal de [crates.io](https://crates.io/)<!-- ignore
--> e inicia sesión con una cuenta de GitHub. (Actualmente se requiere una
cuenta de GitHub, pero es posible que el sitio admita otras formas de crear una
cuenta en el futuro.) Una vez que hayas iniciado sesión, visita la configuración
de tu cuenta en [https://crates.io/me/](https://crates.io/me/)<!-- ignore --> y
obtén tu clave de API. Después, ejecuta el comando `cargo login` y pega tu clave
de API cuando se te solicite, así:

```console
$ cargo login
abcdefghijklmnopqrstuvwxyz012345
```

Este comando informará a Cargo de tu token de API y lo almacenará localmente en
_~/.cargo/credentials.toml_. Ten en cuenta que este token es un secreto: no lo
compartas con nadie. Si lo compartes con alguien por cualquier motivo, debes
revocarlo y generar un token nuevo en [crates.io](https://crates.io/)<!-- ignore
-->.

### Añadir metadatos a un crate nuevo {#adding-metadata-to-a-new-crate}

Supongamos que tienes un crate que quieres publicar. Antes de publicarlo,
tendrás que añadir algunos metadatos en la sección `[package]` del archivo
_Cargo.toml_ del crate.

Tu crate necesitará un nombre único. Mientras trabajas en un crate localmente,
puedes llamarlo como quieras. Sin embargo, los nombres de los crates en
[crates.io](https://crates.io/)<!-- ignore --> se asignan por orden de llegada.
Una vez que alguien toma un nombre de crate, nadie más puede publicar un crate
con ese nombre. Antes de intentar publicar un crate, busca el nombre que quieres
usar. Si el nombre ya está en uso, tendrás que encontrar otro nombre y editar el
campo `name` del archivo _Cargo.toml_, en la sección `[package]`, para usar el
nuevo nombre al publicar, así:

<span class="filename">Archivo: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
```

Aunque hayas elegido un nombre único, cuando ejecutes `cargo publish` para
publicar el crate en este punto, obtendrás una advertencia y después un error:

<!-- manual-regeneration
Create a new package with an unregistered name, making no further modifications
  to the generated package, so it is missing the description and license fields.
cargo publish
copy just the relevant lines below
-->

```console
$ cargo publish
    Updating crates.io index
warning: manifest has no description, license, license-file, documentation, homepage or repository.
See https://doc.rust-lang.org/cargo/reference/manifest.html#package-metadata for more info.
--snip--
error: failed to publish to registry at https://crates.io

Caused by:
  the remote server responded with an error (status 400 Bad Request): missing or empty metadata fields: description, license. Please see https://doc.rust-lang.org/cargo/reference/manifest.html for more information on configuring these fields
```

Esto da como resultado un error porque te falta información crucial: se
requieren una descripción y una licencia para que las personas sepan qué hace
tu crate y en qué condiciones pueden usarlo. En _Cargo.toml_, añade una
descripción de solo una o dos frases, porque aparecerá con tu crate en los
resultados de búsqueda. Para el campo `license`, debes proporcionar un _valor de
identificador de licencia_. El [Software Package Data Exchange (SPDX) de la
Linux Foundation][spdx] enumera los identificadores que puedes usar para este
valor. Por ejemplo, para especificar que has licenciado tu crate con la licencia
MIT, añade el identificador `MIT`:

<span class="filename">Archivo: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
license = "MIT"
```

Si quieres usar una licencia que no aparece en la lista SPDX, debes colocar el
texto de esa licencia en un archivo, incluir el archivo en tu proyecto y después
usar `license-file` para especificar el nombre de ese archivo en lugar de la
clave `license`.

Las recomendaciones sobre qué licencia es apropiada para tu proyecto quedan
fuera del alcance de este libro. Muchas personas de la comunidad Rust licencian
sus proyectos igual que Rust, usando una licencia doble `MIT OR Apache-2.0`.
Esta práctica demuestra que también puedes especificar varios identificadores
de licencia separados por `OR` para tener varias licencias en tu proyecto.

Con un nombre único, la versión, tu descripción y una licencia añadidos, el
archivo _Cargo.toml_ de un proyecto listo para publicar podría tener este
aspecto:

<span class="filename">Archivo: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
version = "0.1.0"
edition = "2024"
description = "A fun game where you guess what number the computer has chosen."
license = "MIT OR Apache-2.0"

[dependencies]
```

[La documentación de Cargo](https://doc.rust-lang.org/cargo/) describe otros
metadatos que puedes especificar para que otras personas puedan descubrir y usar
tu crate más fácilmente.

### Publicar en Crates.io {#publishing-to-cratesio}

Ahora que has creado una cuenta, guardado tu token de API, elegido un nombre
para tu crate y especificado los metadatos requeridos, ¡estás listo para
publicar! Publicar un crate sube una versión específica a
[crates.io](https://crates.io/)<!-- ignore --> para que otras personas la usen.

Ten cuidado, porque una publicación es _permanente_. La versión nunca se puede
sobrescribir y el código no se puede eliminar, salvo en determinadas
circunstancias. Un objetivo principal de Crates.io es actuar como un
archivo permanente de código para que las compilaciones de todos los proyectos
que dependen de crates de [crates.io](https://crates.io/)<!-- ignore --> sigan
funcionando. Permitir la eliminación de versiones haría imposible cumplir ese
objetivo. Sin embargo, no hay límite en el número de versiones de un crate que
puedes publicar.

Ejecuta de nuevo el comando `cargo publish`. Ahora debería funcionar:

<!-- manual-regeneration
go to some valid crate, publish a new version
cargo publish
copy just the relevant lines below
-->

```console
$ cargo publish
    Updating crates.io index
   Packaging guessing_game v0.1.0 (file:///projects/guessing_game)
    Packaged 6 files, 1.2KiB (895.0B compressed)
   Verifying guessing_game v0.1.0 (file:///projects/guessing_game)
   Compiling guessing_game v0.1.0
(file:///projects/guessing_game/target/package/guessing_game-0.1.0)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.19s
   Uploading guessing_game v0.1.0 (file:///projects/guessing_game)
    Uploaded guessing_game v0.1.0 to registry `crates-io`
note: waiting for `guessing_game v0.1.0` to be available at registry
`crates-io`.
You may press ctrl-c to skip waiting; the crate should be available shortly.
   Published guessing_game v0.1.0 at registry `crates-io`
```

¡Felicidades! Ahora has compartido tu código con la comunidad Rust, y cualquiera
puede añadir fácilmente tu crate como dependencia de su proyecto.

### Publicar una versión nueva de un crate existente {#publishing-a-new-version-of-an-existing-crate}

Cuando hayas hecho cambios en tu crate y estés listo para publicar una versión
nueva, cambia el valor de `version` especificado en tu archivo _Cargo.toml_ y
vuelve a publicar. Usa las [reglas del versionado semántico][semver] para
decidir cuál es el siguiente número de versión adecuado, según el tipo de
cambios que hayas hecho. Después, ejecuta `cargo publish` para subir la versión
nueva.

<!-- Old headings. Do not remove or links may break. -->

<a id="removing-versions-from-cratesio-with-cargo-yank"></a>
<a id="deprecating-versions-from-cratesio-with-cargo-yank"></a>

### Marcar versiones de Crates.io como obsoletas {#deprecating-versions-from-cratesio}

Aunque no puedes eliminar versiones anteriores de un crate, puedes impedir que
los proyectos futuros las añadan como dependencia nueva. Esto es útil cuando
una versión de un crate está defectuosa por un motivo u otro. En tales
situaciones, Cargo permite retirar una versión de un crate.

_Retirar_ (*yanking*) una versión impide que los proyectos nuevos dependan de
esa versión, pero permite que todos los proyectos existentes que dependen de
ella sigan funcionando. En esencia, una retirada significa que todos los
proyectos con un _Cargo.lock_ no se romperán y que los archivos _Cargo.lock_
que se generen en el futuro no usarán la versión retirada.

Para retirar una versión de un crate, en el directorio del crate que publicaste
anteriormente, ejecuta `cargo yank` y especifica qué versión quieres retirar.
Por ejemplo, si hemos publicado un crate llamado `guessing_game` versión 1.0.1
y queremos retirar esa versión, ejecutaríamos lo siguiente en el directorio del
proyecto `guessing_game`:

<!-- manual-regeneration:
cargo yank carol-test --version 2.1.0
cargo yank carol-test --version 2.1.0 --undo
-->

```console
$ cargo yank --vers 1.0.1
    Updating crates.io index
        Yank guessing_game@1.0.1
```

Al añadir `--undo` al comando, también puedes deshacer una retirada y permitir
que los proyectos vuelvan a depender de una versión:

```console
$ cargo yank --vers 1.0.1 --undo
    Updating crates.io index
      Unyank guessing_game@1.0.1
```

Una retirada _no_ elimina ningún código. No puede, por ejemplo, eliminar
secretos subidos por accidente. Si eso ocurre, debes restablecer esos secretos
de inmediato.

[spdx]: https://spdx.org/licenses/
[semver]: https://semver.org/
