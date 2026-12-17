"""Crea un ZIP de la bóveda, sin historiales ni perfiles de trabajo."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from argparse import ArgumentParser
import sys
import subprocess

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = "GP2_Stripe_Ecuador"
INICIALES = "Integrantes de GP 2 · E. E. A. C., D. E. B. G., R. D. C. T., E. D. G. R., C. O. P. L. y M. S. T. L."


def archivos():
    for nombre in ("README.md", "Fuentes.md", "Uso-de-IA.md", "Mapa-de-debida-diligencia.canvas",
                   ".obsidian/app.json", ".obsidian/templates.json"):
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
    with ZipFile(salida, "x") as z:
        for ruta in archivos():
            if ruta.is_symlink() or not ruta.is_file():
                raise ValueError(str(ruta))
            datos = ruta.read_bytes()
            if integrantes and ruta.name == "README.md":
                nombres = integrantes.read_text(encoding="utf-8").strip().splitlines()
                if len(nombres) != 6 or datos.count(INICIALES.encode()) != 1:
                    raise ValueError("Se esperan seis líneas y una lista de iniciales en el README")
                datos = datos.replace(INICIALES.encode(), "\n".join(nombres).encode())
            entrada = ZipInfo(CARPETA + "/" + ruta.relative_to(RAIZ).as_posix(), (2026, 12, 17, 0, 0, 0))
            entrada.external_attr = 0o100644 << 16
            z.writestr(entrada, datos, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(salida) as z:
        if z.testzip() is not None:
            raise ValueError("Error de integridad del ZIP")
        print(f"{salida.name} · {len(z.namelist())} archivos")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("salida", type=Path, help="ruta de un archivo nuevo fuera de la bóveda")
    cli.add_argument("--integrantes", type=Path, help="lista privada externa, una línea por integrante")
    opciones = cli.parse_args()
    crear(opciones.salida, opciones.integrantes)
