"""
Descarga por código las páginas obligatorias de las webs que bloquean al lector de Claude (WebFetch).

  python traer_fuentes.py

Por qué (19-dic-2026): investor.gov devuelve 403 a WebFetch, pero responde a una descarga normal. Cada página
se guarda como texto en fuentes/, con su URL original en la primera línea («FUENTE: …»). El agente la lee con
Read y el vigilante despues_de_abrir_archivo.py la apunta como leída con esa URL, que es la que tiene que citar.
Las webs a descargar están en «descargar_por_codigo» de .claude/hooks/investigador/config.json.
"""

import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

AQUI = Path(__file__).resolve().parent
CONFIG = json.loads((AQUI / ".claude/hooks/investigador/config.json").read_text(encoding="utf-8-sig"))
OBLIGATORIAS = AQUI / CONFIG["carpeta_investigacion"] / "paginas-obligatorias.txt"
FUENTES = AQUI / "fuentes"


def a_texto(pagina):
    m = re.search(r"(?s)<main\b.*?</main>", pagina)
    pagina = m.group(0) if m else pagina
    pagina = re.sub(r"(?is)<(script|style|nav|footer|header|noscript)\b.*?</\1>", " ", pagina)
    pagina = re.sub(r"(?i)<(br|/p|/div|/li|/h[1-6]|/tr|/table|/ul|/ol)\b[^>]*>", "\n", pagina)
    texto = html.unescape(re.sub(r"<[^>]+>", "", pagina)).replace("\xa0", " ")
    lineas = [re.sub(r"[ \t]+", " ", l).strip() for l in texto.splitlines()]
    return "\n".join(l for l in lineas if l)


def nombre_de(url):
    return re.sub(r"[^a-z0-9]+", "-", urlparse(url).path.lower()).strip("-")[-80:] + ".txt"


def apartar_anterior(momento=None):
    """Mueve lo de la ejecución anterior (borrador y archivos de estado de los vigilantes) a anteriores/<fecha>/,
    para empezar de cero. No borra nada. Deja paginas-obligatorias.txt."""
    actual = AQUI / CONFIG["carpeta_investigacion"]
    borrador = AQUI / CONFIG.get("borrador", "borrador.md")
    viejos = [f for f in actual.iterdir() if f.is_file() and f.name != "paginas-obligatorias.txt"] if actual.exists() else []
    if borrador.exists():
        viejos.append(borrador)
    if not viejos:
        return None
    destino = AQUI / "anteriores" / (momento or time.strftime("%Y%m%d-%H%M%S"))
    destino.mkdir(parents=True, exist_ok=False)
    for f in viejos:
        f.rename(destino / f.name)
    return destino


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    apartado = apartar_anterior()
    print("Ejecución anterior apartada en " + str(apartado) if apartado else "No había ejecución anterior.")
    webs = tuple(CONFIG.get("descargar_por_codigo", []))
    urls = [l.strip() for l in OBLIGATORIAS.read_text(encoding="utf-8-sig").splitlines()
            if l.strip() and not l.strip().startswith("#")]
    FUENTES.mkdir(exist_ok=True)
    fallos = 0
    for url in urls:
        host = (urlparse(url).hostname or "").lower()
        if not any(host == w or host.endswith("." + w) for w in webs):
            continue
        try:
            peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(peticion, timeout=30) as r:
                texto = a_texto(r.read().decode("utf-8", errors="replace"))
        except Exception as error:
            print("FALLO  %s: %s" % (url, error))
            fallos += 1
            continue
        if len(texto) < CONFIG.get("minimo_texto", 200) * 3:
            print("FALLO  %s: casi vacía (%d caracteres)" % (url, len(texto)))
            fallos += 1
            continue
        (FUENTES / nombre_de(url)).write_text("FUENTE: " + url + "\n\n" + texto, encoding="utf-8")
        print("OK     %s → fuentes/%s (%d caracteres)" % (url, nombre_de(url), len(texto)))
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
