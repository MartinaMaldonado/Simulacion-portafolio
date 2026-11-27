import unittest
import tempfile
from pathlib import Path
import numpy as np
from simulacion.modelo import simular, transformar, densidad
from simulacion.controlador import Controlador


class TestSimulacion(unittest.TestCase):
    def test_formula(self):
        np.testing.assert_allclose(transformar([0, 0.5, 0.75], 0.5), [0, 2*np.log(2), 4*np.log(2)])

    def test_validacion(self):
        for tasa in (0, -1, np.nan, np.inf):
            with self.assertRaises(ValueError):
                transformar([0.5], tasa)
        for u in (-0.1, 1, np.nan):
            with self.assertRaises(ValueError):
                transformar([u], 1)
        with self.assertRaises(ValueError):
            simular(n=0)

    def test_muestras_y_estadisticas(self):
        r = simular()
        self.assertEqual(len(r.uniformes), 10000)
        self.assertTrue(np.all((r.uniformes >= 0) & (r.uniformes < 1)))
        for tasa, x in r.exponenciales.items():
            self.assertEqual(len(x), 10000)
            self.assertTrue(np.all(x >= 0))
            np.testing.assert_allclose(x * tasa, r.exponenciales[1.0])
        np.testing.assert_allclose(r.tabla['Media teórica'], [2, 1, .5])
        np.testing.assert_allclose(r.tabla['Varianza teórica'], [4, 1, .25])
        self.assertLess(r.tabla['Error media (%)'].max(), 5)
        self.assertLess(r.tabla['Error varianza (%)'].max(), 5)

    def test_semilla_y_tasa_adicional(self):
        a, b = simular(), simular(tasa_principal=3)
        np.testing.assert_array_equal(a.uniformes, b.uniformes)
        self.assertIn(3, b.exponenciales)
        self.assertEqual(len(b.tabla), 4)

    def test_densidad(self):
        np.testing.assert_allclose(densidad([-1, 0, 1], 2), [0, 2, 2*np.exp(-2)])

    def test_exportacion(self):
        c = Controlador()
        c.ejecutar(10000, 42, .5)
        with tempfile.TemporaryDirectory() as d:
            c.exportar(d)
            for f in ('muestras.csv', 'estadisticas.csv', 'resumen.txt', 'uniforme.png', 'exponencial.png', 'comparacion_lambda.png'):
                self.assertGreater((Path(d)/f).stat().st_size, 0)
            self.assertEqual(len((Path(d)/'muestras.csv').read_text().splitlines()), 10001)


if __name__ == '__main__':
    unittest.main()
