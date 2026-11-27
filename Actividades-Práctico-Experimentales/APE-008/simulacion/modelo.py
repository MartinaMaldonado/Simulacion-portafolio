"""Generación de muestras y cálculos estadísticos, sin interfaz gráfica."""
from dataclasses import dataclass
import numpy as np
import pandas as pd

TASAS = (0.5, 1.0, 2.0)


@dataclass
class Resultado:
    uniformes: np.ndarray
    exponenciales: dict
    tabla: pd.DataFrame
    media_uniforme: float
    varianza_uniforme: float
    tasa_principal: float
    semilla: int


def transformar(u, tasa):
    """Aplica F inversa a cada número uniforme del intervalo [0, 1)."""
    u = np.asarray(u, dtype=float)
    if not np.isfinite(tasa) or tasa <= 0:
        raise ValueError('Lambda debe ser un número finito mayor que cero.')
    if not np.all(np.isfinite(u) & (u >= 0) & (u < 1)):
        raise ValueError('Los números uniformes deben pertenecer a [0, 1).')
    # log1p(-u) equivale a ln(1-u), pero evita pérdida de precisión cerca de cero.
    return -np.log1p(-u) / tasa


def densidad(x, tasa):
    """Densidad exponencial: lambda * exp(-lambda*x), para x >= 0."""
    x = np.asarray(x, dtype=float)
    return np.where(x >= 0, tasa * np.exp(-tasa * np.maximum(x, 0)), 0.0)


def error_porcentual(experimental, teorico):
    return abs(experimental - teorico) / teorico * 100


def simular(n=10000, semilla=42, tasa_principal=0.5):
    if not isinstance(n, int) or n < 2:
        raise ValueError('N debe ser un entero mayor o igual a 2.')
    if not isinstance(semilla, int) or semilla < 0:
        raise ValueError('La semilla debe ser un entero no negativo.')
    if not np.isfinite(tasa_principal) or tasa_principal <= 0:
        raise ValueError('Lambda debe ser un número finito mayor que cero.')
    # Se genera una sola muestra uniforme y se reutiliza en las tres tasas.
    u = np.random.default_rng(semilla).random(n)
    tasas = tuple(dict.fromkeys((*TASAS, tasa_principal)))
    muestras = {tasa: transformar(u, tasa) for tasa in tasas}
    filas = []
    for tasa, x in muestras.items():
        media, varianza = float(x.mean()), float(x.var(ddof=0))
        mt, vt = 1 / tasa, 1 / tasa**2
        filas.append([tasa, mt, media, vt, varianza,
                      error_porcentual(media, mt), error_porcentual(varianza, vt)])
    tabla = pd.DataFrame(filas, columns=['Lambda', 'Media teórica', 'Media experimental',
        'Varianza teórica', 'Varianza experimental', 'Error media (%)', 'Error varianza (%)'])
    return Resultado(u, muestras, tabla, float(u.mean()), float(u.var(ddof=0)), tasa_principal, semilla)
