# Registro de decisiones

## ADR-001 — Una sola fuente con capa interactiva inyectada

**Contexto:** se necesitan edición clásica e interactiva sin duplicar el libro.

**Decisión:** mantener `src/` intacto y añadir una capa HTML opcional mediante un
preprocesador local de mdBook.

**Consecuencias:** URLs estables, una sola traducción, menor coste de sincronización; el HTML
adicional viaja en los capítulos del piloto y el lector debe activar el modo.

**Alternativas descartadas:** duplicar `src/`, mantener dos ramas completas o convertirlo en
una SPA.

## ADR-002 — Modo interactivo oculto por defecto

**Contexto:** la experiencia clásica no debe deteriorarse y el lector debe poder leer sin
interrupciones.

**Decisión:** la capa empieza oculta; un botón persistente la activa.

**Consecuencias:** la lectura clásica no cambia; descubrir las actividades requiere un paso
explícito; el HTML adicional se descarga aunque no se active.

## ADR-003 — Cuestionarios propios en lugar de mdbook-quiz

**Contexto:** se necesita feedback específico por error y localización completa.

**Decisión:** HTML estático + JavaScript sin dependencias, con datos en atributos y
validación Python.

**Consecuencias:** control total del español, la accesibilidad y el feedback; hay que
mantener el motor y las pruebas.

**Alternativas descartadas:** forkear mdbook-quiz o aceptar su UI inglesa y su feedback
genérico.

## ADR-004 — Visualizaciones estáticas en lugar de Aquascope

**Contexto:** Aquascope requiere toolchain nightly, Miri y componentes de compilador.

**Decisión:** diagramas estáticos por pasos para el piloto, con descripción textual.

**Consecuencias:** reproducibilidad y accesibilidad; menor expresividad que Aquascope.

**Línea futura:** evaluar visualizaciones precalculadas con una cadena fijada.

## ADR-005 — Progreso solo en localStorage

**Contexto:** se quiere seguimiento personal sin cuentas ni servicios.

**Decisión:** guardar capítulos, quizzes, intentos y última visita en el navegador.

**Consecuencias:** privacidad y simplicidad; el progreso no se sincroniza entre dispositivos.
Se ofrece exportación y restablecimiento.

## ADR-006 — Sin telemetría ni feedback remoto

**Contexto:** Brown incluye telemetría y feedback; nuestros principios lo prohíben.

**Decisión:** no incluir ninguna recogida de datos.

**Consecuencias:** no se pueden analizar errores de estudiantes de forma agregada; se
prioriza la privacidad.

## ADR-007 — Sin encabezados HTML en la capa

**Contexto:** `check_anchors.py` compara los encabezados construidos con los del original.

**Decisión:** usar `role="heading"` en la capa, nunca `<h1>`…`<h6>`.

**Consecuencias:** las anclas originales no cambian; la jerarquía visual sigue siendo
accesible.

## ADR-008 — Pruebas Playwright y axe-core

**Contexto:** una construcción correcta no garantiza que la interacción funcione.

**Decisión:** pruebas de navegador para modo, quizzes, visualizaciones, persistencia, teclado,
móvil, modo sin JavaScript y peticiones externas; axe para la capa.

**Consecuencias:** mayor confianza y coste de CI; no sustituye una prueba con usuarios ni con
lectores de pantalla reales.

## ADR-009 — No sustituir el capítulo de propiedad de Brown

**Contexto:** Brown reescribe la explicación oficial con un modelo de seguridad y permisos.

**Decisión:** conservar el texto oficial y añadir una profundización opcional marcada.

**Consecuencias:** fidelidad y sincronización; la explicación adicional no reemplaza la
secuencia oficial.

## ADR-010 — Correcciones de accesibilidad del tema base

**Contexto:** axe detectó problemas heredados del tema de mdBook y del preprocesador de notas: `aria-role`, `aria-expanded` en un `label`, código desplazable no enfocable y un objetivo táctil pequeño.

**Decisión:** corregir de forma mínima y local: `role="note"`, rol de botón y teclado para la barra lateral, foco en bloques de código desplazables y altura mínima del enlace activo.

**Consecuencias:** las páginas con capa de esa fase pasan axe; se reduce la deuda de accesibilidad sin tocar el contenido. No se declara conformidad WCAG completa.

## ADR-011 — Finalización verificable de la salida HTML

