# comun.py — piezas comunes de los hooks del agente investigador.
# No es un hook: los hooks lo importan. Todo lo que cambia de una investigación a otra está en config.json.
import json
import os
import re
from pathlib import Path
from urllib.parse import urlparse

AQUI = Path(__file__).resolve().parent
raiz = Path(os.environ.get("CLAUDE_PROJECT_DIR", AQUI.parents[2]))
CONFIG = json.loads((AQUI / "config.json").read_text(encoding="utf-8-sig"))

carpeta = raiz / CONFIG["carpeta_investigacion"]
obligatorias_txt = carpeta / "paginas-obligatorias.txt"  # la lista de páginas que tiene que leer (la escribe una persona)
estado_json = carpeta / "estado.json"                     # páginas intentadas y leídas (solo el código)
registro_paginas = carpeta / "registro-paginas.md"        # cada página que intentó leer y qué pasó (solo el código)
registro_terminar = carpeta / "registro-terminar.md"      # cuándo y por qué terminó (solo el código)
intentos_json = carpeta / "intentos_terminar.json"
BORRADOR = raiz / CONFIG["borrador"]                      # el único archivo que puede escribir el agente

MAXIMO_INTENTOS = CONFIG.get("maximo_intentos", 3)  # si intenta terminar 3 veces seguidas sin cambios, le deja y avisa
MINIMO_TEXTO = CONFIG.get("minimo_texto", 200)      # una respuesta de WebFetch más corta que esto no cuenta como leída
SECCIONES = tuple(CONFIG["secciones_finales"])      # secciones que tiene que tener el borrador para poder terminar
DOMINIOS = tuple(CONFIG["dominios_permitidos"])     # solo se pueden leer estas webs (y sus subdominios)

ESTADO_INICIAL = {"intentadas": [], "leidas": [], "resultado": {}}


def leer_json(ruta, defecto):
    try:
        return json.loads(ruta.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return json.loads(json.dumps(defecto))


def guardar_json(ruta, datos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")


def norm_url(url):
    # Clave para comparar páginas: sin mayúsculas, sin "http(s)://", sin "www.", sin "#...", sin barra final y sin ".md"
    # final. Las direcciones antiguas de la documentación de Anthropic (docs.claude.com, docs.anthropic.com) cuentan
    # como platform.claude.com.
    u = (url or "").strip().strip("<>").rstrip(".,;)")
    u = re.sub(r"#.*$", "", u).lower()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u)
    u = re.sub(r"^docs\.(claude|anthropic)\.com/en/docs/", "platform.claude.com/docs/en/", u)
    u = re.sub(r"^docs\.(claude|anthropic)\.com/", "platform.claude.com/", u)
    u = u.rstrip("/")
    if u.endswith(".md"):
        u = u[:-3]
    return u


def contiene(lista, url):
    clave = norm_url(url)
    return any(norm_url(u) == clave for u in lista)


def dominio_permitido(url):
    host = (urlparse((url or "").strip()).hostname or "").lower()
    return any(host == d or host.endswith("." + d) for d in DOMINIOS)


def obligatorias():
    lineas = obligatorias_txt.read_text(encoding="utf-8-sig").splitlines()
    return [l.strip() for l in lineas if l.strip() and not l.strip().startswith("#")]


def urls_en(texto):
    return [u.rstrip(".,;)") for u in re.findall(r"https?://[^\s|<>\)\]\"'`]+", texto or "")]


def texto_de(respuesta):
    # Junta todo el texto de la respuesta de una herramienta, venga como venga (texto, lista o diccionario)
    partes = []

    def recoger(x):
        if isinstance(x, str):
            partes.append(x)
        elif isinstance(x, dict):
            for v in x.values():
                recoger(v)
        elif isinstance(x, list):
            for v in x:
                recoger(v)
    recoger(respuesta)
    return "\n".join(partes)


def misma_ruta(a, b):
    return os.path.normcase(str(Path(a).resolve())) == os.path.normcase(str(Path(b).resolve()))


def copias_de_fuentes():
    """{url normalizada: (ruta del .txt, url original)} de las copias que descargó traer_fuentes.py en fuentes/."""
    copias = {}
    carpeta = raiz / "fuentes"
    if carpeta.is_dir():
        for f in sorted(carpeta.glob("*.txt")):
            try:
                primera = f.read_text(encoding="utf-8-sig").split("\n", 1)[0]
            except OSError:
                continue
            if primera.startswith("FUENTE:"):
                url = primera[len("FUENTE:"):].strip()
                copias[norm_url(url)] = (f, url)
    return copias


def lista_de_copias():
    return "\n".join("  " + str(f) + "  ←  " + url for f, url in copias_de_fuentes().values()) or "  (no hay copias)"

