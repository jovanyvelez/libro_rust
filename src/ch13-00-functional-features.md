# Características de lenguajes funcionales: iteradores y clausuras {#functional-language-features-iterators-and-closures}

El diseño de Rust se ha inspirado en muchos lenguajes y técnicas existentes, y
una influencia significativa es la _programación funcional_. Programar con un
estilo funcional a menudo implica usar funciones como valores, pasándolas como
argumentos, devolviéndolas desde otras funciones, asignándolas a variables para
ejecutarlas más tarde, etcétera.

En este capítulo no debatiremos qué es o no es la programación funcional, sino
que analizaremos algunas características de Rust que se parecen a las de muchos
lenguajes a los que a menudo se califica de funcionales.

Concretamente, veremos:

- _Clausuras_, una construcción similar a una función que puedes almacenar en
  una variable
- _Iteradores_, una forma de procesar una serie de elementos
- Cómo usar clausuras e iteradores para mejorar el proyecto de E/S del capítulo
  12
- El rendimiento de las clausuras y los iteradores (alerta de spoiler: ¡son más
  rápidos de lo que podrías pensar!)

Ya hemos visto otras características de Rust, como la coincidencia de patrones y
las enumeraciones, que también reciben influencia del estilo funcional. Dominar
las clausuras y los iteradores es una parte importante de escribir código Rust
rápido e idiomático, así que dedicaremos este capítulo completo a ellas.
