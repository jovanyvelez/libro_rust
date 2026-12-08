## Comentarios {#comments}

Todo el mundo que programa se esfuerza por que su código sea fácil de entender,
pero a veces se justifica una explicación adicional. En esos casos, se dejan
_comentarios_ en el código fuente que el compilador ignorará, pero que pueden
resultar útiles a quienes lean el código fuente.

Aquí tienes un comentario sencillo:

```rust
// hello, world
```

En Rust, el estilo idiomático de comentario empieza con dos barras inclinadas, y
el comentario continúa hasta el final de la línea. Para los comentarios que
ocupan más de una línea, tendrás que incluir `//` en cada línea, así:

```rust
// So we're doing something complicated here, long enough that we need
// multiple lines of comments to do it! Whew! Hopefully, this comment will
// explain what's going on.
```

Los comentarios también pueden colocarse al final de las líneas que contienen
código:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-24-comments-end-of-line/src/main.rs}}
```

Pero lo más habitual es verlos en este formato, con el comentario en una línea
aparte encima del código que anota:

<span class="filename">Archivo: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-25-comments-above-line/src/main.rs}}
```

Rust también tiene otro tipo de comentario, los comentarios de documentación,
que veremos en la sección [«Publicar un crate en
Crates.io»][publishing]<!-- ignore --> del capítulo 14.

[publishing]: ch14-02-publishing-to-crates-io.html
