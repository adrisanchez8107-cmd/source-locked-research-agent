# antes_de_leer.py — hook PreToolUse del agente investigador (antes de WebFetch)
# 1. Solo deja leer las webs permitidas (dominios_permitidos en config.json) y sus subdominios.
# 2. Apunta la página como "intentada" en estado.json y en registro-paginas.md (resultado "pendiente").
#    Si la página ya se leyó bien antes, deja volver a leerla (por ejemplo, para mirar otra parte) sin apuntar nada.
import json
import sys
from datetime import datetime
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

NOMBRE = "antes_de_leer.py"


def bloquear(mensaje):
    print(mensaje, file=sys.stderr)
    sys.exit(2)


try:
    from comun import (DOMINIOS, ESTADO_INICIAL, contiene, dominio_permitido, estado_json, guardar_json,
                          leer_json, norm_url, registro_paginas)
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
    url = str((datos.get("tool_input") or {}).get("url", "")).strip()
    estado = leer_json(estado_json, ESTADO_INICIAL)
except Exception as error:
    bloquear(NOMBRE + " no ha podido leer qué página se quiere abrir: " + str(error))

if not (url.lower().startswith("http://") or url.lower().startswith("https://")):
    bloquear("BLOQUEADO: solo se pueden leer páginas web (http o https). URL: " + url)
if not dominio_permitido(url):
    bloquear("BLOQUEADO: solo puedes leer estas webs (" + ", ".join(DOMINIOS) + "). Has intentado: " + url)

from comun import copias_de_fuentes, norm_url  # noqa: E402
copia = copias_de_fuentes().get(norm_url(url))
if copia:
    bloquear("BLOQUEADO: esta web no deja leer a WebFetch; está descargada por código. Léela con Read, entera, en: "
             + str(copia[0]) + "  — y en el borrador cita la URL original: " + copia[1])

if contiene(estado["leidas"], url):
    sys.exit(0)  # ya leída: puede volver a mirarla sin apuntar nada

try:
    if not contiene(estado["intentadas"], url):
        estado["intentadas"].append(norm_url(url))
    estado["resultado"][norm_url(url)] = "pendiente"
    guardar_json(estado_json, estado)
    nuevo = not registro_paginas.exists()
    with open(registro_paginas, "a", encoding="utf-8", newline="") as f:
        if nuevo:
            f.write("# Páginas que intentó leer el investigador (lo escribe solo el código)\r\n\r\n"
                    "| Fecha y hora | URL | Resultado |\r\n|---|---|---|\r\n")
        f.write("| " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " | " + url.replace("|", "%7C")
                + " | intentada |\r\n")
except Exception as error:
    bloquear(NOMBRE + " no ha podido apuntar la página: " + str(error))

sys.exit(0)
