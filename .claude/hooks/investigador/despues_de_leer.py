# despues_de_leer.py — hook PostToolUse del agente investigador (después de WebFetch)
# Mira lo que devolvió WebFetch y decide si la página se LEYÓ DE VERDAD:
#   no cuenta si trae un código de error (no 2xx), si es un aviso de redirección a otra web o si viene casi vacía.
#   Además descarga la página por código y cuenta su texto visible real: si no llega al mínimo, no cuenta
#   (el resumen del lector puede ser largo aunque la página esté vacía). Si no se puede descargar, cuenta como
#   leída pero queda apuntada «sin comprobar por código».
# Si se leyó, la apunta como "leída" (las únicas que puede citar y las que cuentan para poder terminar).
# Si WebFetch da error, este hook no llega a ejecutarse: la página se queda como "intentada".
import json
import sys
from datetime import datetime
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

NOMBRE = "despues_de_leer.py"

try:
    from comun import (ESTADO_INICIAL, MINIMO_TEXTO, contiene, estado_json, guardar_json, leer_json, norm_url,
                          registro_paginas, texto_de, texto_real)
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
    url = str((datos.get("tool_input") or {}).get("url", "")).strip()
    respuesta = datos.get("tool_response")
    estado = leer_json(estado_json, ESTADO_INICIAL)
except Exception as error:
    print(NOMBRE + " no ha podido leer la respuesta: " + str(error), file=sys.stderr)
    sys.exit(2)

if contiene(estado["leidas"], url):
    sys.exit(0)

texto = texto_de(respuesta)
codigo = respuesta.get("code") if isinstance(respuesta, dict) else None
if isinstance(codigo, int) and not 200 <= codigo < 300:
    resultado = "no se leyó: HTTP " + str(codigo)
elif "REDIRECT DETECTED" in texto.upper():
    resultado = "no se leyó: redirige a otra web (léela con la URL nueva)"
elif len(texto.strip()) < MINIMO_TEXTO:
    resultado = "no se leyó: respuesta casi vacía (" + str(len(texto.strip())) + " caracteres)"
else:
    # El resumen del lector no basta: comprobar por código que la página tiene texto de verdad.
    caracteres, fallo = texto_real(url)
    if caracteres is None:
        resultado = "leída (sin comprobar por código: " + fallo.replace("|", "/") + ")"
    elif caracteres < MINIMO_TEXTO:
        resultado = ("no se leyó: la página no tiene texto (" + str(caracteres)
                     + " caracteres; seguramente se genera con JavaScript)")
    else:
        resultado = "leída"

try:
    clave = norm_url(url)
    if resultado.startswith("leída"):
        estado["leidas"].append(clave)
    estado["resultado"][clave] = resultado
    guardar_json(estado_json, estado)
    with open(registro_paginas, "a", encoding="utf-8", newline="") as f:
        f.write("| " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " | " + url.replace("|", "%7C") + " | "
                + resultado + " |\r\n")
except Exception as error:
    print(NOMBRE + " no ha podido apuntar el resultado: " + str(error), file=sys.stderr)
    sys.exit(2)

sys.exit(0)
