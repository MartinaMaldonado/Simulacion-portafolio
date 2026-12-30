"""
resultado.py  (MODELO)
----------------------
Objeto de datos que guarda TODO lo medido para un tamaño de muestra N.
"""

from dataclasses import dataclass


@dataclass
class ResultadoExperimento:
    n: int                     # tamaño de muestra
    aciertos: int              # Nc: puntos dentro del círculo
    pi_estimado: float         # 4 * Nc / N
    error_absoluto: float      # |pi_estimado - pi|
    error_teorico: float       # error estándar teórico sqrt(pi(4-pi)/N)
    tiempo_ms: float           # tiempo medio de ejecución (ms)
    chi2_uniforme: float       # chi-cuadrado de uniformidad del generador
    ks_d: float                # estadístico D de Kolmogorov-Smirnov
    chi2_circulo: float        # chi-cuadrado de ajuste de los aciertos
    err_medio_replicas: float  # error absoluto medio en las réplicas
    err_desv_replicas: float   # desviación estándar del error en las réplicas
