"""Funciones del método de aceptación-rechazo."""
import numpy as np

def generar_muestra(n, potencia=1, semilla=None):
    """Genera candidatos para f(x)=(k+1)x**k, g(x)=1 y M=k+1."""
    if n <= 0:
        raise ValueError("El número de candidatos debe ser mayor que cero.")
    if potencia < 1:
        raise ValueError("La potencia debe ser un entero positivo.")
    rng = np.random.default_rng(semilla)
    x = rng.uniform(0.0, 1.0, n)
    u = rng.uniform(0.0, 1.0, n)
    aceptados = u <= x ** potencia
    return x, u, aceptados

def calcular_eficiencia(aceptados):
    """Devuelve aceptados, rechazados y eficiencia porcentual."""
    total = len(aceptados)
    if total == 0:
        raise ValueError("No hay candidatos para calcular la eficiencia.")
    na = int(np.count_nonzero(aceptados))
    return na, total-na, na/total*100
