# Patrones y coincidencia {#patterns-and-matching}

Los patrones son una sintaxis especial de Rust para comparar con la estructura
de los tipos, tanto complejos como simples. Usar patrones junto con expresiones
`match` y otras construcciones te da más control sobre el flujo de control de un
programa. Un patrón consta de alguna combinación de los siguientes elementos:

- Literales
- Arrays, enumeraciones, estructuras o tuplas desestructurados
- Variables
- Comodines
- Marcadores de posición

Algunos ejemplos de patrones son `x`, `(a, 3)` y `Some(Color::Red)`. En los
contextos en los que los patrones son válidos, estos componentes describen la
forma de los datos. Nuestro programa compara entonces los valores con los
patrones para determinar si tienen la forma de datos correcta para seguir
ejecutando una parte concreta del código.

Para usar un patrón, lo comparamos con algún valor. Si el patrón coincide con el
valor, usamos las partes del valor en nuestro código. Recuerda las expresiones
`match` del capítulo 6 que usaban patrones, como el ejemplo de la máquina
clasificadora de monedas. Si el valor encaja en la forma del patrón, podemos usar
las partes nombradas. Si no encaja, el código asociado al patrón no se ejecutará.

Este capítulo es una referencia sobre todo lo relacionado con los patrones.
Veremos los lugares válidos para usar patrones, la diferencia entre los patrones
refutables e irrefutables y los distintos tipos de sintaxis de patrones que
puedes encontrar. Al final del capítulo, sabrás cómo usar patrones para expresar
muchos conceptos de forma clara.