**Contexto:** mdBook registra los recursos adicionales globalmente y reúne el contenido
procesado en `print.html`. Ocultar los suplementos con CSS no los elimina de ese documento.

**Decisión:** los scripts de construcción y CI ejecutan `finalize_interactive.py` tras
mdBook. El preprocesador delimita los suplementos con comentarios; la finalización los
retira de impresión y elimina las referencias a recursos interactivos fuera del piloto.
La variante estrictamente clásica elimina además esos recursos generados. Los estilos de
accesibilidad se mantienen separados en `a11y.css`.

**Consecuencias:** `mdbook build` aislado es una salida intermedia, no publicable.
El validador inspecciona el directorio indicado y el HTML generado. Playwright reconstruye
ambas variantes y usa servidores propios sin reutilización.

## ADR-012 — Sincronización por delta y publicación desde `interactive`

**Contexto:** el historial de traducción no acredita ascendencia común con upstream;
la fusión automática no es una estrategia segura. El despliegue manual con
`workflow_dispatch` añadía un paso frágil y repetía fallos de CI difíciles de reproducir.

**Decisión:** comparar dos SHA oficiales mediante `sync-upstream.sh` sin cambiar ramas ni
fusionar. Aplicar manualmente el delta sobre la traducción. Pages despliega automáticamente
cada push a `interactive`; `main` se conserva como línea histórica clásica. El workflow
ejecuta construcción, estructura, ejemplos y validación de la capa como pasos bloqueantes;
las pruebas de navegador se conservan como diagnóstico y suben un artefacto si fallan.

**Consecuencias:** `interactive` es la fuente de publicación y `main` no recibe los cambios
automáticamente. La sincronización sigue requiriendo revisión humana y SHA explícitos. No
se realizan pushes ni cambios remotos sin autorización del responsable.

## ADR-013 — Comprobación sin ejecución y sin predicción fingida

**Contexto:** mdBook convierte por defecto los bloques `language-rust` en playground, lo que
añade una integración externa no declarada y permite resolver un cuestionario ejecutando el
código. En el piloto original la capa se inyectaba al final del capítulo, cuando la
explicación clásica ya revelaba el resultado; ADR-014 sitúa después las actividades junto
al concepto.

**Decisión:** todos los bloques Rust de la capa usan `noplayground`; el validador rechaza un
`pre.playground` generado dentro de los marcadores. Los cuestionarios se etiquetan como
comprobación, no como predicción genuina. Se bloquean los radios después de responder y el
feedback específico del error se muestra antes de la explicación general.

**Consecuencias:** la capa no ejecuta código ni requiere el servicio del playground. La
anticipación se reserva para casos nuevos; las actividades intercaladas de ADR-014 no
convierten todas las preguntas en predicciones previas a la explicación.

## ADR-014 — Actividades junto al contenido clásico

Los suplementos declaran su ubicación por ancla en `interactive/`. El preprocesador
usa encabezados con IDs explícitos y conserva el contenido original. Los fragmentos
siguen delimitados para que impresión los pueda retirar. La portada nueva presenta las
dos ediciones y solo carga el CSS de la capa, no su JavaScript.
Se conserva la decisión de ADR-013 de evitar la ejecución externa: la predicción se usa
solo ante un caso nuevo. La extensión de tiempos de vida reutiliza los mismos componentes
y conserva los identificadores de progreso anteriores.

## ADR-015 — Portada única y selector de edición

**Contexto:** la raíz era la página de título clásica y el aviso interactivo se añadía
dentro de ella. Se necesitaba una portada que explicara las dos experiencias sin duplicar
el libro ni crear una tercera aplicación.

**Decisión:** `src/index.md` es un marcador mínimo en el `SUMMARY`; el preprocesador lo
sustituye por `interactive/portada.html` en la edición interactiva. En la variante clásica
se elimina esa entrada del libro, de modo que `/clasico/` conserva su página de título.
El selector permanente se inserta en el HTML final con enlaces estáticos a la página
equivalente; `theme/edition.js` añade el ancla actual y no toca el progreso. Los metadatos
se generan después con `finalize_site.py`.

**Consecuencias:** la URL raíz sigue siendo la entrada del sitio y todas las URLs de
capítulos se conservan. La portada no es una aplicación aparte. La edición clásica no
carga la portada nueva ni el JavaScript de la capa. Si se añade una página sin equivalente,
el selector apunta a la portada de la otra edición.

