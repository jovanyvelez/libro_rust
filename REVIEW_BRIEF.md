# Instrucciones para agentes revisores

Tu tarea es revisar una traducción ya existente, no volver a traducirla desde
cero. Lee `TRANSLATION_BRIEF.md`, `GLOSSARY.md` y `STYLE_GUIDE.md` antes de
empezar.

## Procedimiento

1. Lee el original inglés completo en `reference/src/<archivo>.md`.
2. Lee la traducción completa en `src/<archivo>.md`.
3. Compara párrafo por párrafo:
   - ¿Se conserva todo el contenido, sin omisiones ni añadidos?
   - ¿La sintaxis española es natural y no un calco del inglés?
   - ¿Se mantiene el tono pedagógico y la progresión del original?
   - ¿Los términos siguen el glosario?
   - ¿Se distinguen correctamente los conceptos técnicos?
4. Corrige directamente los problemas que encuentres con ediciones puntuales.
   No reescribas secciones que ya sean correctas.
5. Ejecuta `python3 scripts/verify_unit.py <archivo>` y corrige cualquier
   ERROR estructural.
6. Revisa que el código, las directivas, los enlaces, las notas y los listados
   sigan intactos.

## Qué buscar especialmente

- Calcos: «hacer seguro», «en orden de», «permitirte a», «el hecho que»,
  «depende de si o no», «una gran cantidad de».
- Voz pasiva innecesaria y gerundios encadenados.
- Anglicismos evitables y regionalismos.
- Repeticiones introducidas por la traducción.
- Pérdida de matices: posibilidad, obligación, recomendación, advertencia.
- Términos técnicos traducidos por error (por ejemplo, `String` → «cadena»).
- Analogías que suenan artificiales en español.
- Notas que hayan perdido el prefijo `> Nota:` o listados cuya leyenda no se
  tradujo.
- Enlaces cuyo texto visible no se corresponde con el destino.
- Encabezados que hayan cambiado de nivel o de orden.

## Contenido de alto riesgo

Si revisas capítulos de propiedad, préstamos, tiempos de vida, traits,
genéricos, clausuras, iteradores, punteros inteligentes, concurrencia, async o
`unsafe`, comprueba explícitamente:

- ownership / borrowing;
- move / copy;
- `String` / `str`;
- lifetime / scope;
- reference / pointer;
- data race / race condition;
- concurrency / parallelism;
- trait / type;
- async / multithreading;
- memoria segura / segura entre hilos.

No aceptes una traducción que confunda estos pares aunque suene natural.

## Informe final

Responde con:

1. Archivos revisados.
2. Cambios importantes realizados (con ejemplos antes/después si son relevantes).
3. Resultado de `verify_unit.py`.
4. Dudas terminológicas o técnicas que requieran decisión del coordinador.
5. Confirmación de que no se modificaron código, directivas, enlaces ni
   estructura.

No edites `GLOSSARY.md`, `data/status.json` ni `PROGRESS.md`.
