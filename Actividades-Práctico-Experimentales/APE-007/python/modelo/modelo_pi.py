"""
modelo_pi.py  (MODELO)
----------------------
Modelo matemático del experimento Monte Carlo para estimar pi.

MODELO MATEMÁTICO
-----------------
Sea (X, Y) un punto uniforme en el cuadrado unitario [0,1] x [0,1].
Definimos la variable aleatoria indicadora (Bernoulli):

        I = 1  si  X^2 + Y^2 <= 1   (el punto cae dentro del cuarto de círculo)
        I = 0  en otro caso

Como el área del cuarto de círculo es pi/4 y la del cuadrado es 1:

        P(I = 1) = p = pi / 4

Con N puntos, Nc = suma de I  ~  Binomial(N, p).  El estimador es:

        pi_hat = 4 * Nc / N

Propiedades (útiles para el análisis):
        E[pi_hat]   = pi                       (estimador insesgado)
        Var[pi_hat] = 16 * p(1-p) / N = pi(4 - pi) / N
        EE(pi_hat)  = sqrt( pi(4 - pi) / N ) ~ 1.642 / sqrt(N)   (error estándar)

Es decir, el error típico decrece como 1/sqrt(N): para dividir el error entre 10
hacen falta 100 veces más puntos.
"""

import math

from modelo.generador import GeneradorAleatorio


class ModeloPiMonteCarlo:
    """Contiene la lógica matemática del experimento (sin entrada/salida)."""

    def contar_aciertos(self, n: int, generador: GeneradorAleatorio) -> int:
        """
        Lanza n puntos aleatorios y cuenta cuántos caen dentro del círculo (Nc).
        ESTA es la parte que se cronometra en el experimento.
        """
        aciertos = 0
        for _ in range(n):
            x = generador.siguiente()   # coordenada x en [0,1)
            y = generador.siguiente()   # coordenada y en [0,1)
            if x * x + y * y <= 1.0:    # ¿dentro del cuarto de círculo?
                aciertos += 1
        return aciertos

    @staticmethod
    def estimar_pi(aciertos: int, n: int) -> float:
        """Estimador de Monte Carlo: pi ~ 4 * Nc / N."""
        return 4.0 * aciertos / n

    @staticmethod
    def error_absoluto(estimacion: float) -> float:
        """Error absoluto respecto al valor real de pi: |pi_hat - pi|."""
        return abs(estimacion - math.pi)

    @staticmethod
    def error_estandar_teorico(n: int) -> float:
        """Error estándar teórico del estimador: sqrt(pi*(4-pi)/N)."""
        return math.sqrt(math.pi * (4.0 - math.pi) / n)
