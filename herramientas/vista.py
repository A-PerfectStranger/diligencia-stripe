"""Vista HTML aproximada del Canvas. Respeta posiciones, tamaños, flechas y títulos."""
import json
import re
import sys
from html import escape
from pathlib import Path

sys.dont_write_bytecode = True
from mapa import MAPA, RAIZ
from valida import punto


def resumen(nota):
    parrafos = nota.read_text(encoding="utf-8").strip().split("\n\n")
    titulo = parrafos[0].strip("# ")
    intro = parrafos[1] if len(parrafos) > 1 else ""
    intro = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", intro)
    intro = re.sub(r"\[\[(?:[^|\]]+\|)?([^\]]+)\]\]", r"\1", intro)
    intro = re.sub(r"[*`]", "", intro)
    return f"<h1>{escape(titulo)}</h1><p>{escape(intro)}</p>"


def vista():
    plano = json.loads((RAIZ / MAPA).read_text(encoding="utf-8"))
    nodos = {n["id"]: n for n in plano["nodes"]}
    izq = min(n["x"] for n in nodos.values()) - 24
    sup = min(n["y"] for n in nodos.values()) - 80
    ancho = max(n["x"]+n["width"] for n in nodos.values()) - izq + 24
    alto = max(n["y"]+n["height"] for n in nodos.values()) - sup + 24
    yield """<!doctype html><html lang="es"><meta charset="utf-8"><title>EC-1 · Vista del mapa</title>
<style>
body {margin:0;font-family:Arial,sans-serif;background:#fafafa;color:#25272c}
svg {width:100%;display:block} h1 {font-size:26px;margin:0 0 14px}
p {font-size:17px;line-height:1.42;margin:0}
div {margin:16px}
text {font-size:16px;font-weight:600}
.titulo {font-size:27px}
</style>"""
    yield f'<svg viewBox="{izq} {sup} {ancho} {alto}" xmlns="http://www.w3.org/2000/svg">'
    for n in nodos.values():
        x, y, w, h, c = (n[k] for k in ("x", "y", "width", "height", "color"))
        caja = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" stroke="{c}" stroke-width="2"'
        if n["type"] == "group":
            yield caja+f' fill="{c}" fill-opacity=".06"/>'
            yield f'<text x="{x}" y="{y-12}" class="titulo" fill="{c}">{escape(n["label"])}</text>'
        else:
            ruta = RAIZ / n["file"]
            yield caja + ' fill="white"/>'
            yield f'<text x="{x}" y="{y-13}" fill="{c}">{escape(ruta.stem)}</text>'
            yield f'<foreignObject x="{x}" y="{y}" width="{w}" height="{h}">'
            yield '<div xmlns="http://www.w3.org/1999/xhtml">'+resumen(ruta)+'</div></foreignObject>'
    for e in plano["edges"]:
        x, y = punto(nodos[e["fromNode"]], e["fromSide"])
        a, b = punto(nodos[e["toNode"]], e["toSide"])
        c, t = e["color"], escape(e["label"])
        angulo = 90 if y < b else -90 if y > b else 0 if x < a else 180
        yield f'<path d="M{x} {y}L{a} {b}" stroke="{c}" stroke-width="3"/>'
        yield f'<path d="M-13 -7L0 0L-13 7Z" transform="translate({a} {b}) rotate({angulo})" fill="{c}"/>'
        yield f'<text text-anchor="middle" x="{(x+a)/2}" y="{(y+b)/2+6}" fill="#1d2129" stroke="#fafafa" stroke-width="8" paint-order="stroke">{t}</text>'
    yield "</svg></html>"


if __name__ == "__main__":
    if len(sys.argv) != 2 or Path(sys.argv[1]).suffix != ".html":
        sys.exit("Uso: python3 herramientas/vista.py ../vista.html")
    Path(sys.argv[1]).write_text("\n".join(vista()), encoding="utf-8")
