## Mejorar nuestro proyecto de E/S {#improving-our-io-project}

Con este nuevo conocimiento sobre los iteradores, podemos mejorar el proyecto de
E/S del capítulo 12 usando iteradores para que algunas partes del código sean
más claras y concisas. Veamos cómo los iteradores pueden mejorar nuestra
implementación de la función `Config::build` y la función `search`.

### Eliminar un `clone` usando un iterador {#removing-a-clone-using-an-iterator}

En el listado 12-6, añadimos código que tomaba un slice de valores `String` y
creaba una instancia de la estructura `Config` indexando el slice y clonando los
valores, lo que permitía que la estructura `Config` fuera propietaria de esos
valores. En el listado 13-17, hemos reproducido la implementación de la función
`Config::build` tal como estaba en el listado 12-23.

<Listing number="13-17" file-name="src/main.rs" caption="Reproducción de la función `Config::build` del listado 12-23">

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-12-23-reproduced/src/main.rs:ch13}}
```

</Listing>

En aquel momento, dijimos que no te preocuparas por las llamadas ineficientes a
`clone`, porque las eliminaríamos en el futuro. ¡Bueno, ese momento ha llegado!

Necesitábamos `clone` aquí porque tenemos un slice con elementos `String` en el
parámetro `args`, pero la función `build` no es propietaria de `args`. Para
devolver la propiedad de una instancia de `Config`, teníamos que clonar los
valores de los campos `query` y `file_path` de `Config` para que la instancia de
`Config` pudiera ser propietaria de sus valores.

Con nuestro nuevo conocimiento sobre los iteradores, podemos cambiar la función
`build` para que tome la propiedad de un iterador como argumento en lugar de
tomar prestado un slice. Usaremos la funcionalidad del iterador en lugar del
código que comprueba la longitud del slice y lo indexa en posiciones concretas.
Esto aclarará lo que hace la función `Config::build`, porque el iterador
accederá a los valores.

Una vez que `Config::build` tome la propiedad del iterador y deje de usar
operaciones de indexación que toman prestado, podemos mover los valores `String`
del iterador a `Config` en lugar de llamar a `clone` y hacer una nueva
asignación de memoria.

#### Usar directamente el iterador devuelto {#using-the-returned-iterator-directly}

Abre el archivo _src/main.rs_ de tu proyecto de E/S, que debería tener este
aspecto:

<span class="filename">Archivo: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-12-24-reproduced/src/main.rs:ch13}}
```

Primero cambiaremos el comienzo de la función `main` que teníamos en el listado
12-24 por el código del listado 13-18, que esta vez usa un iterador. Esto no
compilará hasta que también actualicemos `Config::build`.

<Listing number="13-18" file-name="src/main.rs" caption="Pasar el valor de retorno de `env::args` a `Config::build`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-18/src/main.rs:here}}
```

</Listing>

¡La función `env::args` devuelve un iterador! En lugar de recoger los valores
del iterador en un vector y luego pasar un slice a `Config::build`, ahora
pasamos directamente a `Config::build` la propiedad del iterador que devuelve
`env::args`.

A continuación, tenemos que actualizar la definición de `Config::build`.
Cambiemos la firma de `Config::build` para que se parezca a la del listado
13-19. Seguirá sin compilar, porque tenemos que actualizar el cuerpo de la
función.

<Listing number="13-19" file-name="src/main.rs" caption="Actualizar la firma de `Config::build` para que espere un iterador">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-19/src/main.rs:here}}
```

</Listing>

La documentación de la biblioteca estándar de la función `env::args` muestra que
el tipo del iterador que devuelve es `std::env::Args`, y que ese tipo implementa
el trait `Iterator` y devuelve valores `String`.

Hemos actualizado la firma de la función `Config::build` para que el parámetro
`args` tenga un tipo genérico con las restricciones de trait
`impl Iterator<Item = String>` en lugar de `&[String]`. Este uso de la sintaxis
`impl Trait` que comentamos en la sección
[«Usar traits como parámetros»][impl-trait]<!-- ignore --> del capítulo 10
significa que `args` puede ser cualquier tipo que implemente el trait `Iterator`
y devuelva elementos `String`.

Como tomamos la propiedad de `args` y vamos a mutar `args` iterando sobre él,
podemos añadir la palabra clave `mut` a la especificación del parámetro `args`
para hacerlo mutable.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-iterator-trait-methods-instead-of-indexing"></a>

#### Usar los métodos del trait `Iterator` {#using-iterator-trait-methods}

A continuación, corregiremos el cuerpo de `Config::build`. Como `args` implementa
el trait `Iterator`, sabemos que podemos llamar al método `next` sobre él. El
listado 13-20 actualiza el código del listado 12-23 para usar el método `next`.

