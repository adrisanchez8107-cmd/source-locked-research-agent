# antes_de_escribir.py — hook PreToolUse del agente investigador (antes de Write o Edit)
# 1. Solo puede escribir en el borrador (borrador en config.json).
# 2. Todas las URL que aparezcan en lo que escribe tienen que ser páginas que leyó de verdad (estado "leída").
import json
import sys
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

NOMBRE = "antes_de_escribir.py"


def bloquear(mensaje):
    print(mensaje, file=sys.stderr)
    sys.exit(2)


try:
    from comun import BORRADOR, ESTADO_INICIAL, contiene, estado_json, leer_json, misma_ruta, raiz, urls_en
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
    entrada = datos.get("tool_input") or {}
    ruta = Path(entrada["file_path"])
    estado = leer_json(estado_json, ESTADO_INICIAL)
except Exception as error:
    bloquear(NOMBRE + " no ha podido leer qué se quiere escribir: " + str(error))

if not ruta.is_absolute():
    ruta = raiz / ruta
if not misma_ruta(ruta, BORRADOR):
    bloquear("BLOQUEADO: solo puedes escribir en " + str(BORRADOR) + ". Has intentado: " + str(ruta))

nuevo = entrada.get("content", "") if "content" in entrada else entrada.get("new_string", "")
faltan = sorted({u for u in urls_en(nuevo) if not contiene(estado["leidas"], u)})
if faltan:
    bloquear("BLOQUEADO: solo puedes citar páginas que leíste con WebFetch y que se leyeron de verdad. "
             "Estas no: " + " ; ".join(faltan))

sys.exit(0)
