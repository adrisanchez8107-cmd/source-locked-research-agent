# solo_investigador.py — puerta de entrada de los vigilantes desde .claude/settings.json
#   python solo_investigador.py <vigilante.py>
# Pasa el vigilante solo cuando la llamada la hace el agente «investigador» (campo agent_type de la entrada del
# hook). Para cualquier otro agente o para la conversación principal, no hace nada.
#
# Por qué (19-dic-2026): los hooks escritos en el archivo del agente (.claude/agents/investigador.md) solo se
# ejecutan si se acepta la confianza de ESA carpeta exacta. Si ya se confió en una carpeta superior, Claude Code
# no vuelve a preguntar y se los salta sin avisar: pasó en una ejecución real. Los hooks de .claude/settings.json
# se ejecutan aunque solo se haya confiado en una carpeta superior (documentación de Claude Code: «Hooks in
# subagent frontmatter» y «What runs before you trust a folder»).
import json
import subprocess
import sys
from pathlib import Path

AGENTE = "investigador"

entrada = sys.stdin.buffer.read()
try:
    datos = json.loads(entrada.decode("utf-8-sig", errors="replace"))
except Exception as error:
    print("solo_investigador.py no ha podido leer la entrada: " + str(error), file=sys.stderr)
    sys.exit(2)
if datos.get("agent_type") != AGENTE:
    sys.exit(0)
vigilante = Path(__file__).resolve().parent / sys.argv[1]
r = subprocess.run([sys.executable, str(vigilante)], input=entrada, capture_output=True)
sys.stdout.buffer.write(r.stdout)
sys.stderr.buffer.write(r.stderr)
sys.exit(r.returncode)
