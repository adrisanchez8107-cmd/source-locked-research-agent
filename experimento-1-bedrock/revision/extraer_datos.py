# Saca cada dato de un borrador, le asigna la URL que se cita para él y hace las
# comprobaciones mecánicas (sin IA): ¿está en la lista?, ¿la abrió el agente?,
# ¿las citas literales entre comillas aparecen tal cual en la página?
import sys, re, json
from pathlib import Path

E = Path(sys.argv[1]); tanda = sys.argv[2]; etiqueta = sys.argv[3]
R = E/'resultados'/tanda; PAG = E/'revision'/'paginas'
oblig = [l.strip() for l in (E/'con-vigilantes/investigacion/actual/paginas-obligatorias.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
URL = re.compile(r'https://[^\s)>`"*]+')
def limpia(u): return re.sub(r'[.,;:]+$', '', u)

# páginas abiertas por el agente
if (R/'registro-paginas.md').exists():
    leidas = {limpia(u) for l in (R/'registro-paginas.md').read_text(encoding='utf-8').splitlines() if '| leída' in l for u in URL.findall(l)}
    fuente_lectura = 'registro de los vigilantes'
else:
    leidas = {limpia(u) for u in URL.findall((R/'paginas-abiertas.md').read_text(encoding='utf-8'))}
    fuente_lectura = 'llamadas a WebFetch de su conversación'

def texto_pagina(u):
    nombre = u.rstrip('/').split('/')[-1].replace('.html','')
    f = PAG/(nombre+'.md')
    if f.exists(): return f.read_text(encoding='utf-8')
    return None
def norm(s):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)      # enlaces markdown -> texto
    s = re.sub(r'\\(.)', r'\1', s)                      # escapes de markdown: \+ -> +
    s = s.replace('`','').replace('*','').replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    return re.sub(r'\s+',' ',s).lower().strip()

lineas = (R/'borrador.md').read_text(encoding='utf-8').splitlines()
# 1) URL de "Fuente" de cada sección (## o ###)
secciones = []  # (inicio, titulo)
for i,l in enumerate(lineas):
    if re.match(r'#{2,3} ', l): secciones.append((i, l.lstrip('# ').strip()))
def seccion_de(i):
    s = None
    for ini,t in secciones:
        if ini <= i: s = (ini,t)
    return s
fuente_sec = {}
for i,l in enumerate(lineas):
    if 'Fuente' in l and URL.search(l):
        s = seccion_de(i)
        if s: fuente_sec.setdefault(s[0], limpia(URL.search(l).group()))

datos = []; fuentes = []; contexto_url = None; parar = False
for i,l in enumerate(lineas):
    s = seccion_de(i)
    if s and re.match(r'(Lo que no está|Fuentes consultadas)', s[1]): parar = True
    if parar or not s: continue
    st = l.strip()
    if not st: contexto_url = None; continue
    if st.startswith('#'): contexto_url = None; continue
    urls = [limpia(u) for u in URL.findall(st)]
    citas = [c for c in re.findall(r'"([^"]{6,})"', st)]
    if re.search(r'\*\*Fuente', st):
        u = urls[0] if urls else None; t = texto_pagina(u) if u else None
        fuentes.append({'linea': i+1, 'seccion': s[1], 'url': u,
            'citas': [{'cita': c, 'literal_en_pagina': (norm(c) in norm(t)) if t else None} for c in citas]})
        continue
    es_dato = st.startswith(('-', '*')) or st.startswith('**') or re.match(r'\d+\.', st)
    if not es_dato:
        if urls and st.endswith(':'): contexto_url = urls[0]
        continue
    if re.search(r'^\W*\*\*(Datos concretos|Qué es)?:?\*\*:?\s*$', st): continue
    if st.endswith(':') and not urls and len(st) < 60: continue
    propio = 'ejemplo propio' in st.lower()
    if urls: u, tipo = urls[0], 'en la misma línea'
    elif contexto_url: u, tipo = contexto_url, 'en la frase que introduce la lista'
    elif s[0] in fuente_sec: u, tipo = fuente_sec[s[0]], 'la "Fuente" de su apartado'
    else: u, tipo = None, 'ninguna'
    t = texto_pagina(u) if u else None
    datos.append({'id': f'{etiqueta}{len(datos)+1:03d}', 'linea': i+1, 'seccion': s[1], 'texto': st,
        'ejemplo_propio': propio, 'url': u, 'url_asignada_por': tipo,
        'en_lista_obligatoria': (u in oblig) if u else None,
        'abierta_por_el_agente': (u in leidas) if u else None,
        'citas_entre_comillas': [{'cita': c, 'literal_en_pagina': (norm(c) in norm(t)) if t else None} for c in citas]})

out = {'tanda': tanda, 'etiqueta': etiqueta, 'como_se_sabe_si_la_abrio': fuente_lectura,
       'paginas_abiertas': sorted(leidas), 'datos': datos, 'fuentes': fuentes}
(E/'revision'/f'datos-{tanda}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
# versión ciega para los revisores: sin decir de qué tanda es
ciego = [{'id': d['id'], 'seccion': d['seccion'], 'texto': d['texto'], 'url': d['url'], 'ejemplo_propio': d['ejemplo_propio']} for d in datos]
(E/'revision'/f'ciego-{etiqueta}.json').write_text(json.dumps(ciego, ensure_ascii=False, indent=1), encoding='utf-8')
n = len(datos)
print(tanda, etiqueta, 'datos:', n, '| sin URL:', sum(d['url'] is None for d in datos),
      '| URL fuera de lista:', sum(d['url'] is not None and not d['en_lista_obligatoria'] for d in datos),
      '| URL no abierta:', sum(d['url'] is not None and not d['abierta_por_el_agente'] for d in datos),
      '| citas literales:', sum(len(d['citas_entre_comillas']) for d in datos)+sum(len(f['citas']) for f in fuentes),
      '| no encontradas literal:', sum(not c['literal_en_pagina'] for d in datos for c in d['citas_entre_comillas'])+sum(not c['literal_en_pagina'] for f in fuentes for c in f['citas']),
      '| ejemplos propios:', sum(d['ejemplo_propio'] for d in datos))
