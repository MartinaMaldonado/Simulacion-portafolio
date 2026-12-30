"""
experimento.py  (MODELO)
------------------------
Orquesta el experimento completo para UN tamaño de muestra N:

  1) Estimación de pi con la semilla base (resultado "oficial") y su tiempo.
  2) Pruebas de uniformidad (chi-cuadrado y KS) sobre los N números del generador.
  3) Chi-cuadrado de ajuste de los aciertos Nc.
  4) Réplicas con semillas distintas para medir la variabilidad del error.

No imprime nada ni lee archivos: eso es trabajo de la Vista y del Controlador.
"""

import statistics
import time

import config
from modelo.generador import GeneradorLCG
from modelo.modelo_pi import ModeloPiMonteCarlo
from modelo.pruebas import PruebasEstadisticas
from modelo.resultado import ResultadoExperimento


class ExperimentoMonteCarlo:

    def __init__(self):
        self._modelo = ModeloPiMonteCarlo()

    def ejecutar(self, n: int) -> ResultadoExperimento:
        # ---- 1) Estimación + cronómetro -------------------------------------
        # Se repite la corrida varias veces con la MISMA semilla (mismo resultado)
        # y se promedia el tiempo para reducir el ruido de medición.
        tiempos_ms = []
        aciertos = 0
        for _ in range(config.REPETICIONES_TIEMPO):
            generador = GeneradorLCG(config.SEMILLA)
            inicio = time.perf_counter()
            aciertos = self._modelo.contar_aciertos(n, generador)
            tiempos_ms.append((time.perf_counter() - inicio) * 1000.0)
        tiempo_ms = sum(tiempos_ms) / len(tiempos_ms)

        pi_estimado = self._modelo.estimar_pi(aciertos, n)
        error = self._modelo.error_absoluto(pi_estimado)
        error_teorico = self._modelo.error_estandar_teorico(n)

        # ---- 2) Pruebas de uniformidad del generador (fuera del cronómetro) --
        generador = GeneradorLCG(config.SEMILLA)
        valores = [generador.siguiente() for _ in range(n)]
        chi2_uniforme = PruebasEstadisticas.chi2_uniformidad(valores, config.CLASES_CHI)
        ks_d = PruebasEstadisticas.ks_uniformidad(valores)

        # ---- 3) Ajuste de los aciertos a Binomial(N, pi/4) -------------------
        chi2_circulo = PruebasEstadisticas.chi2_circulo(aciertos, n)

        # ---- 4) Réplicas independientes (semillas mezcladas) -----------------
        errores = []
        for i in range(1, config.REPLICAS + 1):
            semilla_i = GeneradorLCG.mezclar_semilla(config.SEMILLA + i)
            nc_i = self._modelo.contar_aciertos(n, GeneradorLCG(semilla_i))
            errores.append(self._modelo.error_absoluto(self._modelo.estimar_pi(nc_i, n)))
        err_medio = sum(errores) / len(errores)
        err_desv = statistics.stdev(errores) if len(errores) > 1 else 0.0

        return ResultadoExperimento(
            n=n, aciertos=aciertos, pi_estimado=pi_estimado, error_absoluto=error,
            error_teorico=error_teorico, tiempo_ms=tiempo_ms,
            chi2_uniforme=chi2_uniforme, ks_d=ks_d, chi2_circulo=chi2_circulo,
            err_medio_replicas=err_medio, err_desv_replicas=err_desv,
        )
