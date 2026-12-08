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

## ADR-012 — Sincronización por delta y publicación explícita

**Contexto:** el historial de traducción no acredita ascendencia común con upstream;
la fusión automática no es una estrategia segura. Un push a `main` tampoco equivale a una
autorización separada de publicación.

**Decisión:** comparar dos SHA oficiales mediante `sync-upstream.sh` sin cambiar ramas ni
fusionar. Aplicar manualmente el delta sobre la traducción. Pages solo despliega mediante
`workflow_dispatch` en `main` con `publish=true`.

**Consecuencias:** la sincronización requiere revisión humana y SHA explícitos.
Los pushes y pull requests verifican, pero no despliegan. No se han ejecutado operaciones
remotas de sincronización o publicación durante esta corrección.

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
siguen delimitados para que impresión los pueda retirar. La portada enlaza directamente
al diagrama de movimiento y no carga el código ni los estilos de la capa.
Se conserva la decisión de ADR-013 de evitar la ejecución externa: la predicción se usa
solo ante un caso nuevo. La extensión de tiempos de vida reutiliza los mismos componentes
y conserva los identificadores de progreso anteriores.