## ADR-016 — Metadatos sin canibalizar ediciones

**Contexto:** las dos ediciones comparten la traducción y podían competir como contenido
duplicado en los buscadores.

**Decisión:** ambas ediciones se indexan con título y descripción propios; cada una declara
un canónico autorreferente y enlaza a la otra con `rel="alternate"`. Se generan Open Graph,
`sitemap.xml` y `robots.txt`. `print.html` y `404.html` no se indexan. No se añaden
servicios de analítica ni herramientas comerciales de SEO.

**Consecuencias:** no se excluye una edición completa de los buscadores. La estrategia se
puede revisar si los datos de indexación muestran canibalización; cualquier cambio debe
mantener las URLs clásicas y registrarse aquí.

## ADR-017 — Cobertura de Brown por lotes verificables

**Contexto:** el banco de Brown tiene 222 preguntas con dependencias de Aquascope, secciones
propias y distinto nivel de encaje con la secuencia oficial. Integrar todo de golpe sin
revisión habría degradado la calidad o inflado la cobertura.

**Decisión:** completar el capítulo 3 (20/20) y añadir una selección editorial de los
capítulos 4 y 10. Cada adaptación conserva archivo, revisión e ID de origen. Las preguntas
de Aquascope se excluyen en lugar de convertirse en versiones inferiores. Las secciones
propias de Brown y la demostración se excluyen con motivo. El estado de cada pregunta vive
en `data/brown-quiz-inventory.json`.

**Consecuencias:** la cobertura integrada es 30/222 y se declara como parcial. Las 142
pendientes y 49 exclusiones son visibles y filtrables. Ampliar la cobertura exige un lote
nuevo con traducción, contexto y validación con `rustc`.

## ADR-018 — Recurso de compilación y anatomía de diagnósticos

**Contexto:** el capítulo 1 explica `rustc` y Cargo, pero presupone que el lector ya
entiende qué es compilar, enlazar y ejecutar. La guía de errores existente explicaba
fichas concretas sin una anatomía común ni un orden por conocimientos previos.

**Decisión:** añadir `src/como-funciona-la-compilacion.md` como recurso complementario
claramente identificado, con una capa interactiva de 9 cuestionarios y 2 visualizaciones.
El preprocesador inserta avisos discretos en instalación, «¡Hola, mundo!» y Cargo mediante
la sección `notices` del manifiesto; esos avisos son estáticos, se insertan en ambas
ediciones y se retiran de la impresión. La guía de errores conserva `diagnosticos-rust` y todas las
anclas `diagnostico-e####`, añade anatomía, método de lectura y grupos por prerrequisitos.
Los diagnósticos reproducidos se obtienen con `rustc 1.99` y se validan en las pruebas.

**Consecuencias:** el recurso no duplica la explicación de comandos del capítulo 1: enlaza
a ella y se centra en el modelo mental. La edición clásica conserva el recurso como página
adicional visible y marcada, con avisos estáticos pero sin actividades. La variante clásica no depende de
JavaScript para leerlo. Las URLs y anclas anteriores siguen funcionando.

## ADR-019 — Enlaces a la documentación oficial bajo GitHub Pages

**Contexto:** el libro oficial enlaza a la referencia, la biblioteca estándar, el Nomicon
y el unstable book con rutas relativas como `../reference/...` o `../std/...`. En
`doc.rust-lang.org` funcionan porque el libro vive en `/book/`; en nuestro sitio, bajo
`/libro_rust/`, se resuelven como `/libro_rust/reference/...` y devuelven 404. El enlace
reportado fue la sección de evaluación de constantes del capítulo 3.1.

**Decisión:** `finalize_site.py` normaliza en la salida publicada los enlaces a
`reference`, `std`, `nomicon` y `unstable-book` hacia
`https://doc.rust-lang.org/<sección>/...`. La ficha de `const_eval` se corrigió además en
la fuente. La fuente conserva los enlaces del original para facilitar la comparación y la
sincronización; la normalización es una adaptación de publicación y se aplica a las dos
ediciones y a `print.html`.

**Consecuencias:** los enlaces funcionan en GitHub Pages sin depender de rutas que no
publicamos. `mdbook build` aislado sigue siendo una salida intermedia; la salida
publicable exige `finalize_site.py`. La prueba del sitio comprueba que no queda ningún
`href="../reference/`, `../std/`, `../nomicon/` o `../unstable-book/`.
