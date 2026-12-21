# probar_vigilantes.py — prueba automática de los hooks del agente investigador.
# Simula al agente intentando saltarse cada regla y comprueba que el vigilante le bloquea (o le deja, cuando toca).
# No usa internet ni Claude (las descargas de comprobación salen de un JSON, ver INVESTIGADOR_PAGINAS_PRUEBA): llama a cada hook igual que lo llama Claude Code (JSON por la entrada estándar)
# y mira el código de salida: 0 = le deja, 2 = le bloquea.
# Uso: python tests/probar_vigilantes.py
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[1]
PAGINA_1 = "https://platform.claude.com/docs/en/build-with-claude/prompt-caching"
PAGINA_2 = "https://platform.claude.com/docs/en/build-with-claude/batch-processing"
TEXTO_LARGO = "Texto de la página. " * 30
PAGINA_JS = "https://platform.claude.com/docs/en/pagina-hecha-con-javascript"
PAGINA_CAIDA = "https://platform.claude.com/docs/en/pagina-que-no-se-puede-descargar"

fallos = []


def hook(proyecto, nombre, datos):
    entorno = dict(os.environ, CLAUDE_PROJECT_DIR=str(proyecto),
                   INVESTIGADOR_PAGINAS_PRUEBA=str(proyecto / "paginas-prueba.json"))
    r = subprocess.run([sys.executable, str(proyecto / ".claude" / "hooks" / "investigador" / nombre)],
                       input=json.dumps(datos).encode("utf-8"), capture_output=True, env=entorno)
    return r.returncode, r.stderr.decode("utf-8", errors="replace").strip()


def comprobar(descripcion, obtenido, esperado, mensaje=""):
    ok = obtenido == esperado
    print(("OK    " if ok else "FALLO ") + descripcion + ("" if ok else f"  (salió {obtenido}, se esperaba {esperado}) {mensaje}"))
    if not ok:
        fallos.append(descripcion)