<Listing number="13-20" file-name="src/main.rs" caption="Cambiar el cuerpo de `Config::build` para usar métodos de iterador">

```rust,ignore,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-20/src/main.rs:here}}
```

</Listing>

Recuerda que el primer valor del valor de retorno de `env::args` es el nombre del
programa. Queremos ignorarlo y pasar al siguiente valor, así que primero llamamos
a `next` y no hacemos nada con el valor de retorno. Después, llamamos a `next`
para obtener el valor que queremos poner en el campo `query` de `Config`. Si
`next` devuelve `Some`, usamos un `match` para extraer el valor. Si devuelve
`None`, significa que no se proporcionaron suficientes argumentos y devolvemos
un valor `Err` de forma anticipada. Hacemos lo mismo con el valor `file_path`.

<!-- Old headings. Do not remove or links may break. -->

<a id="making-code-clearer-with-iterator-adapters"></a>

### Aclarar el código con adaptadores de iterador {#clarifying-code-with-iterator-adapters}

También podemos aprovechar los iteradores en la función `search` de nuestro
proyecto de E/S, que reproducimos aquí en el listado 13-21 tal como estaba en el
listado 12-19.

<Listing number="13-21" file-name="src/lib.rs" caption="La implementación de la función `search` del listado 12-19">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-19/src/lib.rs:ch13}}
```

</Listing>

Podemos escribir este código de forma más concisa usando métodos adaptadores de
iterador. Hacerlo también nos permite evitar un vector intermedio mutable
`results`. El estilo de programación funcional prefiere minimizar la cantidad de
estado mutable para que el código sea más claro. Eliminar el estado mutable
podría permitir una mejora futura para que la búsqueda se realice en paralelo,
porque no tendríamos que gestionar el acceso concurrente al vector `results`. El
listado 13-22 muestra este cambio.

<Listing number="13-22" file-name="src/lib.rs" caption="Usar métodos adaptadores de iterador en la implementación de la función `search`">

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-22/src/lib.rs:here}}
```

</Listing>

Recuerda que el propósito de la función `search` es devolver todas las líneas de
`contents` que contienen `query`. De forma similar al ejemplo de `filter` del
listado 13-16, este código usa el adaptador `filter` para conservar solo las
líneas para las que `line.contains(query)` devuelve `true`. Después recogemos
las líneas coincidentes en otro vector con `collect`. ¡Mucho más sencillo! No
dudes en hacer el mismo cambio para usar también métodos de iterador en la
función `search_case_insensitive`.

Como mejora adicional, haz que la función `search` devuelva un iterador
eliminando la llamada a `collect` y cambiando el tipo de retorno a
`impl Iterator<Item = &'a str>` para que la función se convierta en un adaptador
de iterador. Ten en cuenta que también tendrás que actualizar las pruebas.
Busca en un archivo grande con tu herramienta `minigrep` antes y después de
hacer este cambio para observar la diferencia de comportamiento. Antes de este
cambio, el programa no imprimirá ningún resultado hasta que haya recogido todos
los resultados, pero después del cambio, los resultados se imprimirán a medida
que se encuentre cada línea coincidente, porque el bucle `for` de la función
`run` puede aprovechar la pereza del iterador.

<!-- Old headings. Do not remove or links may break. -->

<a id="choosing-between-loops-or-iterators"></a>

### Elegir entre bucles e iteradores {#choosing-between-loops-and-iterators}

La siguiente pregunta lógica es qué estilo deberías elegir en tu propio código y
por qué: la implementación original del listado 13-21 o la versión que usa
iteradores del listado 13-22 (suponiendo que recogemos todos los resultados
antes de devolverlos en lugar de devolver el iterador). La mayoría de las
personas que programan en Rust prefieren usar el estilo con iteradores. Al
principio cuesta un poco acostumbrarse, pero una vez que te familiarizas con los
distintos adaptadores de iterador y con lo que hacen, los iteradores pueden
resultar más fáciles de entender. En lugar de lidiar con los distintos detalles
del bucle y de construir nuevos vectores, el código se centra en el objetivo de
alto nivel del bucle. Esto abstrae parte del código habitual para que sea más
fácil ver los conceptos que son exclusivos de este código, como la condición de
filtrado que debe cumplir cada elemento del iterador.

Pero, ¿son realmente equivalentes las dos implementaciones? La suposición
intuitiva podría ser que el bucle de más bajo nivel será más rápido. Hablemos
del rendimiento.

[impl-trait]: ch10-02-traits.html#traits-as-parameters
