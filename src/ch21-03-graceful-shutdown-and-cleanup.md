## Apagado ordenado y limpieza {#graceful-shutdown-and-cleanup}

El código del listado 21-20 responde a las solicitudes de forma asíncrona usando un grupo de hilos (*thread pool*), tal como pretendíamos. Recibimos algunas advertencias sobre los campos `workers`, `id` y `thread` que no estamos usando directamente, lo que nos recuerda que no estamos limpiando nada. Cuando usamos el método menos elegante de <kbd>ctrl</kbd>-<kbd>C</kbd> para detener el hilo principal, todos los demás hilos también se detienen de inmediato, incluso si están en medio de atender una solicitud.

A continuación, implementaremos el trait `Drop` para llamar a `join` sobre cada uno de los hilos del grupo, de modo que puedan terminar las solicitudes que están procesando antes de que el grupo se cierre. Después, implementaremos una forma de indicar a los hilos que deben dejar de aceptar nuevas solicitudes y apagarse. Para ver este código en acción, modificaremos nuestro servidor para que acepte solo dos solicitudes antes de apagar ordenadamente su grupo de hilos.

Algo que conviene observar a medida que avanzamos: nada de esto afecta a las partes del código que se encargan de ejecutar las clausuras, así que todo sería igual si usáramos un grupo de hilos para un runtime asíncrono.

### Implementación del trait `Drop` en `ThreadPool` {#implementing-the-drop-trait-on-threadpool}

Empecemos implementando `Drop` en nuestro grupo de hilos. Cuando se libere el grupo, deberíamos esperar a que todos nuestros hilos terminen su trabajo. El listado 21-22 muestra un primer intento de implementación de `Drop`; este código todavía no funcionará del todo.

