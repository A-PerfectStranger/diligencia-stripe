"""Simulaciones locales de V02 y V03. Solo datos ficticios e interfaz de bucle local."""
from dataclasses import dataclass, replace
from hashlib import sha256
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import unittest


@dataclass(frozen=True)
class Regla:
    destino: str
    pais: str
    finalidad: str
    garantia_hasta: int  # reloj sintético
    campos: frozenset


def entregar(puerto, regla, ahora, ruta, datos, autorizados):
    """Solo simula la rama de uso propio que depende de una garantía concreta."""
    if not regla or ahora >= regla.garantia_hasta:
        return False
    if ruta != (regla.destino, regla.pais, regla.finalidad):
        return False
    if not datos or not datos.keys() <= regla.campos & autorizados:
        return False
    conexion = HTTPConnection("127.0.0.1", puerto, timeout=2)
    try:
        conexion.request("POST", "/", json.dumps(datos), {"Content-Type": "application/json"})
        return conexion.getresponse().status == 204
    finally:
        conexion.close()


class Receptor(BaseHTTPRequestHandler):
    def do_POST(self):
        contenido = self.rfile.read(int(self.headers["Content-Length"]))
        self.server.recibidos.append(json.loads(contenido))
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


class Destinos(unittest.TestCase):
    regla = Regla("Entidad-F", "US", "fraude", 20, frozenset(["id", "importe", "diagnostico"]))
    titular = frozenset(["id", "importe"])
    ruta = ("Entidad-F", "US", "fraude")
    datos = {"id": "TEST01", "importe": 4000}

    @classmethod
    def setUpClass(cls):
        cls.servidor = HTTPServer(("127.0.0.1", 0), Receptor)
        cls.servidor.recibidos = []
        cls.hilo = Thread(target=cls.servidor.serve_forever, args=(0.05,), daemon=True)
        cls.hilo.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.hilo.join()
        cls.servidor.server_close()

    def setUp(self):
        self.servidor.recibidos.clear()
        self.assertTrue(self.enviar())
        self.assertEqual(self.servidor.recibidos, [self.datos])
        self.servidor.recibidos.clear()

    def enviar(self, regla=regla, ahora=10, ruta=ruta, datos=datos, titular=titular):
        return entregar(self.servidor.server_port, regla, ahora, ruta, datos, titular)

    def test_ruta_distinta(self):
        for ruta in [("F2","US","fraude"), ("Entidad-F","CA","fraude"), ("Entidad-F","US","ventas")]:
            with self.subTest(ruta=ruta):
                self.assertFalse(self.enviar(ruta=ruta))
        self.assertEqual(self.servidor.recibidos, [])

    def test_politica_ausente_o_caducada(self):
        self.assertFalse(self.enviar(regla=None))
        self.assertFalse(self.enviar(ahora=20))
        self.assertEqual(self.servidor.recibidos, [])

    def test_permiso_del_comercio_no_amplia_preferencia(self):
        self.assertFalse(self.enviar(datos=dict(self.datos, diagnostico="opcional")))
        self.assertEqual(self.servidor.recibidos, [])

    def test_reintento_tras_restriccion(self):
        nueva = replace(self.regla, campos=frozenset(["id"]))
        self.assertFalse(self.enviar(regla=nueva))
        self.assertEqual(self.servidor.recibidos, [])
        self.assertTrue(self.enviar(regla=nueva, datos={"id":"TEST01"}))
        self.assertEqual(self.servidor.recibidos, [{"id":"TEST01"}])


class Versiones(unittest.TestCase):
    def setUp(self):
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.raiz = Path(carpeta.name)
        self.archivo = self.raiz / "mensaje"
        self.huella = self.raiz / "sha256"
        self.archivo.write_bytes(b"TEST01|A|tarifa=10|aceptado")
        self.huella.write_text(self.calcular())
        # Testigo separado en la prueba. No implementa retención WORM ni sello.
        self.testigo = self.huella.read_text()

    def calcular(self):
        return sha256(self.archivo.read_bytes()).hexdigest()

    def coincide(self):
        return self.calcular() == self.huella.read_text() == self.testigo

    def test_recuperacion(self):
        (self.raiz / "version-B").write_bytes(b"TEST01|B|tarifa=20")
        self.assertTrue(self.coincide())
        self.assertIn(b"tarifa=10", self.archivo.read_bytes())

    def test_un_byte(self):
        self.archivo.write_bytes(self.archivo.read_bytes().replace(b"10", b"11"))
        self.assertFalse(self.coincide())

    def test_sustitucion_conjunta(self):
        self.archivo.write_bytes(b"TEST01|B|tarifa=20|aceptado")
        self.huella.write_text(self.calcular())
        self.assertEqual(self.calcular(), self.huella.read_text())
        self.assertFalse(self.coincide())


if __name__ == "__main__":
    unittest.main(verbosity=2)
