# antes_de_abrir_archivo.py — hook PreToolUse del agente investigador (antes de Read)
# Solo puede leer dos archivos: la lista de páginas obligatorias y su propio borrador.
import json
import sys
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

NOMBRE = "antes_de_abrir_archivo.py"

try:
    from comun import BORRADOR, misma_ruta, obligatorias_txt, raiz
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
    ruta = Path(datos["tool_input"]["file_path"])
except Exception as error:
    print(NOMBRE + " no ha podido leer qué archivo se quiere abrir: " + str(error), file=sys.stderr)
    sys.exit(2)

if not ruta.is_absolute():
    ruta = raiz / ruta
if not (misma_ruta(ruta, obligatorias_txt) or misma_ruta(ruta, BORRADOR)):
    print("BLOQUEADO: solo puedes leer " + str(obligatorias_txt) + " y tu borrador " + str(BORRADOR)
          + ". Has intentado abrir: " + str(ruta), file=sys.stderr)
    sys.exit(2)
sys.exit(0)
