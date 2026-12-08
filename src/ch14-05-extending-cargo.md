## Extender Cargo con comandos personalizados {#extending-cargo-with-custom-commands}

Cargo está diseñado para que puedas extenderlo con nuevos subcomandos sin tener
que modificarlo. Si un binario de tu `$PATH` se llama `cargo-something`, puedes
ejecutarlo como si fuera un subcomando de Cargo ejecutando `cargo something`.
Los comandos personalizados de este tipo también aparecen cuando ejecutas
`cargo --list`. Poder usar `cargo install` para instalar extensiones y luego
ejecutarlas igual que las herramientas integradas de Cargo es un beneficio muy
conveniente del diseño de Cargo.

## Resumen {#summary}

Compartir código con Cargo y [crates.io](https://crates.io/)<!-- ignore --> es
parte de lo que hace que el ecosistema de Rust sea útil para muchas tareas
distintas. La biblioteca estándar de Rust es pequeña y estable, pero los crates
son fáciles de compartir, usar y mejorar según un calendario distinto del que
sigue el lenguaje. No dudes en compartir en [crates.io](https://crates.io/)<!-- ignore
--> el código que te resulte útil; ¡es probable que también le resulte útil a
otra persona!
