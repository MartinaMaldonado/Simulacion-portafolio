"""Configuraciones del generador congruencial lineal (LCG)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConfiguracionLCG:
    nombre: str
    semilla: int
    multiplicador: int
    incremento: int
    modulo: int
    descripcion: str


# Configuración A: parámetros de 32 bits con periodo completo.
CONFIGURACION_A = ConfiguracionLCG(
    nombre="Configuracion_A",
    semilla=12345,
    multiplicador=1664525,
    incremento=1013904223,
    modulo=2**32,
    descripcion="LCG de 32 bits (configuración principal).",
)

# Configuración B: módulo pequeño para observar qué ocurre con un generador limitado.
# Se usa solo como comparación didáctica, no como recomendación de uso real.
CONFIGURACION_B = ConfiguracionLCG(
    nombre="Configuracion_B",
    semilla=7,
    multiplicador=5,
    incremento=1,
    modulo=16,
    descripcion="LCG con módulo pequeño (configuración de baja calidad).",
)

CONFIGURACIONES = [CONFIGURACION_A, CONFIGURACION_B]
CANTIDADES = [1_000, 10_000, 100_000, 1_000_000]
NUM_INTERVALOS = 10
NIVEL_SIGNIFICANCIA = 0.05