<Listing number="21-22" file-name="src/lib.rs" caption="Esperar a cada hilo cuando el grupo de hilos sale del ámbito">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-22/src/lib.rs:here}}
```

</Listing>

Primero, recorremos cada uno de los `workers` del grupo de hilos. Usamos `&mut` para ello porque `self` es una referencia mutable y también necesitamos poder mutar `worker`. Para cada `worker`, imprimimos un mensaje que indica que esta instancia concreta de `Worker` se está apagando y, después, llamamos a `join` sobre el hilo de esa instancia de `Worker`. Si la llamada a `join` falla, usamos `unwrap` para que Rust entre en panic y se produzca un apagado no ordenado.

Este es el error que obtenemos al compilar este código:

```console
{{#include ../listings/ch21-web-server/listing-21-22/output.txt}}
```

El error nos dice que no podemos llamar a `join` porque solo tenemos un préstamo mutable de cada `worker` y `join` toma la propiedad de su argumento. Para resolver este problema, necesitamos mover el hilo fuera de la instancia de `Worker` que posee `thread`, de modo que `join` pueda consumir el hilo. Una forma de hacerlo es adoptar el mismo enfoque que en el listado 18-15. Si `Worker` contuviera un `Option<thread::JoinHandle<()>>`, podríamos llamar al método `take` sobre el `Option` para mover el valor fuera de la variante `Some` y dejar una variante `None` en su lugar. En otras palabras, un `Worker` en ejecución tendría una variante `Some` en `thread`, y cuando quisiéramos limpiar un `Worker`, reemplazaríamos `Some` por `None` para que el `Worker` no tuviera un hilo que ejecutar.

Sin embargo, la _única_ vez que esto surgiría sería al liberar el `Worker`. A cambio, tendríamos que lidiar con un `Option<thread::JoinHandle<()>>` en cualquier lugar donde accediéramos a `worker.thread`. En el código Rust idiomático se usa `Option` con bastante frecuencia, pero cuando te encuentras envolviendo en un `Option`, como solución provisional, algo que sabes que siempre estará presente, es una buena idea buscar enfoques alternativos que hagan tu código más limpio y menos propenso a errores.

En este caso, existe una alternativa mejor: el método `Vec::drain`. Acepta un parámetro de rango para especificar qué elementos eliminar del vector y devuelve un iterador de esos elementos. Si le pasas la sintaxis de rango `..`, eliminará *todos* los valores del vector.

Así que necesitamos actualizar la implementación de `drop` de `ThreadPool` de esta forma:

<Listing file-name="src/lib.rs">

```rust
{{#rustdoc_include ../listings/ch21-web-server/no-listing-04-update-drop-definition/src/lib.rs:here}}
```

</Listing>

Esto resuelve el error del compilador y no requiere ningún otro cambio en nuestro código. Ten en cuenta que, como se puede llamar a `drop` cuando se produce un panic, la llamada a `unwrap` también podría provocar un panic y causar un doble panic, lo que aborta el programa de inmediato e interrumpe cualquier limpieza en curso. Para un programa de ejemplo no está mal, pero no se recomienda en código de producción.

### Indicar a los hilos que dejen de escuchar trabajos {#signaling-to-the-threads-to-stop-listening-for-jobs}

Con todos los cambios que hemos hecho, nuestro código compila sin advertencias. Sin embargo, la mala noticia es que este código todavía no funciona como queremos. La clave está en la lógica de las clausuras que los hilos de las instancias de `Worker` ejecutan: por el momento, llamamos a `join`, pero eso no apagará los hilos, porque hacen `loop` indefinidamente buscando trabajos. Si intentamos liberar nuestro `ThreadPool` con la implementación actual de `drop`, el hilo principal se bloqueará para siempre, esperando a que termine el primer hilo.

Para solucionar este problema, necesitaremos un cambio en la implementación de `drop` de `ThreadPool` y después un cambio en el bucle de `Worker`.

Primero, cambiaremos la implementación de `drop` de `ThreadPool` para liberar `sender` explícitamente antes de esperar a que terminen los hilos. El listado 21-23 muestra los cambios en `ThreadPool` para liberar `sender` explícitamente. A diferencia de lo que ocurre con el hilo, aquí _sí_ necesitamos usar un `Option` para poder mover `sender` fuera de `ThreadPool` con `Option::take`.

<Listing number="21-23" file-name="src/lib.rs" caption="Liberar `sender` explícitamente antes de esperar a que terminen los hilos de `Worker`">

```rust,noplayground,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-23/src/lib.rs:here}}
```

</Listing>

Liberar `sender` cierra el canal, lo que indica que no se enviarán más mensajes. Cuando eso ocurre, todas las llamadas a `recv` que las instancias de `Worker` hacen en el bucle infinito devolverán un error. En el listado 21-24, cambiamos el bucle de `Worker` para que termine de forma ordenada en ese caso, lo que significa que los hilos terminarán cuando la implementación de `drop` de `ThreadPool` llame a `join` sobre ellos.

<Listing number="21-24" file-name="src/lib.rs" caption="Salir explícitamente del bucle cuando `recv` devuelve un error">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-24/src/lib.rs:here}}
```

</Listing>

Para ver este código en acción, modifiquemos `main` para que acepte solo dos solicitudes antes de apagar el servidor de forma ordenada, como se muestra en el listado 21-25.

<Listing number="21-25" file-name="src/main.rs" caption="Apagar el servidor después de atender dos solicitudes, saliendo del bucle">

```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/listing-21-25/src/main.rs:here}}
```

</Listing>

No querrías que un servidor web real se apagara después de atender solo dos solicitudes. Este código solo demuestra que el apagado ordenado y la limpieza funcionan correctamente.

El método `take` está definido en el trait `Iterator` y limita la iteración a los dos primeros elementos como máximo. El `ThreadPool` saldrá del ámbito al final de `main`, y se ejecutará la implementación de `drop`.

Inicia el servidor con `cargo run` y haz tres solicitudes. La tercera solicitud debería dar un error y, en tu terminal, deberías ver una salida similar a esta:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-25
cargo run
curl http://127.0.0.1:7878
curl http://127.0.0.1:7878
curl http://127.0.0.1:7878
third request will error because server will have shut down
copy output below
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.41s
     Running `target/debug/hello`
Worker 0 got a job; executing.
Shutting down.
Shutting down worker 0
Worker 3 got a job; executing.
Worker 1 disconnected; shutting down.
Worker 2 disconnected; shutting down.
Worker 3 disconnected; shutting down.
Worker 0 disconnected; shutting down.
Shutting down worker 1
Shutting down worker 2
Shutting down worker 3
```

Es posible que veas un orden distinto de los identificadores de `Worker` y de los mensajes impresos. Podemos ver cómo funciona este código a partir de los mensajes: las instancias de `Worker` 0 y 3 recibieron las dos primeras solicitudes. El servidor dejó de aceptar conexiones después de la segunda conexión, y la implementación de `Drop` en `ThreadPool` comienza a ejecutarse antes de que `Worker 3` empiece siquiera su trabajo. Liberar `sender` desconecta todas las instancias de `Worker` y les indica que se apaguen. Cada instancia de `Worker` imprime un mensaje cuando se desconecta y, después, el grupo de hilos llama a `join` para esperar a que termine cada hilo de `Worker`.

Fíjate en un aspecto interesante de esta ejecución concreta: `ThreadPool` liberó el `sender` y, antes de que ningún `Worker` hubiera recibido un error, intentamos unir el hilo de `Worker 0`. `Worker 0` aún no había recibido un error de `recv`, así que el hilo principal se bloqueó, esperando a que `Worker 0` terminara. Mientras tanto, `Worker 3` recibió un trabajo y después todos los hilos recibieron un error. Cuando `Worker 0` terminó, el hilo principal esperó a que terminaran el resto de las instancias de `Worker`. En ese momento, todas habían salido de sus bucles y se habían detenido.

¡Enhorabuena! Hemos completado nuestro proyecto; tenemos un servidor web básico que usa un grupo de hilos para responder de forma asíncrona. Podemos realizar un apagado ordenado del servidor, que limpia todos los hilos del grupo.

Aquí tienes el código completo como referencia:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/no-listing-07-final-code/src/main.rs}}
```

</Listing>

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-07-final-code/src/lib.rs}}
```

</Listing>

¡Podríamos hacer más! Si quieres seguir mejorando este proyecto, aquí tienes algunas ideas:

- Añadir más documentación a `ThreadPool` y sus métodos públicos.
- Añadir pruebas de la funcionalidad de la biblioteca.
- Cambiar las llamadas a `unwrap` por un manejo de errores más robusto.
- Usar `ThreadPool` para realizar alguna tarea distinta de atender solicitudes web.
- Buscar un crate de grupo de hilos en [crates.io](https://crates.io/) e implementar un servidor web similar usando ese crate en su lugar. Después, comparar su API y su robustez con las del grupo de hilos que implementamos.

## Resumen {#summary}

¡Bien hecho! ¡Has llegado al final del libro! Queremos agradecerte que nos hayas acompañado en este recorrido por Rust. Ahora estás preparado para implementar tus propios proyectos en Rust y ayudar con los proyectos de otras personas. Ten en cuenta que hay una comunidad acogedora de otros Rustaceans a quienes les encantará ayudarte con cualquier desafío que encuentres en tu camino con Rust.
