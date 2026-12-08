## Separar módulos en archivos distintos {#separating-modules-into-different-files}

Hasta ahora, todos los ejemplos de este capítulo definían varios módulos en un
solo archivo. Cuando los módulos se hacen grandes, quizá quieras trasladar sus
definiciones a un archivo aparte para que el código sea más fácil de navegar.

Por ejemplo, partamos del código del listado 7-17, que tenía varios módulos de
restaurante. Extraeremos los módulos a archivos en lugar de tener todos los
módulos definidos en el archivo raíz del crate. En este caso, el archivo raíz
del crate es _src/lib.rs_, pero este procedimiento también funciona con crates
binarios cuyo archivo raíz del crate es _src/main.rs_.

Primero, extraeremos el módulo `front_of_house` a su propio archivo. Elimina el
código que hay dentro de las llaves del módulo `front_of_house` y deja solo la
declaración `mod front_of_house;`, de modo que _src/lib.rs_ contenga el código
que se muestra en el listado 7-21. Ten en cuenta que esto no compilará hasta
que creemos el archivo _src/front_of_house.rs_ del listado 7-22.

<Listing number="7-21" file-name="src/lib.rs" caption="Declarar el módulo `front_of_house` cuyo cuerpo estará en *src/front_of_house.rs*">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-21-and-22/src/lib.rs}}
```

</Listing>

A continuación, coloca el código que estaba entre las llaves en un archivo nuevo
llamado _src/front_of_house.rs_, como se muestra en el listado 7-22. El
compilador sabe que debe buscar en este archivo porque encontró la declaración
del módulo con el nombre `front_of_house` en la raíz del crate.

<Listing number="7-22" file-name="src/front_of_house.rs" caption="Definiciones dentro del módulo `front_of_house` en *src/front_of_house.rs*">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-21-and-22/src/front_of_house.rs}}
```

</Listing>

Ten en cuenta que solo necesitas cargar un archivo con una declaración `mod`
_una vez_ en tu árbol de módulos. Una vez que el compilador sabe que el archivo
forma parte del proyecto (y sabe en qué parte del árbol de módulos reside el
código gracias a dónde has colocado la sentencia `mod`), los demás archivos del
proyecto deben referirse al código del archivo cargado mediante una ruta al
lugar donde se declaró, como se explica en la sección [«Rutas para referirse a
un elemento del árbol de módulos»][paths]<!-- ignore -->. En otras palabras,
`mod` _no_ es una operación de «inclusión» como las que puedes haber visto en
otros lenguajes de programación.

A continuación, extraeremos el módulo `hosting` a su propio archivo. El proceso
es un poco diferente porque `hosting` es un módulo hijo de `front_of_house`, no
del módulo raíz. Colocaremos el archivo de `hosting` en un directorio nuevo que
llevará el nombre de sus antecesores en el árbol de módulos, en este caso
_src/front_of_house_.

Para empezar a mover `hosting`, cambiamos _src/front_of_house.rs_ para que
contenga solo la declaración del módulo `hosting`:

<Listing file-name="src/front_of_house.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-02-extracting-hosting/src/front_of_house.rs}}
```

</Listing>

Después, creamos un directorio _src/front_of_house_ y un archivo _hosting.rs_
que contenga las definiciones hechas en el módulo `hosting`:

<Listing file-name="src/front_of_house/hosting.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-02-extracting-hosting/src/front_of_house/hosting.rs}}
```

</Listing>

Si en cambio colocáramos _hosting.rs_ en el directorio _src_, el compilador
esperaría que el código de _hosting.rs_ estuviera en un módulo `hosting`
declarado en la raíz del crate y no declarado como hijo del módulo
`front_of_house`. Las reglas del compilador sobre qué archivos revisar para el
código de cada módulo hacen que los directorios y archivos coincidan más
estrechamente con el árbol de módulos.

> ### Rutas de archivo alternativas {#alternate-file-paths}
>
> Hasta ahora hemos cubierto las rutas de archivo más idiomáticas que usa el
> compilador de Rust, pero Rust también admite un estilo más antiguo de ruta de
> archivo. Para un módulo llamado `front_of_house` declarado en la raíz del
> crate, el compilador buscará el código del módulo en:
>
> - _src/front_of_house.rs_ (lo que hemos cubierto)
> - _src/front_of_house/mod.rs_ (estilo antiguo, ruta aún admitida)
>
> Para un módulo llamado `hosting` que es un submódulo de `front_of_house`, el
> compilador buscará el código del módulo en:
>
> - _src/front_of_house/hosting.rs_ (lo que hemos cubierto)
> - _src/front_of_house/hosting/mod.rs_ (estilo antiguo, ruta aún admitida)
>
> Si usas ambos estilos para el mismo módulo, obtendrás un error del
> compilador. Usar una mezcla de ambos estilos para módulos distintos en el
> mismo proyecto está permitido, pero puede resultar confuso para quienes
> navegan por tu proyecto.
>
> La principal desventaja del estilo que usa archivos llamados _mod.rs_ es que
> tu proyecto puede acabar con muchos archivos llamados _mod.rs_, lo que puede
> resultar confuso cuando tienes varios abiertos en tu editor al mismo tiempo.

Hemos trasladado el código de cada módulo a un archivo aparte, y el árbol de
módulos sigue siendo el mismo. Las llamadas a funciones en `eat_at_restaurant`
funcionarán sin ninguna modificación, aunque las definiciones estén en archivos
diferentes. Esta técnica te permite trasladar módulos a archivos nuevos a medida
que crecen en tamaño.

Ten en cuenta que la sentencia `pub use crate::front_of_house::hosting` de
_src/lib.rs_ tampoco ha cambiado, ni `use` tiene ningún efecto sobre qué
archivos se compilan como parte del crate. La palabra clave `mod` declara
módulos, y Rust busca el código que va en cada módulo en un archivo con el mismo
nombre que el módulo.

## Resumen {#summary}

Rust te permite dividir un paquete en varios crates y un crate en módulos para
que puedas referirte a elementos definidos en un módulo desde otro módulo.
Puedes hacerlo especificando rutas absolutas o relativas. Estas rutas se pueden
traer al ámbito con una sentencia `use` para que uses una ruta más corta cuando
utilices el elemento varias veces en ese ámbito. El código de los módulos es
privado de forma predeterminada, pero puedes hacer públicas las definiciones
añadiendo la palabra clave `pub`.

En el próximo capítulo veremos algunas estructuras de datos de colección de la
biblioteca estándar que puedes usar en tu código bien organizado.

[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
