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


def estado(autorizada: bool, liquidacion_confirmada: bool) -> str:
    if not autorizada:
        return "REVISAR" if liquidacion_confirmada else "SIN AUTORIZAR"
    return "ACREDITADA" if liquidacion_confirmada else "PENDIENTE DE LIQUIDACIÓN"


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

    def test_autorizacion_sin_abono(self):
        self.assertEqual(estado(True, False), "PENDIENTE DE LIQUIDACIÓN")

    def test_abono_confirmado(self):
        self.assertEqual(estado(True, True), "ACREDITADA")

    def test_eventos_incoherentes(self):
        self.assertEqual(estado(False, True), "REVISAR")


if __name__ == "__main__":
    unittest.main(verbosity=2)
