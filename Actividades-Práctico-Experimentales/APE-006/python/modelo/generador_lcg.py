"""Modelo que genera números pseudoaleatorios usando el método LCG."""

import numpy as np

from modelo.configuracion import ConfiguracionLCG


class GeneradorLCG:
    def __init__(self, configuracion: ConfiguracionLCG):
        self.configuracion = configuracion
        self.estado_actual = configuracion.semilla
        self.huella_secuencia = 0

    def generar(self, cantidad: int) -> np.ndarray:
        """Genera 'cantidad' valores en el intervalo [0, 1)."""
        if cantidad <= 0:
            raise ValueError("La cantidad de números debe ser mayor que cero.")

        valores = np.empty(cantidad, dtype=np.float64)
        cfg = self.configuracion

        for i in range(cantidad):
            # Fórmula LCG: X(n+1) = (a * X(n) + c) módulo m.
            self.estado_actual = (
                cfg.multiplicador * self.estado_actual + cfg.incremento
            ) % cfg.modulo

            # Al dividir para m, el estado se transforma en un valor entre 0 y 1.
            valores[i] = self.estado_actual / cfg.modulo

            # Huella sencilla para comparar las secuencias entre lenguajes.
            self.huella_secuencia = (self.huella_secuencia * 31 + self.estado_actual) % 1_000_000_007

        return valores
