## Apéndice E: Ediciones {#appendix-e-editions}

En el capítulo 1 viste que `cargo new` añade un poco de metadatos a tu archivo
_Cargo.toml_ sobre una edición. ¡En este apéndice hablamos de qué significa eso!

El lenguaje y el compilador de Rust tienen un ciclo de publicación de seis
semanas, lo que significa que quienes lo usan reciben un flujo constante de
características nuevas. Otros lenguajes de programación publican cambios más
grandes con menos frecuencia; Rust publica actualizaciones más pequeñas con más
frecuencia. Después de un tiempo, todos estos pequeños cambios se acumulan. Pero
de una publicación a otra puede ser difícil mirar atrás y decir: «¡Vaya, entre
Rust 1.10 y Rust 1.31, Rust ha cambiado mucho!».

Cada tres años aproximadamente, el equipo de Rust produce una nueva _edición_ de
Rust. Cada edición reúne las características que han llegado al lenguaje en un
paquete claro, con documentación y herramientas completamente actualizadas. Las
nuevas ediciones se publican como parte del proceso habitual de publicación de
seis semanas.

Las ediciones cumplen propósitos distintos para personas distintas:

- Para quienes usan Rust activamente, una nueva edición reúne los cambios
  incrementales en un paquete fácil de entender.
- Para quienes no lo usan, una nueva edición indica que han llegado algunos
  avances importantes, lo que podría hacer que Rust merezca otra mirada.
- Para quienes desarrollan Rust, una nueva edición proporciona un punto de
  encuentro para todo el proyecto.

En el momento de escribir esto, hay cuatro ediciones de Rust disponibles: Rust
2015, Rust 2018, Rust 2021 y Rust 2024. Este libro está escrito con los modismos
de la edición 2024 de Rust.

La clave `edition` en _Cargo.toml_ indica qué edición debe usar el compilador
para tu código. Si la clave no existe, Rust usa `2015` como valor de edición por
motivos de compatibilidad con versiones anteriores.

Cada proyecto puede optar por una edición distinta de la edición 2015
predeterminada. Las ediciones pueden contener cambios incompatibles, como incluir
una palabra clave nueva que entre en conflicto con identificadores del código.
Sin embargo, a menos que optes por esos cambios, tu código seguirá compilando
aunque actualices la versión del compilador de Rust que usas.

Todas las versiones del compilador de Rust admiten cualquier edición que existiera
antes de la publicación de ese compilador, y pueden enlazar crates de cualquier
edición admitida entre sí. Los cambios de edición solo afectan a la forma en que
el compilador analiza inicialmente el código. Por lo tanto, si usas Rust 2015 y
una de tus dependencias usa Rust 2018, tu proyecto compilará y podrá usar esa
dependencia. La situación contraria, en la que tu proyecto usa Rust 2018 y una
dependencia usa Rust 2015, también funciona.

Para que quede claro: la mayoría de las características estarán disponibles en
todas las ediciones. Quienes desarrollan con cualquier edición de Rust seguirán
viendo mejoras a medida que se publiquen nuevas versiones estables. Sin embargo,
en algunos casos, principalmente cuando se añaden palabras clave nuevas, algunas
características nuevas pueden estar disponibles solo en ediciones posteriores.
Tendrás que cambiar de edición si quieres aprovechar esas características.

Para obtener más detalles, consulta [_The Rust Edition
Guide_][edition-guide]. Es un libro completo que enumera las diferencias entre
ediciones y explica cómo actualizar automáticamente tu código a una edición
nueva mediante `cargo fix`.

[edition-guide]: https://doc.rust-lang.org/stable/edition-guide
