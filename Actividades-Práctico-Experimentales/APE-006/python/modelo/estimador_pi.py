"""Estimación complementaria de pi mediante el método Monte Carlo."""

import math
import numpy as np


def estimar_pi(datos: np.ndarray) -> dict:
    """Usa cada par (x,y) como un punto dentro del cuadrado unidad."""
    cantidad_pares = len(datos) // 2
    if cantidad_pares == 0:
        raise ValueError("Se necesitan al menos dos números para estimar pi.")

    pares = datos[: cantidad_pares * 2].reshape(-1, 2)
    dentro = np.count_nonzero(pares[:, 0] ** 2 + pares[:, 1] ** 2 <= 1.0)
    estimado = 4.0 * dentro / cantidad_pares

    return {
        "pi_estimado": estimado,
        "error_absoluto": abs(estimado - math.pi),
        "cantidad_pares": cantidad_pares,
    }
