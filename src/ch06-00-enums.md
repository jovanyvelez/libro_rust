# Enumeraciones y coincidencia de patrones {#enums-and-pattern-matching}

En este capítulo veremos las enumeraciones, también llamadas _enums_. Las
enumeraciones te permiten definir un tipo enumerando sus posibles variantes.
Primero definiremos y usaremos una enumeración para mostrar cómo puede
codificar significado junto con datos. Después exploraremos una enumeración
especialmente útil, llamada `Option`, que expresa que un valor puede ser algo o
nada. Luego veremos cómo la coincidencia de patrones en la expresión `match`
facilita ejecutar código distinto para valores distintos de una enumeración.
Por último, veremos cómo la construcción `if let` es otro modismo cómodo y
conciso disponible para manejar enumeraciones en tu código.
