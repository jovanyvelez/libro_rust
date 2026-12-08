# Compatibilidad de herramientas y versiones

## Versiones fijadas del proyecto

| Herramienta | Versión | Uso |
|---|---|---|
| Rust | 1.99.1 | Compilación del libro y ejemplos |
| Cargo | 1.99.1 | Dependencias y pruebas |
| mdBook | 0.5.1 | Generación del sitio |
| Python | 3.10+ | Scripts de construcción y validación |
| Node.js | 20+ recomendado | Pruebas de navegador |
| Playwright | 1.65.2 | Pruebas de interacción |
| axe-core | 4.10.2 | Auditoría automatizada de accesibilidad |

## Edición experimental de Brown

| Componente | Versión / requisito | Estado en nuestro proyecto |
|---|---|---|
| Repositorio Brown | commit `88250e0392cef0622f318e35469108d68694c1f7` | Analizado, no adoptado como base |
| mdBook Brown | 0.5.2 | No compatible garantizado con nuestro 0.5.1 |
| Rust Brown | 1.90 | Nuestro texto usa 1.99.1 |
| mdbook-quiz | 0.5.0 | Evaluado, no integrado |
| Aquascope | 0.4.0 | Evaluado, no integrado |
| Toolchain Aquascope | `nightly-2026-05-01` + `rust-src`, `rustc-dev`, `llvm-tools-preview`, `miri` | No fijada en nuestro proyecto |
| pnpm | 6.7.0 en CI de Brown | No se usa en nuestro build |
| Node | 20 en CI de Brown | No es necesario para el piloto |

## Por qué no se integran las herramientas de Brown

### mdbook-quiz

- Requiere un binario preprocesador y un bundle React.
- Su interfaz está en inglés y no expone una opción de localización.
- Su esquema ofrece un `context` general, no feedback específico por distractor.
- El formato `Tracing` exige una UI compleja y difícil de hacer accesible sin rediseño.
- Nuestro piloto necesita feedback por opción, control de accesibilidad y mínimo peso.

### Aquascope

- Requiere una toolchain nightly con `rustc-dev`, `miri` y componentes internos del
  compilador.
- Es software de investigación con versiones y toolchains específicas.
- No es una dependencia estable para GitHub Pages ni para una construcción reproducible a
  largo plazo.
- La interfaz y las leyendas están en inglés.
- Se podría precalcular, pero antes hay que resolver la reproducibilidad, el tamaño y la
  licencia de los recursos generados.

Por eso el piloto usa visualizaciones estáticas propias y deja Aquascope como línea futura
condicionada.

## GitHub Pages

- El sitio es estático.
- No requiere runtime de servidor.
- La capa interactiva no usa red.
- La búsqueda y el playground base siguen siendo los de mdBook.
- El despliegue usa `actions/upload-pages-artifact` y `actions/deploy-pages`.

## Construcciones reproducibles

- `rust-toolchain` fija Rust 1.99.
- `book.toml` fija mdBook 0.5.1 en la documentación y en CI.
- `package-lock.json` fija las dependencias de pruebas.
- Los recursos interactivos son archivos del repositorio.
- No se descargan dependencias en tiempo de ejecución del lector.
