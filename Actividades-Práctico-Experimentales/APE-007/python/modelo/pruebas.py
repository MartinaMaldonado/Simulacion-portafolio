"""
pruebas.py  (MODELO)
--------------------
Pruebas estadísticas (nivel de significancia alfa = 5 %).

1) Chi-cuadrado de UNIFORMIDAD: ¿los números del generador se reparten por igual
   en k clases?                     H0: los datos son U(0,1)
2) Kolmogorov-Smirnov (KS):  compara la función de distribución empírica con la
   teórica U(0,1).                  H0: los datos son U(0,1)
3) Chi-cuadrado de BONDAD DE AJUSTE del círculo: ¿el nº de aciertos Nc es
   compatible con Binomial(N, pi/4)?
4) Chi-cuadrado de HOMOGENEIDAD (tabla 2x2): ¿Python y Java dieron resultados
   estadísticamente distintos?      H0: ambos tienen la misma proporción de aciertos

En todos los casos: si el estadístico < valor crítico  =>  NO se rechaza H0.
"""

import math
from typing import List


class PruebasEstadisticas:

    @staticmethod
    def chi2_uniformidad(valores: List[float], clases: int) -> float:
        """Chi-cuadrado = suma (Oi - Ei)^2 / Ei, con Ei = N / k."""
        n = len(valores)
        observados = [0] * clases
        for u in valores:
            indice = min(int(u * clases), clases - 1)  # clase a la que pertenece u
            observados[indice] += 1
        esperado = n / clases
        return sum((o - esperado) ** 2 / esperado for o in observados)

    @staticmethod
    def ks_uniformidad(valores: List[float]) -> float:
        """Estadístico D = máxima distancia entre la F empírica y la F(x)=x."""
        ordenados = sorted(valores)
        n = len(ordenados)
        d = 0.0
        for i, u in enumerate(ordenados, start=1):
            d_mas = i / n - u            # distancia por arriba
            d_menos = u - (i - 1) / n    # distancia por abajo
            d = max(d, d_mas, d_menos)
        return d

    @staticmethod
    def ks_critico(n: int, constante: float) -> float:
        """Valor crítico de KS (alfa = 0.05): 1.358 / raíz(n)."""
        return constante / math.sqrt(n)

    @staticmethod
    def chi2_circulo(aciertos: int, n: int) -> float:
        """Ajuste a Binomial: categorías 'dentro' (p = pi/4) y 'fuera' (1 - p). gl = 1."""
        p = math.pi / 4.0
        esp_dentro = n * p
        esp_fuera = n * (1.0 - p)
        return ((aciertos - esp_dentro) ** 2 / esp_dentro
                + ((n - aciertos) - esp_fuera) ** 2 / esp_fuera)

    @staticmethod
    def chi2_homogeneidad(aciertos1: int, n1: int, aciertos2: int, n2: int) -> float:
        """Tabla 2x2 [dentro, fuera] x [Python, Java]. gl = 1."""
        filas = [(aciertos1, n1 - aciertos1), (aciertos2, n2 - aciertos2)]
        total = n1 + n2
        col_dentro = aciertos1 + aciertos2
        col_fuera = total - col_dentro
        chi2 = 0.0
        for (dentro, fuera), n_fila in zip(filas, (n1, n2)):
            e_dentro = n_fila * col_dentro / total
            e_fuera = n_fila * col_fuera / total
            if e_dentro > 0:
                chi2 += (dentro - e_dentro) ** 2 / e_dentro
            if e_fuera > 0:
                chi2 += (fuera - e_fuera) ** 2 / e_fuera
        return chi2
