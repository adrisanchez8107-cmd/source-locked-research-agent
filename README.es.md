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

## Prueba automática

`tests/probar_vigilantes.py` simula al agente intentando saltarse cada regla (abrir una web no permitida, citar una página que no cargó, terminar antes de tiempo…) y comprueba que el vigilante le bloquea. No necesita internet ni Claude. Son 18 comprobaciones:

```
python tests/probar_vigilantes.py
```

## Cómo usarlo

Necesitas Claude Code y Python 3.

1. Copia la carpeta `.claude` en tu proyecto.
2. En `.claude/hooks/investigador/config.json` pon las webs permitidas y dónde quieres el borrador.
3. En `investigacion/actual/paginas-obligatorias.txt` pon las páginas que tiene que leer, una por línea.
4. En `.claude/agents/investigador.md` describe el tema y qué quieres que escriba.
5. En Claude Code, pídele la tarea al agente `investigador`.

Al terminar, en `investigacion/actual/` tendrás el registro de páginas y el de cuándo terminó.

## Archivos

| Archivo | Qué hace |
|---|---|
| `antes_de_leer.py` | Antes de abrir una web: comprueba que está permitida y la apunta como "intentada" |
| `despues_de_leer.py` | Después de abrirla: decide si se leyó de verdad (sin error, sin redirección, con texto) |
| `antes_de_escribir.py` | Antes de escribir: solo en el borrador, y solo con enlaces a páginas leídas |
| `antes_de_abrir_archivo.py` | Antes de abrir un archivo: solo la lista de páginas obligatorias y el borrador |
| `al_terminar.py` | Cuando intenta terminar: comprueba que leyó todo y que el borrador está completo |
| `comun.py` | Piezas que usan todos los vigilantes |
| `config.json` | Lo que cambia de un tema a otro |
