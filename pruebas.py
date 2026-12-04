"""Pruebas automáticas del proyecto integrado de cuatro ejercicios."""

import unittest

from alertas import MonitorCorriente, buscar_lineal
from caudal import simular_caudal
from eficiencia import evaluar_factor_potencia
from registros import consultar_registro

HISTORIAL = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000


class PruebasRegistros(unittest.TestCase):
    def test_nombre(self):
        direccion, datos = consultar_registro("Corriente L1")
        self.assertEqual(direccion, "0x06")
        self.assertEqual(datos["unidad"], "A")

    def test_hexadecimal(self):
        direccion, datos = consultar_registro("0x46")
        self.assertEqual(direccion, "0x46")
        self.assertEqual(datos["formato"], "Float32")

    def test_desconocido(self):
        self.assertIsNone(consultar_registro("0xFF")[1])

    def test_tipo_invalido(self):
        with self.assertRaises(TypeError):
            consultar_registro(123)


class PruebasAlertas(unittest.TestCase):
    def setUp(self):
        self.monitor = MonitorCorriente(HISTORIAL)

    def test_sin_alarma(self):
        self.assertFalse(self.monitor.evaluar(12.8)["alarma"])

    def test_alarma_historica(self):
        self.assertTrue(self.monitor.evaluar(30.2)["alarma"])

    def test_alarma_nueva(self):
        estado = self.monitor.evaluar(31.0)
        self.assertTrue(estado["alarma"])
        self.assertFalse(estado["existe_en_historial"])

    def test_invalido(self):
        with self.assertRaises(ValueError):
            self.monitor.evaluar(float("nan"))

    def test_comparacion_original(self):
        self.assertTrue(buscar_lineal(HISTORIAL, 12.8))
        self.assertFalse(buscar_lineal(HISTORIAL, 35.0))


class PruebasCaudal(unittest.TestCase):
    def test_apertura(self):
        self.assertEqual(
            simular_caudal(8.0, 1)[0][2], "Abrir electroválvula"
        )

    def test_zona_optima(self):
        self.assertEqual(
            simular_caudal(15.0, 1)[0][2], "Mantener zona óptima"
        )

    def test_compuerta(self):
        self.assertEqual(
            simular_caudal(21.0, 1)[0][2],
            "Cerrar parcialmente compuerta"
        )

    def test_parada(self):
        self.assertEqual(
            simular_caudal(26.0)[0][2], "PARADA POR ALARMA"
        )

    def test_limite_ciclos(self):
        self.assertEqual(len(simular_caudal(8.0)), 50)


class PruebasEficiencia(unittest.TestCase):
    def test_conversion_decimal(self):
        self.assertTrue(evaluar_factor_potencia("0,5")["bajo_estandar"])

    def test_dentro_del_estandar(self):
        self.assertFalse(evaluar_factor_potencia("1")["bajo_estandar"])

    def test_entrada_mala(self):
        with self.assertRaises(ValueError):
            evaluar_factor_potencia("abc")

    def test_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            evaluar_factor_potencia("1.5")


if __name__ == "__main__":
    unittest.main(verbosity=2)
