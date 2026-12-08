## Instalación {#installation}

El primer paso es instalar Rust. Descargaremos Rust mediante `rustup`, una
herramienta de línea de comandos para gestionar versiones de Rust y las
herramientas asociadas. Necesitarás una conexión a internet para la descarga.

> Nota: Si por algún motivo prefieres no usar `rustup`, consulta la página
> [Otros métodos de instalación de Rust][otherinstall] para ver más opciones.

Los siguientes pasos instalan la última versión estable del compilador de Rust.
Las garantías de estabilidad de Rust aseguran que todos los ejemplos del libro
que compilan seguirán compilando con versiones más recientes de Rust. La salida
puede variar ligeramente entre versiones, porque Rust suele mejorar los mensajes
de error y las advertencias. En otras palabras, cualquier versión estable más
reciente de Rust que instales con estos pasos debería funcionar como se espera
con el contenido de este libro.

> ### Notación de la línea de comandos {#command-line-notation}
>
> En este capítulo y a lo largo del libro mostraremos algunos comandos que se
> usan en la terminal. Las líneas que debes introducir en la terminal empiezan
> con `$`. No necesitas escribir el carácter `$`; es el indicador de la línea de
> comandos que se muestra para señalar el inicio de cada comando. Las líneas que
> no empiezan con `$` normalmente muestran la salida del comando anterior.
> Además, los ejemplos específicos de PowerShell usarán `>` en lugar de `$`.

### Instalar `rustup` en Linux o macOS {#installing-rustup-on-linux-or-macos}

Si usas Linux o macOS, abre una terminal e introduce el siguiente comando:

```console
$ curl --proto '=https' --tlsv1.2 https://sh.rustup.rs -sSf | sh
```

El comando descarga un script e inicia la instalación de la herramienta
`rustup`, que instala la última versión estable de Rust. Es posible que se te
solicite tu contraseña. Si la instalación se realiza correctamente, aparecerá la
siguiente línea:

```text
Rust is installed now. Great!
```

También necesitarás un _enlazador_ (*linker*), que es un programa que Rust usa
para combinar sus resultados compilados en un solo archivo. Es probable que ya
tengas uno. Si obtienes errores del enlazador, deberías instalar un compilador
de C, que normalmente incluye un enlazador. Un compilador de C también resulta
útil porque algunos paquetes comunes de Rust dependen de código C y necesitarán
uno.

En macOS, puedes obtener un compilador de C ejecutando:

```console
$ xcode-select --install
```

Quienes usan Linux generalmente deben instalar GCC o Clang, según la
documentación de su distribución. Por ejemplo, si usas Ubuntu, puedes instalar
el paquete `build-essential`.

### Instalar `rustup` en Windows {#installing-rustup-on-windows}

En Windows, ve a [https://www.rust-lang.org/tools/install][install]<!-- ignore
--> y sigue las instrucciones para instalar Rust. En algún momento de la
instalación se te pedirá que instales Visual Studio. Esto proporciona un
enlazador y las bibliotecas nativas necesarias para compilar programas. Si
necesitas más ayuda con este paso, consulta
[https://rust-lang.github.io/rustup/installation/windows-msvc.html][msvc]<!--
ignore -->.

El resto de este libro usa comandos que funcionan tanto en _cmd.exe_ como en
PowerShell. Si hay diferencias específicas, explicaremos cuál usar.

### Solución de problemas {#troubleshooting}

Para comprobar si Rust se ha instalado correctamente, abre un shell e introduce
esta línea:

```console
$ rustc --version
```

Deberías ver el número de versión, el hash del commit y la fecha del commit de
la última versión estable publicada, con el siguiente formato:

```text
rustc x.y.z (abcabcabc yyyy-mm-dd)
```

Si ves esta información, ¡has instalado Rust correctamente! Si no la ves,
comprueba que Rust esté en la variable de sistema `%PATH%`, así:

En Windows CMD, usa:

```console
> echo %PATH%
```

En PowerShell, usa:

```powershell
> echo $env:Path
```

En Linux y macOS, usa:

```console
$ echo $PATH
```

Si todo está correcto y Rust sigue sin funcionar, hay varios lugares donde puedes
obtener ayuda. Averigua cómo ponerte en contacto con otros Rustaceans (un apodo
un poco absurdo que nos ponemos a nosotros mismos) en [la página de la
comunidad][community].

### Actualizar y desinstalar {#updating-and-uninstalling}

Una vez instalado Rust mediante `rustup`, actualizar a una versión recién
publicada es sencillo. Desde tu shell, ejecuta el siguiente script de
actualización:

```console
$ rustup update
```

Para desinstalar Rust y `rustup`, ejecuta el siguiente script de desinstalación
desde tu shell:

```console
$ rustup self uninstall
```

<!-- Old headings. Do not remove or links may break. -->
<a id="local-documentation"></a>

### Leer la documentación local {#reading-the-local-documentation}

La instalación de Rust también incluye una copia local de la documentación para
que puedas leerla sin conexión. Ejecuta `rustup doc` para abrir la documentación
local en tu navegador.

Siempre que un tipo o una función de la biblioteca estándar no te resulten
familiares o no sepas cómo usarlos, ¡consulta la documentación de la interfaz de
programación de aplicaciones (API) para averiguarlo!

<!-- Old headings. Do not remove or links may break. -->
<a id="text-editors-and-integrated-development-environments"></a>

### Usar editores de texto e IDE {#using-text-editors-and-ides}

Este libro no hace suposiciones sobre las herramientas que usas para escribir
código Rust. ¡Casi cualquier editor de texto sirve! Sin embargo, muchos editores
de texto y entornos de desarrollo integrados (IDE) tienen soporte integrado para
Rust. Siempre puedes encontrar una lista bastante actualizada de editores e IDE
en [la página de herramientas][tools] del sitio web de Rust.

### Trabajar sin conexión con este libro {#working-offline-with-this-book}

En varios ejemplos usaremos paquetes de Rust que no forman parte de la
biblioteca estándar. Para seguir esos ejemplos, necesitarás una conexión a
internet o haber descargado esas dependencias de antemano. Para descargarlas de
antemano, puedes ejecutar los siguientes comandos. (Más adelante explicaremos en
detalle qué es `cargo` y qué hace cada uno de estos comandos).

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch02-00-guessing-game-tutorial.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

```console
$ cargo new get-dependencies
$ cd get-dependencies
$ cargo add rand@0.10.1 trpl@0.2.0
```

Esto almacenará en caché las descargas de esos paquetes, de modo que no tendrás
que descargarlas más tarde. Una vez ejecutado este comando, no necesitas
conservar la carpeta `get-dependencies`. Si has ejecutado este comando, puedes
usar la opción `--offline` con todos los comandos de `cargo` del resto del libro
para usar estas versiones en caché en lugar de intentar acceder a la red.

[otherinstall]: https://forge.rust-lang.org/infra/other-installation-methods.html
[install]: https://www.rust-lang.org/tools/install
[msvc]: https://rust-lang.github.io/rustup/installation/windows-msvc.html
[community]: https://www.rust-lang.org/community
[tools]: https://www.rust-lang.org/tools
