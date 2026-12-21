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


# --- Comprobación por código del texto real de una página (añadida el 21-dic-2026) ---
# El hook de después de WebFetch solo ve el RESUMEN que escribe el lector, no la página. Una página hecha con
# JavaScript (sin texto) daba un resumen largo («la página solo tiene el título…») y contaba como leída.
# Esto descarga la página por código y cuenta el texto visible de verdad.
def a_texto(pagina):
    import html as _html
    m = re.search(r"(?s)<main\b.*?</main>", pagina)
    pagina = m.group(0) if m else pagina
    pagina = re.sub(r"(?is)<(script|style|nav|footer|header|noscript)\b.*?</\1>", " ", pagina)
    pagina = re.sub(r"(?i)<(br|/p|/div|/li|/h[1-6]|/tr|/table|/ul|/ol)\b[^>]*>", "\n", pagina)
    texto = _html.unescape(re.sub(r"<[^>]+>", "", pagina)).replace("\xa0", " ")
    lineas = [re.sub(r"[ \t]+", " ", l).strip() for l in texto.splitlines()]
    return "\n".join(l for l in lineas if l)


def texto_real(url, segundos=20):
    """Devuelve (caracteres de texto visible, None) o (None, motivo) si no se pudo descargar.
    Para las pruebas (sin internet): si existe la variable INVESTIGADOR_PAGINAS_PRUEBA, lee las páginas de ese JSON
    ({url: html}; null o una URL que no está = no se pudo descargar)."""
    import urllib.request
    prueba = os.environ.get("INVESTIGADOR_PAGINAS_PRUEBA")
    try:
        if prueba:
            pagina = json.loads(Path(prueba).read_text(encoding="utf-8")).get(url)
            if pagina is None:
                raise OSError("descarga simulada fallida")
            return len(a_texto(pagina).strip()), None
        peticion = urllib.request.Request(url, headers={"User-Agent": "source-locked-research-agent (comprobacion de texto)"})
        with urllib.request.urlopen(peticion, timeout=segundos) as r:
            crudo = r.read(5_000_000)
            tipo = r.headers.get("Content-Type", "")
        pagina = crudo.decode("utf-8", errors="replace")
        texto = a_texto(pagina) if "html" in tipo.lower() or "<html" in pagina[:2000].lower() else pagina
        return len(texto.strip()), None
    except Exception as error:
        return None, str(error)[:80]
