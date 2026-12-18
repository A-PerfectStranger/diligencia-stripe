"""Auditoría local de los formatos usados en esta bóveda. No consulta sitios web."""
import hashlib
import itertools
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
from mapa import MAPA, RAIZ, RUTAS, generar


def exigir(valor, mensaje):
    if not valor:
        raise ValueError(mensaje)


def objeto(pares):
    exigir(len(dict(pares)) == len(pares), "clave duplicada en JSON")
    return dict(pares)


def leer_json(ruta):
    return json.loads((RAIZ / ruta).read_text(encoding="utf-8"), object_pairs_hook=objeto)


def alcance(inicio, enlaces):
    vistos, pendientes = set(), [inicio]
    while pendientes:
        actual = pendientes.pop()
        if actual not in vistos:
            vistos.add(actual)
            pendientes.extend(enlaces.get(actual, []))
    return vistos


def caja(nodo):
    x, y = nodo["x"], nodo["y"]
    return x, y, x+nodo["width"], y+nodo["height"]


def toca(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def punto(nodo, lado):
    x, y, u, v = caja(nodo)
    return {"top": ((x+u)/2, y), "bottom": ((x+u)/2, v),
            "left": (x, (y+v)/2), "right": (u, (y+v)/2)}[lado]


def canvas():
    plano = leer_json(MAPA)
    nodos, flechas = plano["nodes"], plano["edges"]
    ids = [a["id"] for a in nodos + flechas]
    exigir(all(isinstance(i, str) and i for i in ids) and len(ids) == len(set(ids)),
           "identificadores vacíos o repetidos")
    grupos, fichas = [], {}
    for n in nodos:
        for k in ("x", "y", "width", "height"):
            exigir(type(n[k]) is int, "coordenada o dimensión no entera")
        exigir(n["width"] > 0 and n["height"] > 0, "dimensión inválida")
        if n["type"] == "group":
            exigir(n["label"].strip(), "grupo sin título")
            grupos.append(n)
        else:
            exigir(n["type"] == "file", "cada tarjeta debe representar un archivo")
            ruta = n["file"]
            exigir(ruta in NOTAS, f"falta la nota {ruta}")
            fichas[n["id"]] = n
    # La decisión, el caso y los hallazgos secundarios son referencias al mismo archivo.
    esperado = generar()
    exigir({n['id']: n.get('file') for n in nodos} ==
           {n['id']: n.get('file') for n in esperado['nodes']}, 'tarjetas distintas del diseño')
    exigir({(e['fromNode'], e['toNode'], e['label']) for e in flechas} ==
           {(e['fromNode'], e['toNode'], e['label']) for e in esperado['edges']},
           'relación distinta del diseño')
    for conjunto in (grupos, fichas.values()):
        for a, b in itertools.combinations(conjunto, 2):
            exigir(not toca(caja(a), caja(b)), f"solapamiento de {a['id']} y {b['id']}")
    for n in fichas.values():
        x, y, u, v = caja(n)
        exigir(sum(a <= x < u <= c and b <= y < v <= d
                   for a, b, c, d in map(caja, grupos)) == 1, f"grupo ambiguo en {n['file']}")
    arcos, segmentos = defaultdict(set), []
    for e in flechas:
        a, b = fichas[e["fromNode"]], fichas[e["toNode"]]
        etiqueta = e["label"].strip()
        exigir(etiqueta and e.get("toEnd", "arrow") == "arrow" and e.get("fromEnd", "none") == "none",
               f"falta relación dirigida en {e['id']}")
        exigir(b["file"] not in arcos[a["file"]], "flecha duplicada")
        arcos[a["file"]].add(b["file"])
        x, y = punto(a, e["fromSide"])
        u, v = punto(b, e["toSide"])
        # Las rutas de este plano usan conexiones rectas entre lados opuestos.
        ancho = 8 * len(etiqueta) + 36
        opciones = {("right","left"): y == v and u-x >= ancho,
                    ("left","right"): y == v and x-u >= ancho,
                    ("bottom","top"): x == u and v-y >= 280,
                    ("top","bottom"): x == u and y-v >= 280}
        exigir(opciones.get((e["fromSide"], e["toSide"])), f"espacio insuficiente en {etiqueta}")
        caja_linea = (min(x,u)-1, min(y,v)-1, max(x,u)+1, max(y,v)+1)
        caja_texto = ((x+u-ancho)/2, (y+v)/2-16, (x+u+ancho)/2, (y+v)/2+16)
        for n in fichas.values():
            if n not in (a,b):
                exigir(not toca(caja(n), caja_linea), f"cruce con {n['file']}")
            exigir(not toca(caja(n), caja_texto), f"etiqueta sobre {n['file']}")
        for rect in (caja_linea, caja_texto):
            exigir(not any(toca(rect, z) for z in segmentos), f"cruce en «{etiqueta}»")
        segmentos.extend([caja_linea, caja_texto])
    for ruta in RUTAS:
        for p, q in zip(ruta, ruta[1:]):
            exigir(q+".md" in arcos[p+".md"], f"falta {p} → {q}")
    # Solo las cadenas P → V son obligatoriamente salientes. El caso aporta
    # una prueba y el alta aporta datos, por lo que sus flechas son entrantes.
    vecinos = defaultdict(set)
    for origen, destinos in arcos.items():
        for destino in destinos:
            vecinos[origen].add(destino)
            vecinos[destino].add(origen)
    visibles = alcance("README.md", vecinos)
    exigir(visibles == {n["file"] for n in fichas.values()}, "hay tarjetas inaccesibles desde README")
    exigir({r for r in NOTAS if r.startswith("normativa/")} <= visibles, "faltan notas normativas")
    print(f"Canvas · {len(grupos)} grupos, {len(fichas)} tarjetas, {len(flechas)} flechas, 3 rutas íntegras")
    return visibles


def texto_visible(texto):
    # Los prompts citados literalmente y el código no crean enlaces Markdown.
    texto = re.sub(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$", "", texto)
    return re.sub(r"(?s)(`+).*?\1", "", texto)


def destino(origen, enlace, wiki):
    bruto = enlace.split("|", 1)[0].rstrip("\\").strip() if wiki else enlace
    if not wiki and urlsplit(bruto).scheme in ("https", "http", "mailto", "obsidian"):
        return None
    ruta, _, ancla = unquote(bruto).partition("#")
    if not ruta:
        final = origen
    else:
        if wiki and "/" not in ruta:
            opciones = [f for f in ARCHIVOS if Path(f).name in (ruta, ruta+".md")]
        else:
            base = RAIZ if wiki or ruta.startswith("/") else (RAIZ / origen).parent
            local = (base / ruta.lstrip("/")).resolve().relative_to(RAIZ).as_posix()
            opciones = [f for f in (local, local+".md") if f in ARCHIVOS]
        exigir(len(opciones) == 1, f"{origen} → {enlace} sin destino unívoco")
        final = opciones[0]
    if ancla and final in NOTAS:
        titulos = re.findall(r"(?m)^#{1,6}\s+(.+)$", NOTAS[final])
        anclas = {t.casefold() for t in titulos} | {t.casefold().replace(" ", "-") for t in titulos}
        exigir(ancla.casefold() in anclas or (ancla.startswith("^") and ancla in NOTAS[final]),
               f"sección inexistente en {origen} → {enlace}")
    return final


def validar():
    analisis = "Notas de análisis.md"
    for nombre in ["README.md", analisis, "Fuentes.md", "Uso-de-IA.md", "exposicion/Guion.md",
                   "Informe-de-cumplimiento.md", "acciones/Responsables.md",
                   "evidencias-ia/IA03-Astra.md", "evidencias-ia/IA04-Neon.md",
                   "exposicion/Difusion.md", "evidencias-ia/IA01-Fuente.md", "evidencias-ia/IA02-Decision.md"]:
        exigir(nombre in NOTAS, f"falta {nombre}")
    exigir("lectura" in leer_json(".obsidian/appearance.json")["enabledCssSnippets"]
           and (RAIZ / ".obsidian/snippets/lectura.css").is_file(), "falta estilo del mapa")
    # Huellas de la edición comprimida que se distribuye. Los originales
    # consultados y sus huellas se identifican por separado en Fuentes.md.
    copias = {
        "COMF-Libro-I.pdf": "16ecf60eba909c634a8e8fcfbd665e85c25ae7ba1dd98fecc77565009c974fdd",
        "Catastro-BCE.pdf": "d19419ff853eb194b91beb44b1274c34a02e6541e7b2b2ec07f719c53cd8cd9c",
        "Codificacion-BCE.pdf": "de275b2ccc82a6f9e373eca60ef84354c9bc63b6e4cb3c645090e0d6bbe862c7",
        "FTC-Orden.pdf": "5b341dab77eac010a33d0d65d409356f3d8d55e5e5bbc12b98cb0f4f7630464d",
        "FTC-Queja.pdf": "9fad1eff1a6ef9fc6194d681300435a8b6c2fca93bf4959b86b865cdc3c20cb5",
        "Pasarela.pdf": "7af2ed89bf12af10f094fd441f6f1c1ccb911fb7da982f38ad1163a02b0062e3",
    }
    for nombre, huella in copias.items():
        copia = RAIZ / "exposicion" / nombre
        exigir(hashlib.sha256(copia.read_bytes()).hexdigest() == huella,
               f"verificar edición y paginación de {nombre}")
    print(f"Adjuntos · {len(copias)} PDF locales verificados por SHA-256")
    for ruta in (RAIZ / ".obsidian").glob("*.json"):
        leer_json(ruta)
    grafo = {MAPA: canvas()}
    internos = 0
    for nombre, nota in NOTAS.items():
        exigir(nota.strip(), f"archivo vacío {nombre}")
        grafo[nombre] = set()
        texto = texto_visible(nota)
        for wiki, patron in [(True, r"\[\[([^\n\]]+)\]\]"), (False, r"\]\(<?([^\s>\)]+)>?(?:\s+[^)]*)?\)")]:
            for enlace in re.findall(patron, texto):
                archivo = destino(nombre, enlace, wiki)
                if archivo:
                    internos += 1
                    grafo[nombre].add(archivo)
    exigir(MAPA in grafo["README.md"], "README no enlaza el Canvas")
    exigir(analisis in grafo["README.md"], "README no enlaza la síntesis")
    imprescindibles = {f + ".md" for ruta in RUTAS for f in ruta}
    imprescindibles.update(f for f in NOTAS if f.startswith("normativa/"))
    imprescindibles.update({"empresa/E01-Stripe.md", "hallazgos/C01-Caso.md",
                            "hallazgos/D01-Prioridad.md", "Fuentes.md", MAPA})
    faltantes = imprescindibles - grafo[analisis]
    exigir(not faltantes, f"enlaces pendientes en la síntesis: {sorted(faltantes)}")
    for ruta in RUTAS:
        for origen, siguiente in zip(ruta, ruta[1:]):
            exigir(siguiente+".md" in grafo[origen+".md"], f"salto sin enlace: {origen} → {siguiente}")
    # Exigir que incluso sin Canvas se puedan seguir todas las notas.
    perdidos = set(NOTAS) - alcance("README.md", {k: v for k, v in grafo.items() if k != MAPA})
    social = r"https://x[.]com/[^/ )]+/status/\d+"
    urls = re.findall(social, NOTAS["README.md"])
    exigir(len(urls) == 1 and urls == re.findall(social, NOTAS["exposicion/Difusion.md"]),
           "comprobar la publicación en README y Difusión")
    fuentes = set(re.findall(r"\]\((https?://[^)#\s]+)", NOTAS["Fuentes.md"]))
    for nombre, nota in NOTAS.items():
        citadas = set(re.findall(r"\]\((https?://[^)#\s]+)", texto_visible(nota)))
        exigir(citadas <= fuentes | set(urls), f"faltan referencias en Fuentes para {nombre}")
    exigir(not perdidos, f"notas inaccesibles desde README: {sorted(perdidos)}")
    print(f"Markdown · {len(NOTAS)} notas, {internos} enlaces internos válidos, sin notas aisladas")


if __name__ == "__main__":
    ARCHIVOS = {f.relative_to(RAIZ).as_posix() for f in RAIZ.rglob("*")
                if f.is_file() and not any(p.startswith(".") for p in f.relative_to(RAIZ).parts)}
    NOTAS = {f: (RAIZ / f).read_text(encoding="utf-8") for f in ARCHIVOS if f.endswith(".md")}
    try:
        validar()
    except (ValueError, KeyError, TypeError, OSError) as error:
        sys.exit(f"Error de validación · {error}")
