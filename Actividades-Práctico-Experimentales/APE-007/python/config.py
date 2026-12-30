"""
config.py
---------
Parámetros globales del experimento.

IMPORTANTE: estos valores son IDÉNTICOS a los de java/src/app/Configuracion.java.
Para que ambos lenguajes produzcan exactamente la misma secuencia de números
(y por tanto los mismos resultados), la semilla y el generador deben coincidir.
"""

# Tamaños de muestra pedidos por la guía (N puntos por experimento).
TAMANIOS = [1_000, 10_000, 100_000, 1_000_000]

# Semilla base del generador congruencial lineal (LCG).
SEMILLA = 12345

# Cuántas veces se repite la medición de tiempo para cada N (se promedia).
REPETICIONES_TIEMPO = 5

# Réplicas independientes por N para estudiar la variabilidad del error
# (responde la pregunta 7 de la guía: ¿más puntos = siempre más cerca de pi?).
REPLICAS = 10

# --- Parámetros de las pruebas estadísticas (nivel de significancia 5 %) ---
CLASES_CHI = 10                # nº de clases (intervalos) en la prueba de uniformidad
CRITICO_CHI_UNIFORME = 16.919  # chi-cuadrado crítico, gl = 10 - 1 = 9, alfa = 0.05
CRITICO_CHI_1GL = 3.841        # chi-cuadrado crítico, gl = 1, alfa = 0.05
CONSTANTE_KS = 1.358           # D crítico de Kolmogorov-Smirnov = 1.358 / raíz(n), alfa = 0.05
