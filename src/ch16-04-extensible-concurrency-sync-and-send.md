<!-- Old headings. Do not remove or links may break. -->

<a id="extensible-concurrency-with-the-sync-and-send-traits"></a>
<a id="extensible-concurrency-with-the-send-and-sync-traits"></a>

## Concurrencia extensible con `Send` y `Sync` {#extensible-concurrency-with-send-and-sync}

Curiosamente, casi todas las características de concurrencia de las que hemos
hablado hasta ahora en este capítulo forman parte de la biblioteca estándar, no
del lenguaje. Tus opciones para manejar la concurrencia no se limitan al
lenguaje ni a la biblioteca estándar; puedes escribir tus propias
características de concurrencia o usar las que hayan escrito otros.

Sin embargo, entre los conceptos clave de concurrencia que están integrados en
el lenguaje y no en la biblioteca estándar se encuentran los traits
`Send` y `Sync` de `std::marker`.

<!-- Old headings. Do not remove or links may break. -->

<a id="allowing-transference-of-ownership-between-threads-with-send"></a>

### Transferir la propiedad entre hilos {#transferring-ownership-between-threads}

El trait marcador `Send` indica que la propiedad de los valores de un tipo que
implementa `Send` puede transferirse entre hilos. Casi todos los tipos de Rust
implementan `Send`, pero hay algunas excepciones, como `Rc<T>`, que no puede
implementar `Send` porque, si clonaras un valor `Rc<T>` e intentaras transferir
la propiedad del clon a otro hilo, ambos hilos podrían actualizar el conteo de
referencias al mismo tiempo. Por esta razón, `Rc<T>` está pensado para usarse en
situaciones de un solo hilo, donde no quieres pagar la penalización de
rendimiento de la seguridad entre hilos.

Por lo tanto, el sistema de tipos y las restricciones de trait de Rust
garantizan que nunca puedas enviar accidentalmente un valor `Rc<T>` entre hilos
de forma insegura. Cuando intentamos hacerlo en el listado 16-14, obtuvimos el
error `` the trait `Send` is not implemented for `Rc<Mutex<i32>>` ``. Cuando
cambiamos a `Arc<T>`, que sí implementa `Send`, el código compiló.

Cualquier tipo compuesto enteramente por tipos `Send` también se marca
automáticamente como `Send`. Casi todos los tipos primitivos son `Send`, excepto
los punteros crudos (*raw pointers*), que analizaremos en el capítulo 20.

<!-- Old headings. Do not remove or links may break. -->

<a id="allowing-access-from-multiple-threads-with-sync"></a>

### Acceder desde varios hilos {#accessing-from-multiple-threads}

El trait marcador `Sync` indica que es seguro compartir referencias al tipo que
implementa `Sync` entre varios hilos. En otras palabras, cualquier tipo `T`
implementa `Sync` si `&T` (una referencia inmutable a `T`) implementa `Send`, lo
que significa que la referencia se puede enviar de forma segura a otro hilo. Al
igual que con `Send`, todos los tipos primitivos implementan `Sync`, y los tipos
compuestos enteramente por tipos que implementan `Sync` también implementan
`Sync`.

El puntero inteligente `Rc<T>` tampoco implementa `Sync`, por las mismas razones
por las que no implementa `Send`. El tipo `RefCell<T>` (del que hablamos en el
capítulo 15) y la familia de tipos `Cell<T>` relacionados no implementan `Sync`.
La implementación de la comprobación de préstamos que `RefCell<T>` hace en
tiempo de ejecución no es segura entre hilos. El puntero inteligente `Mutex<T>`
implementa `Sync` y se puede usar para compartir acceso con varios hilos, como
viste en [«Acceso compartido a `Mutex<T>`»][shared-access]<!-- ignore -->.

### Implementar `Send` y `Sync` manualmente requiere código `unsafe` {#implementing-send-and-sync-manually-is-unsafe}

Como los tipos compuestos enteramente por otros tipos que implementan los
traits `Send` y `Sync` también implementan automáticamente `Send` y `Sync`, no
tenemos que implementar esos traits manualmente. Al ser traits marcadores, ni
siquiera tienen métodos que implementar. Solo son útiles para imponer
invariantes relacionados con la concurrencia.

Implementar estos traits manualmente implica escribir código Rust `unsafe`.
Hablaremos del uso de código Rust `unsafe` en el capítulo 20; por ahora, lo
importante es que construir nuevos tipos concurrentes que no estén formados por
partes `Send` y `Sync` requiere una reflexión cuidadosa para mantener las
garantías de seguridad. [«The Rustonomicon»][nomicon] tiene más información
sobre estas garantías y cómo mantenerlas.

## Resumen {#summary}

Esta no es la última vez que verás concurrencia en este libro: el próximo
capítulo se centra en la programación asíncrona, y el proyecto del capítulo 21
usará los conceptos de este capítulo en una situación más realista que los
pequeños ejemplos que hemos analizado aquí.

Como mencionamos antes, dado que muy poco de cómo Rust maneja la concurrencia
forma parte del lenguaje, muchas soluciones de concurrencia se implementan como
crates. Estos evolucionan más rápido que la biblioteca estándar, así que
asegúrate de buscar en línea los crates más actuales y avanzados que puedas usar
en situaciones multihilo.

La biblioteca estándar de Rust proporciona canales para el paso de mensajes y
tipos de puntero inteligente, como `Mutex<T>` y `Arc<T>`, que se pueden usar de
forma segura en contextos concurrentes. El sistema de tipos y el *borrow checker*
garantizan que el código que usa estas soluciones no acabe con carreras de datos
ni referencias no válidas. Una vez que logres que tu código compile, puedes
estar seguro de que se ejecutará sin problemas en varios hilos, sin los errores
difíciles de rastrear habituales en otros lenguajes. La programación concurrente
ya no es un concepto que debas temer: ¡adelante, haz que tus programas sean
concurrentes, sin miedo!

[shared-access]: ch16-03-shared-state.html#shared-access-to-mutext
[nomicon]: ../nomicon/index.html
