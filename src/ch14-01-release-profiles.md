## Personalizar compilaciones con perfiles de compilación {#customizing-builds-with-release-profiles}

En Rust, los _perfiles de compilación_ (*release profiles*) son perfiles
predefinidos y personalizables con configuraciones distintas que permiten a
quien programa tener más control sobre diversas opciones para compilar código.
Cada perfil se configura de forma independiente de los demás.

Cargo tiene dos perfiles principales: el perfil `dev` que Cargo usa al ejecutar
`cargo build`, y el perfil `release` que Cargo usa al ejecutar `cargo build
--release`. El perfil `dev` está definido con buenos valores predeterminados
para el desarrollo, y el perfil `release` tiene buenos valores predeterminados
para las compilaciones de release.

Estos nombres de perfil quizá te resulten familiares por la salida de tus
compilaciones:

<!-- manual-regeneration
anywhere, run:
cargo build
cargo build --release
and ensure output below is accurate
-->

```console
$ cargo build
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.00s
$ cargo build --release
    Finished `release` profile [optimized] target(s) in 0.32s
```

`dev` y `release` son los dos perfiles distintos que usa el compilador.

Cargo tiene configuraciones predeterminadas para cada uno de los perfiles, que
se aplican cuando no has añadido explícitamente ninguna sección `[profile.*]`
en el archivo _Cargo.toml_ del proyecto. Al añadir secciones `[profile.*]` para
cualquier perfil que quieras personalizar, sobrescribes cualquier subconjunto
de la configuración predeterminada. Por ejemplo, estos son los valores
predeterminados de la opción `opt-level` para los perfiles `dev` y `release`:

<span class="filename">Archivo: Cargo.toml</span>

```toml
[profile.dev]
opt-level = 0

[profile.release]
opt-level = 3
```

La opción `opt-level` controla la cantidad de optimizaciones que Rust aplicará
a tu código, en un rango de 0 a 3. Aplicar más optimizaciones prolonga el
tiempo de compilación, así que, si estás en desarrollo y compilas tu código con
frecuencia, querrás menos optimizaciones para compilar más rápido, incluso si
el código resultante se ejecuta más lentamente. Por lo tanto, el `opt-level`
predeterminado para `dev` es `0`. Cuando estés listo para publicar tu código,
lo mejor es dedicar más tiempo a compilar. Solo compilarás con el perfil
release una vez, pero ejecutarás el programa compilado muchas veces, así que el
perfil release sacrifica un tiempo de compilación más largo a cambio de código
que se ejecuta más rápido. Por eso el `opt-level` predeterminado del perfil
`release` es `3`.

Puedes sobrescribir una configuración predeterminada añadiendo un valor
distinto en _Cargo.toml_. Por ejemplo, si queremos usar el nivel de
optimización 1 en el perfil de desarrollo, podemos añadir estas dos líneas al
archivo _Cargo.toml_ de nuestro proyecto:

<span class="filename">Archivo: Cargo.toml</span>

```toml
[profile.dev]
opt-level = 1
```

Este código sobrescribe la configuración predeterminada de `0`. Ahora, cuando
ejecutemos `cargo build`, Cargo usará los valores predeterminados del perfil
`dev` además de nuestra personalización de `opt-level`. Como establecimos
`opt-level` en `1`, Cargo aplicará más optimizaciones que de forma
predeterminada, pero no tantas como en una compilación de release.

Para consultar la lista completa de opciones de configuración y valores
predeterminados de cada perfil, consulta [la documentación de
Cargo](https://doc.rust-lang.org/cargo/reference/profiles.html).
