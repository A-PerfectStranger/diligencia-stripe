"""Prueba educativa del criterio de V01 con datos ficticios. No accede a sistemas reales."""
from dataclasses import dataclass, replace
from typing import Optional
import unittest


@dataclass(frozen=True)
class Permiso:
    titular: str
    servicio: str
    medio: str
    canal: str
    vigente: bool
    catastro_concuerda: bool


def revisar(permiso: Optional[Permiso]) -> str:
    """Compara una configuración fija de EC-1 con una ficha ya revisada por Jurídico."""
    if permiso is None or not permiso.vigente:
        return "BLOQUEAR"
    if (permiso.titular, permiso.servicio, permiso.medio, permiso.canal) != (
        "SOCIEDAD-DE-PRUEBA", "pasarela", "tarjeta", "web"
    ):
        return "BLOQUEAR"
    if not permiso.catastro_concuerda:
        return "BLOQUEAR"
    return "CONTINUAR REVISIÓN"


@dataclass(frozen=True)
class Movimiento:
    referencia: str
    centavos_netos: int
    moneda: str
    comercio: str


def estado(orden: Optional[Movimiento], abono: Optional[Movimiento]) -> str:
    """Conciliar un pedido autorizado y su abono confirmado. Solo pagos completos."""
    if orden is None:
        return "REVISAR" if abono is not None else "SIN AUTORIZAR"
    if abono is None:
        return "PENDIENTE DE LIQUIDACIÓN"
    return "ACREDITADA" if orden == abono else "REVISAR"


class Ensayo(unittest.TestCase):
    ficha = Permiso("SOCIEDAD-DE-PRUEBA", "pasarela", "tarjeta", "web", True, True)

    def test_solo_solicitud(self):
        self.assertEqual(revisar(None), "BLOQUEAR")

    def test_otro_titular(self):
        self.assertEqual(revisar(replace(self.ficha, titular="ADQUIRENTE")), "BLOQUEAR")

    def test_otro_servicio(self):
        self.assertEqual(revisar(replace(self.ficha, servicio="agregación")), "BLOQUEAR")

    def test_otro_medio(self):
        self.assertEqual(revisar(replace(self.ficha, medio="transferencia")), "BLOQUEAR")

    def test_otro_canal(self):
        self.assertEqual(revisar(replace(self.ficha, canal="presencial")), "BLOQUEAR")

    def test_revocado(self):
        self.assertEqual(revisar(replace(self.ficha, vigente=False)), "BLOQUEAR")

    def test_discrepancia_registral(self):
        self.assertEqual(revisar(replace(self.ficha, catastro_concuerda=False)), "BLOQUEAR")

    def test_coincidencia_solo_abre_revision(self):
        self.assertEqual(revisar(self.ficha), "CONTINUAR REVISIÓN")

    pedido = Movimiento("PEDIDO-01", 4000, "USD", "TIENDA-A")

    def test_autorizacion_sin_abono(self):
        self.assertEqual(estado(self.pedido, None), "PENDIENTE DE LIQUIDACIÓN")

    def test_abono_confirmado(self):
        abono = Movimiento("PEDIDO-01", 4000, "USD", "TIENDA-A")
        self.assertEqual(estado(self.pedido, abono), "ACREDITADA")

    def test_eventos_incoherentes(self):
        self.assertEqual(estado(None, self.pedido), "REVISAR")

    def test_falta_autorizacion(self):
        self.assertEqual(estado(None, None), "SIN AUTORIZAR")

    def test_otro_pedido(self):
        self.assertEqual(estado(self.pedido, replace(self.pedido, referencia="PEDIDO-02")), "REVISAR")

    def test_otro_importe(self):
        self.assertEqual(estado(self.pedido, replace(self.pedido, centavos_netos=3999)), "REVISAR")

    def test_otra_moneda(self):
        self.assertEqual(estado(self.pedido, replace(self.pedido, moneda="EUR")), "REVISAR")

    def test_otro_comercio(self):
        self.assertEqual(estado(self.pedido, replace(self.pedido, comercio="TIENDA-B")), "REVISAR")


if __name__ == "__main__":
    unittest.main(verbosity=2)
