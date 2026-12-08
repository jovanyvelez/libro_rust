<!-- Old headings. Do not remove or links may break. -->

<a id="comparing-performance-loops-vs-iterators"></a>

## Rendimiento en bucles frente a iteradores {#performance-in-loops-vs-iterators}

Para determinar si usar bucles o iteradores, necesitas saber qué implementación
es más rápida: la versión de la función `search` con un bucle `for` explícito o
la versión con iteradores.

Ejecutamos una prueba de rendimiento cargando todo el contenido de _The
Adventures of Sherlock Holmes_ de Sir Arthur Conan Doyle en una `String` y
buscando la palabra _the_ en el contenido. Estos son los resultados de la prueba
de rendimiento sobre la versión de `search` que usa el bucle `for` y la versión
que usa iteradores:

```text
test bench_search_for  ... bench:  19,620,300 ns/iter (+/- 915,700)
test bench_search_iter ... bench:  19,234,900 ns/iter (+/- 657,200)
```

¡Las dos implementaciones tienen un rendimiento similar! No explicaremos aquí el
código de la prueba de rendimiento porque el objetivo no es demostrar que las
dos versiones son equivalentes, sino tener una idea general de cómo se comparan
estas dos implementaciones en cuanto a rendimiento.

Para una prueba de rendimiento más completa, deberías probar con varios textos
de distintos tamaños como `contents`, distintas palabras y palabras de distintas
longitudes como `query`, y todo tipo de variaciones adicionales. La idea es
esta: los iteradores, aunque son una abstracción de alto nivel, se compilan
aproximadamente en el mismo código que si hubieras escrito el código de más bajo
nivel tú mismo. Los iteradores son una de las _abstracciones de coste cero_ de
Rust, lo que significa que usar la abstracción no impone ninguna sobrecarga
adicional en tiempo de ejecución. Esto es análogo a cómo Bjarne Stroustrup, el
diseñador e implementador original de C++, define el principio de sobrecarga
cero en su conferencia magistral de ETAPS de 2012 «Foundations of C++»:

> En general, las implementaciones de C++ obedecen al principio de sobrecarga
> cero: lo que no usas, no lo pagas. Y, además: lo que usas, no podrías
> escribirlo mejor a mano.

En muchos casos, el código Rust que usa iteradores se compila en el mismo código
ensamblador que escribirías a mano. Se aplican optimizaciones como el
desenrollado de bucles y la eliminación de la comprobación de límites en el
acceso a arrays, lo que hace que el código resultante sea extremadamente
eficiente. Ahora que lo sabes, ¡puedes usar iteradores y clausuras sin miedo!
Hacen que el código parezca de un nivel más alto, pero no imponen por ello una
penalización de rendimiento en tiempo de ejecución.

## Resumen {#summary}

Las clausuras y los iteradores son características de Rust inspiradas en ideas
de los lenguajes de programación funcional. Contribuyen a la capacidad de Rust
de expresar con claridad ideas de alto nivel con un rendimiento de bajo nivel.
Las implementaciones de clausuras e iteradores hacen que el rendimiento en
tiempo de ejecución no se vea afectado. Esto forma parte del objetivo de Rust de
esforzarse por proporcionar abstracciones de coste cero.

Ahora que hemos mejorado la expresividad de nuestro proyecto de E/S, veamos
algunas características más de `cargo` que nos ayudarán a compartir el proyecto
con el mundo.
