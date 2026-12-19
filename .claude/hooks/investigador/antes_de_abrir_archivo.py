# antes_de_abrir_archivo.py — hook PreToolUse del agente investigador (antes de Read)
# Solo puede leer la lista de páginas obligatorias, su propio borrador y las copias descargadas por código (fuentes/*.txt).
import json
import sys
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

NOMBRE = "antes_de_abrir_archivo.py"

try:
    from comun import BORRADOR, lista_de_copias, misma_ruta, obligatorias_txt, raiz
    datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
    ruta = Path(datos["tool_input"]["file_path"])
except Exception as error:
    print(NOMBRE + " no ha podido leer qué archivo se quiere abrir: " + str(error), file=sys.stderr)
    sys.exit(2)

if not ruta.is_absolute():
    ruta = raiz / ruta
copia = ruta.resolve().parent == (raiz / "fuentes").resolve() and ruta.suffix == ".txt"
if not (misma_ruta(ruta, obligatorias_txt) or misma_ruta(ruta, BORRADOR) or copia):
    print("BLOQUEADO: solo puedes leer " + str(obligatorias_txt) + ", tu borrador " + str(BORRADOR)
          + " y las copias de fuentes/*.txt"
          + ". Has intentado abrir: " + str(ruta), file=sys.stderr)
    sys.exit(2)
if copia and not ruta.exists():
    print("BLOQUEADO: no existe " + str(ruta) + ". No adivines nombres: estas son las copias que hay, con la URL "
          "de cada una:\n" + lista_de_copias(), file=sys.stderr)
    sys.exit(2)
sys.exit(0)
