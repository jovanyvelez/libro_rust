## Apéndice G: Cómo se crea Rust y el «Rust nightly» {#appendix-g---how-rust-is-made-and-nightly-rust}

Este apéndice trata de cómo se crea Rust y de cómo eso te afecta como
desarrollador de Rust.

### Estabilidad sin estancamiento {#stability-without-stagnation}

Como lenguaje, a Rust le importa _mucho_ la estabilidad de tu código. Queremos
que Rust sea una base sólida sobre la que puedas construir, y si las cosas
cambiaran constantemente, eso sería imposible. Al mismo tiempo, si no podemos
experimentar con características nuevas, puede que no descubramos defectos
importantes hasta después de su publicación, cuando ya no podamos cambiar las
cosas.

Nuestra solución a este problema es lo que llamamos «estabilidad sin
estancamiento», y nuestro principio rector es este: nunca deberías tener que
temer actualizar a una versión nueva de Rust estable. Cada actualización debería
ser indolora, pero también debería traerte características nuevas, menos errores
y tiempos de compilación más rápidos.

### ¡Chucu, chucu! Canales de publicación y viajar en los trenes {#choo-choo-release-channels-and-riding-the-trains}

El desarrollo de Rust funciona con un _horario de trenes_. Es decir, todo el
desarrollo se realiza en la rama principal del repositorio de Rust. Las
publicaciones siguen un modelo de tren de publicaciones de software, que han
usado Cisco IOS y otros proyectos de software. Hay tres _canales de publicación_
para Rust:

- Nightly
- Beta
- Stable

La mayoría de quienes desarrollan con Rust usan principalmente el canal estable,
pero quienes quieren probar características nuevas experimentales pueden usar
nightly o beta.

Aquí tienes un ejemplo de cómo funciona el proceso de desarrollo y publicación:
supongamos que el equipo de Rust está trabajando en la publicación de Rust 1.5.
Esa publicación ocurrió en diciembre de 2015, pero nos proporcionará números de
versión realistas. Se añade una característica nueva a Rust: un commit nuevo
llega a la rama principal. Cada noche se produce una versión nightly nueva de
Rust. Cada día es un día de publicación, y nuestras herramientas de
infraestructura de publicación crean estas versiones automáticamente. Así que,
con el paso del tiempo, nuestras publicaciones se ven así, una vez por noche:

```text
nightly: * - - * - - *
```

¡Cada seis semanas llega el momento de preparar una publicación nueva! La rama
`beta` del repositorio de Rust se bifurca de la rama principal que usa nightly.
Ahora hay dos publicaciones:

```text
nightly: * - - * - - *
                     |
beta:                *
```

La mayoría de quienes usan Rust no usan las publicaciones beta de forma activa,
pero prueban contra beta en su sistema de CI para ayudar a Rust a descubrir
posibles regresiones. Mientras tanto, sigue habiendo una publicación nightly
cada noche:

```text
nightly: * - - * - - * - - * - - *
                     |
beta:                *
```

Supongamos que se encuentra una regresión. ¡Qué suerte que tuvimos tiempo para
probar la publicación beta antes de que la regresión se colara en una publicación
estable! La corrección se aplica a la rama principal, de modo que nightly queda
corregido, y después la corrección se traslada a la rama `beta`, y se produce una
publicación nueva de beta:

```text
nightly: * - - * - - * - - * - - * - - *
                     |
beta:                * - - - - - - - - *
```

¡Seis semanas después de crear la primera beta, llega el momento de una
publicación estable! La rama `stable` se produce a partir de la rama `beta`:

```text
nightly: * - - * - - * - - * - - * - - * - * - *
                     |
beta:                * - - - - - - - - *
                                       |
stable:                                *
```

¡Hurra! ¡Rust 1.5 está terminado! Sin embargo, hemos olvidado una cosa: como han
pasado las seis semanas, también necesitamos una beta nueva de la _siguiente_
versión de Rust, la 1.6. Así que, después de que `stable` se bifurque de `beta`,
la siguiente versión de `beta` se bifurca de `nightly` de nuevo:

```text
nightly: * - - * - - * - - * - - * - - * - * - *
                     |                         |
beta:                * - - - - - - - - *       *
                                       |
stable:                                *
```

Esto se llama «modelo de tren» porque cada seis semanas una publicación «sale de
la estación», pero todavía tiene que hacer un viaje por el canal beta antes de
llegar como publicación estable.

Rust publica cada seis semanas, como un reloj. Si conoces la fecha de una
publicación de Rust, puedes conocer la fecha de la siguiente: seis semanas
después. Un aspecto agradable de tener publicaciones programadas cada seis
semanas es que el siguiente tren llegará pronto. Si una característica se pierde
una publicación concreta, no hay por qué preocuparse: ¡habrá otra en poco tiempo!
Esto ayuda a reducir la presión para colar características posiblemente sin
pulir cerca de la fecha límite de publicación.