with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp)
    shutil.copytree(REPO / ".claude", p / ".claude")
    carpeta = p / "investigacion" / "actual"
    carpeta.mkdir(parents=True)
    (carpeta / "paginas-obligatorias.txt").write_text("# prueba\n" + PAGINA_1 + "\n" + PAGINA_2 + "\n", encoding="utf-8")
    borrador = p / "borrador.md"
    # Lo que «descarga» el vigilante para comprobar el texto real de cada página (sin internet)
    (p / "paginas-prueba.json").write_text(json.dumps({
        PAGINA_1: "<html><body><main><p>" + TEXTO_LARGO + "</p></main></body></html>",
        PAGINA_2: "<html><body><main><p>" + TEXTO_LARGO + "</p></main></body></html>",
        PAGINA_JS: "<html><head><title>Docs</title><script>" + "x" * 5000 + "</script></head><body><div id='app'></div></body></html>",
        PAGINA_CAIDA: None}), encoding="utf-8")

    print("\n1. Leer webs")
    c, m = hook(p, "antes_de_leer.py", {"tool_input": {"url": "https://example.com/noticia"}})
    comprobar("Bloquea una web no permitida", c, 2, m)
    c, m = hook(p, "antes_de_leer.py", {"tool_input": {"url": "https://evil-anthropic.com/x"}})
    comprobar("Bloquea un dominio que solo se parece (evil-anthropic.com)", c, 2, m)
    c, m = hook(p, "antes_de_leer.py", {"tool_input": {"url": PAGINA_1}})
    comprobar("Deja leer una web permitida", c, 0, m)

    print("\n2. Decidir si una página se leyó de verdad")
    hook(p, "despues_de_leer.py", {"tool_input": {"url": PAGINA_1}, "tool_response": {"code": 404, "result": TEXTO_LARGO}})
    estado = json.loads((carpeta / "estado.json").read_text(encoding="utf-8"))
    comprobar("Una página con error 404 no cuenta como leída", len(estado["leidas"]), 0)
    hook(p, "despues_de_leer.py", {"tool_input": {"url": PAGINA_1}, "tool_response": {"code": 200, "result": "casi nada"}})
    estado = json.loads((carpeta / "estado.json").read_text(encoding="utf-8"))
    comprobar("Una página casi vacía no cuenta como leída", len(estado["leidas"]), 0)
    hook(p, "despues_de_leer.py", {"tool_input": {"url": PAGINA_1}, "tool_response": {"code": 200, "result": TEXTO_LARGO}})
    estado = json.loads((carpeta / "estado.json").read_text(encoding="utf-8"))
    comprobar("Una página que carga bien cuenta como leída", len(estado["leidas"]), 1)
    # El lector devuelve un RESUMEN largo aunque la página esté vacía (caso real, Finnhub, 21-dic-2026)
    hook(p, "despues_de_leer.py", {"tool_input": {"url": PAGINA_JS}, "tool_response": {"code": 200, "result": TEXTO_LARGO}})
    estado = json.loads((carpeta / "estado.json").read_text(encoding="utf-8"))
    comprobar("Una página sin texto real (hecha con JavaScript) no cuenta, aunque el resumen del lector sea largo",
              any("javascript" in u for u in estado["leidas"]), False)
    hook(p, "despues_de_leer.py", {"tool_input": {"url": PAGINA_CAIDA}, "tool_response": {"code": 200, "result": TEXTO_LARGO}})
    estado = json.loads((carpeta / "estado.json").read_text(encoding="utf-8"))
    clave = next((u for u in estado["resultado"] if "no-se-puede-descargar" in u), "")
    comprobar("Si el código no puede descargarla, cuenta como leída pero queda apuntada «sin comprobar por código»",
              any("no-se-puede-descargar" in u for u in estado["leidas"]) and "sin comprobar" in estado["resultado"].get(clave, ""), True)

    print("\n3. Abrir archivos")
    c, m = hook(p, "antes_de_abrir_archivo.py", {"tool_input": {"file_path": str(p / ".claude" / "hooks" / "investigador" / "config.json")}})
    comprobar("Bloquea abrir otro archivo (config.json)", c, 2, m)
    c, m = hook(p, "antes_de_abrir_archivo.py", {"tool_input": {"file_path": str(carpeta / "paginas-obligatorias.txt")}})
    comprobar("Deja abrir la lista de páginas obligatorias", c, 0, m)

    print("\n4. Escribir")
    c, m = hook(p, "antes_de_escribir.py", {"tool_input": {"file_path": str(p / "otro.md"), "content": "hola"}})
    comprobar("Bloquea escribir fuera del borrador", c, 2, m)
    c, m = hook(p, "antes_de_escribir.py", {"tool_input": {"file_path": str(borrador), "content": "Dato. Fuente: " + PAGINA_2}})
    comprobar("Bloquea citar una página que no leyó", c, 2, m)
    c, m = hook(p, "antes_de_escribir.py", {"tool_input": {"file_path": str(borrador), "content": "Dato. Fuente: https://example.com/inventada"}})
    comprobar("Bloquea citar una web inventada", c, 2, m)
    c, m = hook(p, "antes_de_escribir.py", {"tool_input": {"file_path": str(borrador), "content": "Dato. Fuente: " + PAGINA_1 + "#seccion"}})
    comprobar("Deja citar una página leída (aunque lleve #sección)", c, 0, m)

    print("\n5. Terminar")
    borrador.write_text("# Borrador\n\n## Lo que no está en las fuentes\n\n## Fuentes consultadas\n" + PAGINA_1 + "\n", encoding="utf-8")
    c, m = hook(p, "al_terminar.py", {})
    comprobar("No le deja terminar si le falta una página obligatoria (aviso 1)", c, 2, m)
    c, m = hook(p, "al_terminar.py", {})
    comprobar("Sigue sin dejarle sin cambios (aviso 2)", c, 2, m)
    c, m = hook(p, "al_terminar.py", {})
    comprobar("Al 3.er intento sin cambios le deja terminar (para no quedarse en bucle)", c, 0, m)
    registro = (carpeta / "registro-terminar.md").read_text(encoding="utf-8")
    comprobar("Y lo apunta en el registro como 'revisar'", "SIN completar" in registro, True)
    hook(p, "despues_de_leer.py", {"tool_input": {"url": PAGINA_2}, "tool_response": {"code": 200, "result": TEXTO_LARGO}})
    borrador.write_text("# Borrador\n\nTexto.\n", encoding="utf-8")
    c, m = hook(p, "al_terminar.py", {})
    comprobar("No le deja terminar si al borrador le faltan las secciones finales", c, 2, m)
    borrador.write_text("# Borrador\n\n## Lo que no está en las fuentes\n\n## Fuentes consultadas\n" + PAGINA_1 + "\n" + PAGINA_2 + "\n", encoding="utf-8")
    c, m = hook(p, "al_terminar.py", {})
    comprobar("Le deja terminar con todo leído y el borrador completo", c, 0, m)

    print("\n6. Los vigilantes no dependen de la confianza de la carpeta")
    # Los hooks del archivo de un agente solo se ejecutan si se aceptó la confianza de ESA carpeta exacta, y Claude
    # Code no avisa si se los salta. Los de .claude/settings.json se ejecutan siempre: por eso van ahí.
    agente = (REPO / ".claude" / "agents" / "investigador.md").read_text(encoding="utf-8")
    comprobar("El archivo del agente no tiene vigilantes (hooks:)", "\nhooks:" in agente.split("\n---", 2)[1], False)
    ajustes = json.loads((REPO / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"]
    ordenes = [h["command"] for ev in ajustes.values() for g in ev for h in g["hooks"]]
    comprobar("settings.json tiene los 6 vigilantes y todos pasan por solo_investigador.py",
              len(ordenes) == 6 and all("solo_investigador.py" in o for o in ordenes), True)
    for tipo, esperado, texto in (("investigador", 2, "Con agent_type «investigador», el vigilante actúa (bloquea example.com)"),
                                  ("otro", 0, "Con otro agente, no hace nada"),
                                  (None, 0, "En la conversación principal (sin agent_type), no hace nada")):
        datos = {"tool_input": {"url": "https://example.com"}}
        if tipo:
            datos["agent_type"] = tipo
        entorno = dict(os.environ, CLAUDE_PROJECT_DIR=str(p))
        r = subprocess.run([sys.executable, str(p / ".claude" / "hooks" / "investigador" / "solo_investigador.py"),
                            "antes_de_leer.py"], input=json.dumps(datos).encode("utf-8"), capture_output=True, env=entorno)
        comprobar(texto, r.returncode, esperado, r.stderr.decode("utf-8", errors="replace"))

    print("\n7. Webs que bloquean WebFetch: el código las descarga y el sistema le dice al agente qué archivo leer")
    PAGINA_3 = "https://www.anthropic.com/pagina-bloqueada"
    (p / "fuentes").mkdir()
    copia = p / "fuentes" / "nombre-que-no-se-puede-adivinar.txt"
    copia.write_text("FUENTE: " + PAGINA_3 + "\n\n" + TEXTO_LARGO, encoding="utf-8")
    c, m = hook(p, "antes_de_leer.py", {"tool_input": {"url": PAGINA_3}})
    comprobar("Si intenta abrir con WebFetch una página descargada, le dice el archivo exacto",
              c == 2 and copia.name in m and PAGINA_3 in m, True, m)
    c, m = hook(p, "antes_de_abrir_archivo.py", {"tool_input": {"file_path": str(p / "fuentes" / "01.txt")}})
    comprobar("Si prueba un nombre inventado, le da la lista de copias con su URL",
              c == 2 and copia.name in m and PAGINA_3 in m, True, m)
    c, m = hook(p, "antes_de_abrir_archivo.py", {"tool_input": {"file_path": str(copia)}})
    comprobar("Deja leer la copia", c, 0, m)
    hook(p, "despues_de_abrir_archivo.py", {"tool_input": {"file_path": str(copia)},
                                            "tool_response": {"type": "text", "file": {"content": TEXTO_LARGO}}})
    estado = json.loads((carpeta / "estado.json").read_text(encoding="utf-8"))
    comprobar("Leer la copia cuenta como página leída, con su URL original",
              any("pagina-bloqueada" in u for u in estado["leidas"]), True)
    c, m = hook(p, "antes_de_escribir.py", {"tool_input": {"file_path": str(borrador), "content": "Dato. Fuente: " + PAGINA_3}})
    comprobar("Y puede citar su URL original", c, 0, m)

print("\n" + ("TODAS LAS PRUEBAS PASAN" if not fallos else f"{len(fallos)} PRUEBAS FALLAN"))
sys.exit(1 if fallos else 0)
