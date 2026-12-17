"""Regenera el mapa de EC-1 según JSON Canvas 1.0. Reemplaza la edición manual."""
import hashlib
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
MAPA = "Mapa-de-debida-diligencia.canvas"
# Cada fila tiene su propio color, nombre y número. El orden marca la lectura.
FILAS = [
    ("00 · Stripe en Ecuador", "#6164BD", [
        "README", "empresa/E01-Stripe", "hallazgos/D01-Prioridad",
        "hallazgos/C01-Caso", "Fuentes"]),
    ("01 · Pasarela", "#B55731", [
        "empresa/P01-Pasarela", "normativa/N08-Pagos", "hallazgos/H01-Habilitacion",
        "acciones/A01-Acceso", "evidencias/V01-Permiso"]),
    ("02 · Datos", "#11847C", [
        "empresa/P02-Datos", "normativa/N02-Datos", "hallazgos/H02-Transferencia",
        "acciones/A02-Destinos", "evidencias/V02-Trazas"]),
    ("03 · Alta", "#386DB6", [
        "empresa/P03-Alta", "normativa/N03-Comercio", "hallazgos/H03-Aceptacion",
        "acciones/A03-Versiones", "evidencias/V03-Prueba"]),
    ("04 · Otros deberes", "#795991", [
        "normativa/N04-Transparencia", "normativa/N06-Contratos",
        "normativa/N05-Software", "normativa/N01-COIP", "normativa/N07-Ciberseguridad"]),
]
RUTAS = [archivos for _, _, archivos in FILAS[1:4]]


def clave(nombre):
    return hashlib.sha256(nombre.encode()).hexdigest()[:16]


def generar():
    grupos, notas, flechas = [], [], []
    ancho, alto, salto_x, salto_y = 420, 355, 825, 595
    for i, (titulo, color, archivos) in enumerate(FILAS):
        y = i * salto_y
        grupos.append(dict(id=clave(titulo), type="group", label=titulo, color=color,
                           x=-405, y=y-65, width=4*salto_x+ancho+480, height=alto+112))
        for j, ruta in enumerate(archivos):
            notas.append(dict(id=clave(ruta), type="file", file=ruta+".md", color=color,
                              x=j*salto_x, y=y, width=ancho, height=alto))

    def unir(fila, columna, destino, posicion, texto):
        origen = clave(FILAS[fila][2][columna])
        final = clave(FILAS[destino][2][posicion])
        if fila != destino:
            lados = ("bottom", "top")
        elif columna < posicion:
            lados = ("right", "left")
        else:
            lados = ("left", "right")
        flechas.append(dict(id=clave(origen+final), fromNode=origen, toNode=final,
                            fromSide=lados[0], toSide=lados[1], fromEnd="none",
                            toEnd="arrow", color=FILAS[destino][1], label=texto))

    for j, texto in enumerate(["presenta a", "decide sobre", "aplica el caso", "se apoya en"]):
        unir(0, j, 0, j+1, texto)
    for i in range(1, 4):
        for j, texto in enumerate(["se rige por", "fundamenta", "se mitiga con", "se prueba con"]):
            unir(i, j, i, j+1, texto)
    unir(0, 0, 1, 0, "parte de")
    unir(0, 2, 1, 2, "prioriza")
    unir(1, 0, 2, 0, "genera datos")
    unir(2, 0, 3, 0, "incluye el alta")
    unir(4, 1, 4, 0, "si hay delegación")
    unir(3, 1, 4, 1, "rige la forma")
    unir(4, 1, 4, 2, "regula el uso")
    unir(3, 4, 4, 4, "exige seguridad")
    unir(4, 4, 4, 3, "mitiga riesgos")
    return {"nodes": grupos + notas, "edges": flechas}


if __name__ == "__main__":
    contenido = json.dumps(generar(), ensure_ascii=False, indent=2)
    (RAIZ / MAPA).write_text(contenido + "\n", encoding="utf-8")
    print(f"Generado {MAPA}")
