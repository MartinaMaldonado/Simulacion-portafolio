import unittest
import numpy as np
from src.aceptacion_rechazo import generar_muestra, calcular_eficiencia

class TestAceptacionRechazo(unittest.TestCase):
    def test_reproducibilidad(self):
        a = generar_muestra(100, potencia=1, semilla=10)
        b = generar_muestra(100, potencia=1, semilla=10)
        np.testing.assert_array_equal(a[0], b[0])
        np.testing.assert_array_equal(a[1], b[1])
        np.testing.assert_array_equal(a[2], b[2])

    def test_conteo_y_eficiencia(self):
        mask = np.array([True, False, True, False])
        na, nr, e = calcular_eficiencia(mask)
        self.assertEqual((na, nr), (2, 2))
        self.assertEqual(e, 50.0)

    def test_tamano_invalido(self):
        with self.assertRaises(ValueError):
            generar_muestra(0)

if __name__ == "__main__":
    unittest.main()
