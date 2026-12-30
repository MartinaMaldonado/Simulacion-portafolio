"""
generador.py  (MODELO)
----------------------
Generador de números pseudoaleatorios.

Patrón de diseño: STRATEGY.
  - `GeneradorAleatorio` es la interfaz (estrategia).
  - `GeneradorLCG` es una implementación concreta.
Así el modelo de Monte Carlo no depende de un generador en particular.

¿Por qué NO usamos random/NumPy?
  La guía exige que Python y Java produzcan LA MISMA secuencia con los mismos
  parámetros. Los generadores por defecto de cada lenguaje son distintos
  (Mersenne Twister vs. LCG de java.util.Random), así que implementamos el
  MISMO algoritmo en ambos: un LCG de 64 bits (constantes de Knuth, MMIX).

      estado(k+1) = (A * estado(k) + C) mod 2^64
      u(k)        = (estado(k) >> 11) / 2^53        -> número en [0, 1)
"""

from abc import ABC, abstractmethod


class GeneradorAleatorio(ABC):
    """Interfaz: cualquier generador debe entregar un número uniforme en [0, 1)."""

    @abstractmethod
    def siguiente(self) -> float:
        """Devuelve el siguiente número pseudoaleatorio en [0, 1)."""


class GeneradorLCG(GeneradorAleatorio):
    """Generador congruencial lineal de 64 bits (determinista y reproducible)."""

    # Constantes de Knuth (MMIX). Iguales en la versión Java.
    A = 6364136223846793005
    C = 1442695040888963407
    MASCARA_64 = (1 << 64) - 1          # equivale a "mod 2^64"
    ESCALA = 1.0 / (1 << 53)            # 2^-53 (potencia de 2: conversión exacta)

    def __init__(self, semilla: int):
        # El estado inicial es la semilla (acotada a 64 bits).
        self._estado = semilla & self.MASCARA_64

    def siguiente(self) -> float:
        # 1) Avanzamos el estado: estado = (A*estado + C) mod 2^64
        self._estado = (self.A * self._estado + self.C) & self.MASCARA_64
        # 2) Tomamos los 53 bits altos (los de mejor calidad) y los escalamos a [0,1)
        return (self._estado >> 11) * self.ESCALA

    @staticmethod
    def mezclar_semilla(valor: int) -> int:
        """
        Mezclador de bits (SplitMix64). Sirve para derivar semillas
        'bien separadas' a partir de enteros consecutivos (semilla+1, semilla+2...),
        de modo que las réplicas sean independientes entre sí.
        """
        m = GeneradorLCG.MASCARA_64
        z = (valor + 0x9E3779B97F4A7C15) & m
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & m
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & m
        return z ^ (z >> 31)
