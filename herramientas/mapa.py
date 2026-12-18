"""Regenera el mapa de EC-1 según JSON Canvas 1.0. Protege las modificaciones manuales."""
import hashlib
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
MAPA = "Mapa-de-debida-diligencia.canvas"
COLORES = ["#6164BD", "#B55731", "#11847C", "#386DB6", "#795991"]
RUTAS = [
    ["empresa/P01-Pasarela", "normativa/N08-Pagos", "hallazgos/H01-Habilitacion",
     "acciones/A01-Acceso", "evidencias/V01-Permiso"],
    ["empresa/P02-Datos", "normativa/N02-Datos", "hallazgos/H02-Transferencia",
     "acciones/A02-Destinos", "evidencias/V02-Trazas"],
    ["empresa/P03-Alta", "normativa/N03-Comercio", "hallazgos/H03-Aceptacion",
     "acciones/A03-Versiones", "evidencias/V03-Prueba"],
]


def clave(nombre):
    return hashlib.sha256(nombre.encode()).hexdigest()[:16]


def generar():
    grupos, notas, flechas = [], [], []
    ancho, alto, paso, fila = 475, 315, 860, 700
    titulos = ["Marco conexo", "Proceso", "Norma", "Riesgo", "Acción", "Evidencia", "Caso comparable"]
    inicio = ["README", "empresa/E01-Stripe", "hallazgos/D01-Prioridad", "Fuentes", "exposicion/Guion"]
    pie = ["normativa/N05-Software", "normativa/N06-Contratos", RUTAS[1][2], inicio[2], RUTAS[2][2]]
    otras = ["normativa/N07-Ciberseguridad", "normativa/N01-COIP", "normativa/N04-Transparencia"]
    ids = {}

    def grupo(titulo, x, y, w, h, color):
        grupos.append(dict(id=clave(titulo), type="group", label=titulo, color=color,
                           x=x-42, y=y-65, width=w+84, height=h+110))

    def ficha(i, j, ruta):
        # El caso, la decisión y algunos hallazgos se reutilizan sin duplicar archivos.
        ids[i,j] = clave(f"{i}/{j}/{ruta}")
        notas.append(dict(id=ids[i,j], type="file", file=ruta+".md", color=COLORES[i],
                          x=j*paso, y=i*fila, width=ancho, height=alto))

    for i, inicio_x, titulo, archivos in [
        (0, 1, "00 · Abrir y decidir", inicio),
        (4, 0, "04 · Licencia", pie[:2]),
        (4, 4, "05 · Otras prioridades", pie[2:]),
    ]:
        grupo(titulo, inicio_x*paso, i*fila, paso*(len(archivos)-1)+ancho, alto, COLORES[i])
        for j, ruta in enumerate(archivos, inicio_x):
            ficha(i, j, ruta)
    for j, titulo in enumerate(titulos):
        grupo(titulo, j*paso, fila, ancho, 2*fila+alto, "#60718B")
    for i, ruta in enumerate(RUTAS, 1):
        for j, archivo in enumerate([otras[i-1], *ruta, "hallazgos/C01-Caso"]):
            ficha(i, j, archivo)

    def unir(i, j, k, l, texto):
        a, b = ids[i,j], ids[k,l]
        if i == k:
            lados = ("right", "left") if j < l else ("left", "right")
        else:
            lados = ("bottom", "top") if i < k else ("top", "bottom")
        flechas.append(dict(id=clave(a+b), fromNode=a, toNode=b,
                            fromSide=lados[0], toSide=lados[1], fromEnd="none",
                            toEnd="arrow", color=COLORES[k], label=texto))

    unir(0, 1, 0, 2, "presenta")
    unir(0, 2, 0, 3, "motiva")
    unir(0, 3, 0, 4, "cita")
    unir(0, 5, 0, 4, "abre")
    for i in range(1, 4):
        unir(i, 1, i, 0, ["", "exige", "remite a", "nexo público"][i])
        for j, texto in enumerate(["se rige por", "sustenta", "se trata con", "se prueba con"], 1):
            unir(i, j, i, j+1, texto)
        unir(i, 6, i, 5, "inspira")
    unir(0, 3, 1, 3, "prioriza")
    unir(0, 1, 1, 1, "describe")
    unir(0, 5, 1, 5, "muestra")
    unir(1, 1, 2, 1, "genera")
    unir(3, 1, 2, 1, "aporta")
    unir(3, 1, 4, 1, "se rige por")
    unir(4, 1, 4, 0, "pacta uso")
    unir(4, 5, 4, 4, "evalúa")
    unir(4, 5, 4, 6, "evalúa")
    return {"nodes": grupos + notas, "edges": flechas}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reemplazar", action="store_true", help="sobrescribe cambios manuales")
    args = parser.parse_args()
    contenido = json.dumps(generar(), ensure_ascii=False, indent=2) + "\n"
    ruta = RAIZ / MAPA
    if ruta.exists() and ruta.read_text(encoding="utf-8") != contenido and not args.reemplazar:
        parser.error("Canvas diferente. Guarda una copia antes de usar --reemplazar.")
    ruta.write_text(contenido, encoding="utf-8")
    print(f"Generado {MAPA}")
