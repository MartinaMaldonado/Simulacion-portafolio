"""Cálculos de las pruebas Chi-cuadrado y Kolmogorov-Smirnov."""

import math
import numpy as np


def _gamma_q(a: float, x: float) -> float:
    """Calcula la gamma incompleta regularizada Q(a, x).

    Se usa para obtener el valor p de Chi-cuadrado sin necesitar otra
    biblioteca estadística. La misma aproximación está implementada en Java.
    """
    if x <= 0:
        return 1.0

    epsilon = 1e-14
    limite = 10000
    factor = math.exp(-x + a * math.log(x) - math.lgamma(a))

    # Para x pequeño se calcula primero P(a,x) mediante una serie y luego Q=1-P.
    if x < a + 1.0:
        ap = a
        termino = 1.0 / a
        suma = termino

        for _ in range(1, limite + 1):
            ap += 1.0
            termino *= x / ap
            suma += termino
            if abs(termino) < abs(suma) * epsilon:
                break

        p = suma * factor
        return min(1.0, max(0.0, 1.0 - p))

    # Para x grande se calcula Q directamente con una fracción continua.
    b = x + 1.0 - a
    c = 1.0 / 1e-300
    d = 1.0 / b
    h = d

    for i in range(1, limite + 1):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < 1e-300:
            d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1.0 / d
        cambio = d * c
        h *= cambio
        if abs(cambio - 1.0) < epsilon:
            break

    q = factor * h
    return min(1.0, max(0.0, q))


def prueba_chi_cuadrado(datos: np.ndarray, intervalos: int = 10) -> dict:
    """Compara las frecuencias observadas con las frecuencias esperadas."""
    cantidad = len(datos)
    esperada = cantidad / intervalos
    observadas = [0] * intervalos

    # Cada número se cuenta en uno de los intervalos de [0,1).
    for numero in datos:
        indice = min(int(numero * intervalos), intervalos - 1)
        observadas[indice] += 1

    estadistico = sum(
        (observada - esperada) ** 2 / esperada for observada in observadas
    )
    grados_libertad = intervalos - 1
    valor_p = _gamma_q(grados_libertad / 2.0, estadistico / 2.0)

    return {
        "estadistico": estadistico,
        "grados_libertad": grados_libertad,
        "valor_p": valor_p,
        "observadas": observadas,
        "esperada": esperada,
    }


def prueba_kolmogorov_smirnov(datos: np.ndarray) -> dict:
    """Compara la distribución acumulada empírica con la uniforme U(0,1)."""
    cantidad = len(datos)
    ordenados = np.sort(datos)
    posiciones = np.arange(1, cantidad + 1, dtype=np.float64)

    # D+ y D- son las mayores diferencias en cada sentido.
    diferencia_positiva = np.max(posiciones / cantidad - ordenados)
    diferencia_negativa = np.max(ordenados - (posiciones - 1) / cantidad)
    estadistico = float(max(diferencia_positiva, diferencia_negativa))

    # Aproximación habitual del valor p de KS para muestras grandes.
    raiz_n = math.sqrt(cantidad)
    lam = (raiz_n + 0.12 + 0.11 / raiz_n) * estadistico
    valor_p = 0.0
    for j in range(1, 101):
        termino = 2.0 * (-1) ** (j - 1) * math.exp(-2.0 * (j**2) * (lam**2))
        valor_p += termino
        if abs(termino) < 1e-14:
            break
    valor_p = min(1.0, max(0.0, valor_p))

    return {
        "estadistico": estadistico,
        "valor_p": valor_p,
        "ordenados": ordenados,
    }
