# al_terminar.py — hook Stop (SubagentStop) del agente investigador (cuando intenta terminar)
# No le deja terminar hasta que:
#   1. ha leído de verdad TODAS las páginas de paginas-obligatorias.txt, y
#   2. existe el borrador con las secciones finales (las de "secciones_finales" en config.json).
# Regla de los 3 intentos: si intenta terminar 3 veces seguidas sin que nada cambie (mismas páginas leídas y mismo
# borrador), le deja terminar y lo apunta en registro-terminar.md como "revisar", para no dejarlo en bucle
# (por ejemplo, si una página obligatoria no carga nunca).
# Si algo falla al leer, le deja terminar y lo apunta.
import hashlib
import sys
from datetime import datetime
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

from comun import (BORRADOR, ESTADO_INICIAL, MAXIMO_INTENTOS, SECCIONES, contiene, estado_json, guardar_json,
                      intentos_json, leer_json, obligatorias, registro_terminar)


def apuntar(motivo, leidas, faltan):
    nuevo = not registro_terminar.exists()
    with open(registro_terminar, "a", encoding="utf-8", newline="") as f:
        if nuevo:
            f.write("# Registro de cuándo terminó el investigador (lo escribe solo el código)\r\n\r\n"
                    "| Fecha y hora | Motivo | Obligatorias leídas | Obligatorias sin leer |\r\n|---|---|---|---|\r\n")
        f.write("| " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " | " + motivo + " | " + str(leidas) + " | "
                + (" ; ".join(faltan) if faltan else "ninguna") + " |\r\n")


try:
    sys.stdin.buffer.read()
    estado = leer_json(estado_json, ESTADO_INICIAL)
    lista = obligatorias()
    faltan = [u for u in lista if not contiene(estado["leidas"], u)]
    texto = BORRADOR.read_text(encoding="utf-8") if BORRADOR.exists() else ""
except Exception as error:
    try:
        apuntar("Error al leer los archivos (" + str(error) + "): se le deja terminar", "?", ["?"])
    finally:
        sys.exit(0)

problemas = []
if faltan:
    problemas.append("te faltan " + str(len(faltan)) + " páginas obligatorias por leer con WebFetch: " + " ; ".join(faltan))
if not texto.strip():
    problemas.append("no has escrito el borrador en " + str(BORRADOR))
else:
    sin = [s for s in SECCIONES if s not in texto]
    if sin:
        problemas.append("al borrador le faltan estas secciones: " + " ; ".join(sin))

leidas = len(lista) - len(faltan)
if not problemas:
    guardar_json(intentos_json, {"intentos": 0, "marca": None})
    apuntar("Terminó: todas las obligatorias leídas y borrador completo", leidas, [])
    sys.exit(0)

marca = [len(estado["leidas"]), hashlib.sha1(texto.encode("utf-8")).hexdigest()]
previo = leer_json(intentos_json, {"intentos": 0, "marca": None})
intentos = previo["intentos"] + 1 if previo.get("marca") == marca else 1
if intentos >= MAXIMO_INTENTOS:
    guardar_json(intentos_json, {"intentos": 0, "marca": None})
    apuntar("Terminó SIN completar, tras " + str(MAXIMO_INTENTOS) + " avisos seguidos sin cambios (revisar): "
            + " / ".join(problemas), leidas, faltan)
    sys.exit(0)

guardar_json(intentos_json, {"intentos": intentos, "marca": marca})
print("Aún no puedes terminar: " + " / ".join(problemas) + ". Aviso " + str(intentos) + " de " + str(MAXIMO_INTENTOS)
      + ".", file=sys.stderr)
sys.exit(2)
