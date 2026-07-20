import unittest
from venta import calcular_total


class TestCalcularTotal(unittest.TestCase):

    def test_calculo_normal(self):
        resultado = calcular_total(100, 10, 15)
        self.assertEqual(resultado, 103.5)

    def test_subtotal_negativo(self):
        with self.assertRaises(ValueError):
            calcular_total(-100, 10, 15)

    def test_descuento_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(100, 120, 15)

    def test_valor_no_numerico(self):
        with self.assertRaises(TypeError):
            calcular_total("100", 10, 15)


if __name__ == "__main__":
    unittest.main()
