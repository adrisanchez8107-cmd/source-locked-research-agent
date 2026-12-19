# despues_de_abrir_archivo.py — hook PostToolUse del agente investigador (después de Read)
# Si el archivo es una copia descargada por código (fuentes/*.txt, ver traer_fuentes.py) y se leyó con texto,
# apunta su URL original (la de su primera línea, «FUENTE: …») como "leída": así cuenta para terminar y se
# puede citar, igual que una página leída con WebFetch.
import json
import sys
from datetime import datetime
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

NOMBRE = "despues_de_abrir_archivo.py"

try:
    from comun import (ESTADO_INICIAL, MINIMO_TEXTO, contiene, estado_json, guardar_json, leer_json, norm_url,
                          raiz, registro_paginas, texto_de)
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
    ruta = Path((datos.get("tool_input") or {}).get("file_path", ""))
    if not ruta.is_absolute():
        ruta = raiz / ruta
except Exception as error:
    print(NOMBRE + " no ha podido leer la respuesta: " + str(error), file=sys.stderr)
    sys.exit(2)

fuentes = (raiz / "fuentes").resolve()
if ruta.resolve().parent != fuentes or ruta.suffix != ".txt":
    sys.exit(0)  # no es una copia descargada: nada que apuntar

try:
    primera = ruta.read_text(encoding="utf-8").splitlines()[0]
    url = primera[len("FUENTE:"):].strip() if primera.startswith("FUENTE:") else ""
    estado = leer_json(estado_json, ESTADO_INICIAL)
    if not url or contiene(estado["leidas"], url):
        sys.exit(0)
    texto = texto_de(datos.get("tool_response"))
    resultado = ("leída (copia descargada por código: %s)" % ruta.name if len(texto.strip()) >= MINIMO_TEXTO
                 else "no se leyó: copia casi vacía")
    clave = norm_url(url)
    if resultado.startswith("leída"):
        estado["leidas"].append(clave)
    if not contiene(estado["intentadas"], url):
        estado["intentadas"].append(clave)
    estado["resultado"][clave] = resultado
    guardar_json(estado_json, estado)
    nuevo = not registro_paginas.exists()
    with open(registro_paginas, "a", encoding="utf-8", newline="") as f:
        if nuevo:
            f.write("# Páginas que intentó leer el investigador (lo escribe solo el código)\r\n\r\n"
                    "| Fecha y hora | URL | Resultado |\r\n|---|---|---|\r\n")
        f.write("| " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " | " + url.replace("|", "%7C") + " | "
                + resultado + " |\r\n")
except Exception as error:
    print(NOMBRE + " no ha podido apuntar la lectura: " + str(error), file=sys.stderr)
    sys.exit(2)
sys.exit(0)