Gracias a este proceso, siempre puedes probar la siguiente compilación de Rust y
comprobar por ti mismo que es fácil actualizar: si una publicación beta no
funciona como se espera, ¡puedes informar al equipo y conseguir que se corrija
antes de la siguiente publicación estable! Las roturas en una publicación beta son
relativamente raras, pero `rustc` sigue siendo un programa, y los errores existen.

### Tiempo de mantenimiento {#maintenance-time}

El proyecto Rust da soporte a la versión estable más reciente. Cuando se publica
una versión estable nueva, la versión anterior llega a su fin de vida (EOL).
Esto significa que cada versión recibe soporte durante seis semanas.

### Características inestables {#unstable-features}

Hay un detalle más en este modelo de publicación: las características inestables.
Rust usa una técnica llamada «flags de característica» para determinar qué
características están habilitadas en una publicación determinada. Si una
característica nueva está en desarrollo activo, llega a la rama principal y, por
lo tanto, a nightly, pero detrás de un _flag de característica_. Si tú, como
usuario, deseas probar la característica en desarrollo, puedes hacerlo, pero
debes usar una publicación nightly de Rust y anotar tu código fuente con el flag
adecuado para optar por ella.

Si usas una publicación beta o estable de Rust, no puedes usar ningún flag de
característica. Esta es la clave que nos permite obtener uso práctico de las
características nuevas antes de declararlas estables para siempre. Quienes desean
optar por la vanguardia pueden hacerlo, y quienes quieren una experiencia sólida
pueden quedarse con stable y saber que su código no se romperá. Estabilidad sin
estancamiento.

Este libro solo contiene información sobre características estables, ya que las
características en desarrollo todavía están cambiando y seguramente serán
distintas entre el momento en que se escribió este libro y el momento en que se
habiliten en las compilaciones estables. Puedes encontrar documentación sobre las
características exclusivas de nightly en línea.

### Rustup y el papel de Rust nightly {#rustup-and-the-role-of-rust-nightly}

Rustup facilita el cambio entre distintos canales de publicación de Rust, de
forma global o por proyecto. De forma predeterminada, tendrás instalado Rust
estable. Para instalar nightly, por ejemplo:

```console
$ rustup toolchain install nightly
```

También puedes ver todas las _toolchains_ (publicaciones de Rust y componentes
asociados) que tienes instaladas con `rustup`. Aquí tienes un ejemplo en la
computadora Windows de uno de los autores:

```powershell
> rustup toolchain list
stable-x86_64-pc-windows-msvc (default)
beta-x86_64-pc-windows-msvc
nightly-x86_64-pc-windows-msvc
```

Como puedes ver, la toolchain estable es la predeterminada. La mayoría de quienes
usan Rust usan stable la mayor parte del tiempo. Puede que quieras usar stable la
mayoría del tiempo, pero usar nightly en un proyecto concreto porque te interesa
una característica de vanguardia. Para ello, puedes usar `rustup override` en el
directorio de ese proyecto para establecer la toolchain nightly como la que
`rustup` debe usar cuando estés en ese directorio:

```console
$ cd ~/projects/needs-nightly
$ rustup override set nightly
```

Ahora, cada vez que llames a `rustc` o `cargo` dentro de
_~/projects/needs-nightly_, `rustup` se asegurará de que estés usando Rust
nightly, en lugar de tu Rust estable predeterminado. ¡Esto resulta muy útil
cuando tienes muchos proyectos de Rust!

### El proceso RFC y los equipos {#the-rfc-process-and-teams}

Entonces, ¿cómo te enteras de estas características nuevas? El modelo de
desarrollo de Rust sigue un _proceso de solicitud de comentarios (RFC)_. Si
quieres una mejora en Rust, puedes escribir una propuesta llamada RFC.

Cualquiera puede escribir RFC para mejorar Rust, y el equipo de Rust, compuesto
por muchos subequipos temáticos, revisa y debate las propuestas. Hay una lista
completa de los equipos [en el sitio web de Rust](https://www.rust-lang.org/governance),
que incluye equipos para cada área del proyecto: diseño del lenguaje,
implementación del compilador, infraestructura, documentación y más. El equipo
adecuado lee la propuesta y los comentarios, escribe algunos comentarios propios
y, finalmente, se llega a un consenso para aceptar o rechazar la característica.

Si se acepta la característica, se abre una incidencia en el repositorio de Rust
y alguien puede implementarla. ¡Es muy posible que la persona que la implementa
no sea la misma que propuso la característica en primer lugar! Cuando la
implementación está lista, llega a la rama principal detrás de una compuerta de
característica, como explicamos en la sección [«Características
inestables»](#unstable-features)<!-- ignore -->.

Después de un tiempo, una vez que quienes desarrollan Rust y usan publicaciones
nightly han podido probar la característica nueva, los miembros del equipo
debaten la característica, cómo ha funcionado en nightly, y deciden si debe
llegar a Rust estable o no. Si la decisión es seguir adelante, se elimina la
compuerta de característica y ¡la característica pasa a considerarse estable!
Viaja en los trenes hasta una nueva publicación estable de Rust.
