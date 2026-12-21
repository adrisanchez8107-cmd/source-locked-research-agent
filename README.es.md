# Agente investigador con fuentes bloqueadas

*[English version](README.md)*

## El problema

Cuando le pides a una IA que investigue un tema, a veces se inventa datos o cita páginas que nunca llegó a abrir. Comprobar cada dato a mano lleva casi tanto tiempo como investigar tú.

## Qué hace esto

Es un agente de investigación para [Claude Code](https://claude.com/claude-code) con unos **vigilantes** (*hooks*): pequeños programas en Python que se ejecutan solos cada vez que el agente intenta hacer algo y que pueden bloquearle.

Las reglas no dependen de que la IA haga caso: las hace cumplir el código.

- Solo puede leer las webs que tú permites.
- Solo puede citar páginas que de verdad se cargaron bien.
- No puede terminar hasta haber leído todas las páginas obligatorias.
- Solo puede escribir en un archivo: su borrador.
- Todo queda registrado.

Así, cada dato del resumen sale de una página que el agente leyó de verdad. Tú solo revisas si la entendió bien, no si se la inventó.

## Ejemplo de lo que pasa

| El agente intenta… | El vigilante… |
|---|---|
| Abrir una web que no está permitida | Lo bloquea: "Solo puedes leer anthropic.com, claude.com" |
| Leer una página que da error, redirige a otra web o sale casi vacía | La apunta como "no se leyó" |
| Leer una página sin texto de verdad (hecha con JavaScript), aunque el resumen del lector sea largo | La descarga por código, cuenta el texto visible y la apunta como "no se leyó". Si el código no puede descargarla, cuenta pero queda apuntada "sin comprobar por código" |
| Escribir en el resumen un enlace a una página que no leyó | Lo bloquea: "Solo puedes citar páginas que leíste" |
| Terminar cuando le faltan páginas obligatorias | No le deja: "Te faltan estas 3, sigue" |
| Terminar 3 veces seguidas sin avanzar (por ejemplo, porque una página no carga nunca) | Le deja terminar, pero lo apunta como "revisar" para que no se quede en bucle |

## Prueba real

Se usó para preparar un curso técnico sobre la API de Claude, leyendo la documentación oficial de Anthropic:

| Bloque | Fecha | Páginas obligatorias | Resultado |
|---|---|---|---|
| 1 | 10-nov-2026 | 14 | Terminó con todas leídas y el borrador completo |
| 2 | 10-nov-2026 | 17 | Terminó con todas leídas y el borrador completo |

Los registros del bloque 1, tal como los escribió el código, están en [`ejemplo-ejecucion-real/`](ejemplo-ejecucion-real/).

## Experimento: con vigilantes y sin vigilantes (Amazon Bedrock, dic-2026)

Mismo agente, mismo encargo, mismo modelo (`claude-opus-5-5`) y las mismas 14 páginas obligatorias de la guía de usuario de Amazon Bedrock. Dos tandas **con** vigilantes y dos **sin** ellos (el mismo agente sin el bloque `hooks:`). Cada dato de los cuatro borradores se comprobó contra la página que cita: primero con código (si el enlace está en la lista, si el agente lo abrió, si las frases entre comillas aparecen tal cual), después con cuatro revisores IA a ciegas, y los casos dudosos se decidieron a mano.

| | con-1 | con-2 | sin-1 | sin-2 |
|---|---|---|---|---|
| Datos comprobables | 112 | 166 | 95 | 106 |
| Respaldados por la página | 111 | 164 | 95 | 105 |
| A medias (les falta una condición) | 1 | 2 | 0 | 1 |
| La página dice otra cosa | 0 | 0 | 1 | 0 |
| Páginas inventadas / no leídas / enlaces fuera de la lista | 0 | 0 | 0 | 0 |
| Páginas obligatorias abiertas (de 14) | 14 | 14 | 14 | 14 |

El único error: "la tabla tiene 20 proveedores"; tiene 19.

**Lo que muestra, sin adornos:** en estas tandas el agente sin vigilantes también cumplió las reglas, y lo que escribió tiene la misma calidad. Los vigilantes no mejoraron lo escrito. Lo que aportan es una **garantía por código** y un registro: se leyeron todas las páginas obligatorias y solo se citó lo leído. Sin vigilantes, saber qué leyó el agente obligó a reconstruirlo a mano desde la conversación. Dos tandas de cada versión son pocas para afirmar una diferencia de calidad en ningún sentido. Está prevista una prueba más dura: más páginas y un tema cuya documentación cambió después del entrenamiento del modelo.

**Quién hizo qué:** la extracción de datos, las comprobaciones con código, la revisión a ciegas y la comprobación de una muestra al azar de 10 datos "respaldados" (10 de 10 correctos) las hizo Claude. Los 11 casos dudosos y la conclusión los decidió el autor.

Todo está en [`experimento-1-bedrock/`](experimento-1-bedrock/): los cuatro borradores y registros en `tandas/`, y la revisión en `revision/RESULTADOS-REVISION.md`. No se incluyen copias de las páginas de AWS; la lista de URL está en `paginas-obligatorias.txt`.

**Se incluye a propósito una tanda fallida:** `tandas/con-1-hooks-no-actuaron/` es la primera tanda con vigilantes, en la que no actuaron porque la carpeta no tenía permiso (mira «Los vigilantes no dependen del permiso de la carpeta», más abajo). El agente funcionó con normalidad y nada avisó.

## Prueba automática

`tests/probar_vigilantes.py` simula al agente intentando saltarse cada regla (abrir una web no permitida, citar una página que no cargó, terminar antes de tiempo…) y comprueba que el vigilante le bloquea. No necesita internet ni Claude. Son 30 comprobaciones:

```
python tests/probar_vigilantes.py
```

## Los vigilantes no dependen del permiso de la carpeta

Antes, los vigilantes estaban en el propio archivo del agente (`.claude/agents/investigador.md`). Claude Code solo ejecuta los hooks que van ahí si la **carpeta exacta del proyecto** está aceptada como de confianza. Si ya se había confiado en una carpeta superior, **Claude Code no vuelve a preguntar, se salta esos vigilantes y no avisa**: el agente trabaja igual, pero sin ninguna regla. Pasó en la primera tanda del experimento de arriba y volvió a pasar en un uso real (19-dic-2026).

**Por eso ahora van en `.claude/settings.json`**, que Claude Code ejecuta aunque solo se haya confiado en una carpeta superior. Cada vigilante pasa por `solo_investigador.py`, que mira el campo `agent_type` de la llamada y solo actúa cuando la hace el agente `investigador`; en la conversación principal o en otros agentes no hace nada. Las pruebas automáticas comprueban que el archivo del agente no tiene vigilantes y que `settings.json` los tiene todos.

**Prueba de 1 minuto:** pide al agente que abra `https://example.com`. Si los vigilantes están activos, lo bloquean con este mensaje: "BLOQUEADO: solo puedes leer estas webs (anthropic.com, claude.com). Has intentado: https://example.com". Si abre la página, los vigilantes no están funcionando.

Fuentes: documentación de Claude Code, [Subagents](https://code.claude.com/docs/en/sub-agents) («Hooks in subagent frontmatter»), [Hooks](https://code.claude.com/docs/en/hooks) (`agent_type`, `SubagentStop`) y [Permissions](https://code.claude.com/docs/en/permissions) («What runs before you trust a folder»).

## Cómo usarlo

Necesitas Claude Code y Python 3.

1. Copia la carpeta `.claude` en tu proyecto, con su `settings.json` (ahí están los vigilantes). Si tu proyecto ya tiene un `.claude/settings.json`, añade a sus `hooks` los de este.
2. En `.claude/hooks/investigador/config.json` pon las webs permitidas y dónde quieres el borrador.
3. En `investigacion/actual/paginas-obligatorias.txt` pon las páginas que tiene que leer, una por línea.
4. En `.claude/agents/investigador.md` describe el tema y qué quieres que escriba.
5. Si alguna web permitida bloquea al lector de Claude (WebFetch da error 403), ponla en `descargar_por_codigo` de `config.json` y ejecuta `python traer_fuentes.py` antes de lanzar (ver abajo).
6. En Claude Code, pídele la tarea al agente `investigador`.

Al terminar, en `investigacion/actual/` tendrás el registro de páginas y el de cuándo terminó.

## Webs que bloquean al lector de Claude

Algunas webs oficiales (por ejemplo investor.gov, de la SEC) devuelven error 403 a WebFetch, pero sí responden a una descarga normal. Para esas:

1. `python traer_fuentes.py` descarga por código las páginas obligatorias de las webs de `descargar_por_codigo` y guarda cada una como texto en `fuentes/`, con su URL original en la primera línea («FUENTE: …»). Antes aparta a `anteriores/<fecha>/` el borrador y los registros de la ejecución anterior (no borra nada), así que cada ejecución empieza de cero.
2. El agente **no tiene que adivinar cómo se llama cada archivo** (no puede listar carpetas): si intenta abrir una de esas páginas con WebFetch, el vigilante le dice qué archivo leer; si prueba un nombre que no existe, le da la lista de copias con la URL de cada una.
3. Al leer la copia con Read, `despues_de_abrir_archivo.py` apunta su URL original como leída. En el borrador se cita la URL original, no el archivo.

Por qué: en un uso real (19-dic-2026) las páginas de investor.gov daban 403 a WebFetch; y en la primera prueba con copias, el agente no encontraba los archivos porque nadie le decía su nombre.

## Archivos

| Archivo | Qué hace |
|---|---|
| `antes_de_leer.py` | Antes de abrir una web: comprueba que está permitida y la apunta como "intentada" |
| `despues_de_leer.py` | Después de abrirla: decide si se leyó de verdad (sin error, sin redirección, con texto) |
| `antes_de_escribir.py` | Antes de escribir: solo en el borrador, y solo con enlaces a páginas leídas |
| `antes_de_abrir_archivo.py` | Antes de abrir un archivo: solo la lista de páginas obligatorias, el borrador y las copias de `fuentes/` |
| `despues_de_abrir_archivo.py` | Después de leer una copia de `fuentes/`: apunta su URL original como leída |
| `al_terminar.py` | Cuando intenta terminar: comprueba que leyó todo y que el borrador está completo |
| `solo_investigador.py` | Puerta de entrada desde `settings.json`: pasa el vigilante solo si la llamada es del agente `investigador` |
| `comun.py` | Piezas que usan todos los vigilantes |
| `config.json` | Lo que cambia de un tema a otro |
| `traer_fuentes.py` (en la raíz) | Aparta la ejecución anterior y descarga por código las páginas de las webs que bloquean WebFetch |
