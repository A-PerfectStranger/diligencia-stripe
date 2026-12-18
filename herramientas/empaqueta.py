"""Crea un ZIP de la bóveda, sin historiales ni perfiles de trabajo."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from argparse import ArgumentParser
import sys
import subprocess

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = "GP2_Stripe_Ecuador"
INICIALES = "Integrantes de GP 2 · E. E. A. C., D. E. B. G., R. D. C. T., E. D. G. R., C. O. P. L. y M. S. T. L."


def archivos():
    for nombre in ("README.md", "Fuentes.md", "Uso-de-IA.md", "Informe-de-cumplimiento.md", "Mapa-de-debida-diligencia.canvas",
                   ".obsidian/app.json", ".obsidian/templates.json",
                   ".obsidian/appearance.json", ".obsidian/snippets/lectura.css"):
        yield RAIZ / nombre
    for directorio in ("empresa", "normativa", "hallazgos", "acciones", "evidencias",
                       "evidencias-ia", "exposicion", "plantillas", "herramientas"):
        for ruta in sorted((RAIZ / directorio).glob("*")):
            if ruta.suffix in {".md", ".py", ".pdf", ".png"} and not ruta.name.startswith("."):
                yield ruta


def crear(salida, integrantes):
    if RAIZ in salida.resolve().parents or salida.suffix != ".zip":
        raise ValueError("Escribe el ZIP fuera de la bóveda, con extensión .zip")
    if integrantes and RAIZ in integrantes.resolve().parents:
        raise ValueError("El listado privado debe estar fuera del repositorio")
    subprocess.run([sys.executable, str(RAIZ / "herramientas" / "valida.py")], check=True)
    lista = []
    if integrantes:
        for linea in integrantes.read_text(encoding="utf-8-sig").splitlines():
            nombre = " ".join(linea.lstrip("-* •").split())
            if not nombre:
                raise ValueError("Hay una línea sin nombre en la lista de integrantes")
            lista.append(nombre)
        if len(lista) != 6 or len(set(n.casefold() for n in lista)) != 6:
            raise ValueError("Se requieren seis integrantes distintos")
    # Comprobar todo el contenido antes de crear el archivo de destino.
    memoria = BytesIO()
    with ZipFile(memoria, "w") as z:
        for ruta in archivos():
            if ruta.is_symlink() or not ruta.is_file():
                raise ValueError(str(ruta))
            datos = ruta.read_bytes()
            if integrantes and ruta.name == "README.md":
                if datos.count(INICIALES.encode()) != 1:
                    raise ValueError("No se localizó la lista pública de iniciales en el README")
                personas = "\n".join("- " + n for n in lista).encode()
                datos = datos.replace(INICIALES.encode(), personas)
            entrada = ZipInfo(CARPETA + "/" + ruta.relative_to(RAIZ).as_posix(), (2026, 12, 18, 0, 0, 0))
            entrada.external_attr = 0o100644 << 16
            z.writestr(entrada, datos, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(memoria) as z:
        if z.testzip() is not None:
            raise ValueError("Error de integridad del ZIP")
        with salida.open("xb") as archivo:
            archivo.write(memoria.getbuffer())
        print(f"{salida.name} · {len(z.namelist())} archivos")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("salida", type=Path, help="ruta de un archivo nuevo fuera de la bóveda")
    cli.add_argument("--integrantes", type=Path, help="lista privada externa, una línea por integrante")
    opciones = cli.parse_args()
    crear(opciones.salida, opciones.integrantes)
