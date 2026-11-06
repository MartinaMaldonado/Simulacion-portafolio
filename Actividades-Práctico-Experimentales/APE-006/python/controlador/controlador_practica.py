"""Controlador: coordina el generador, las pruebas y la presentación."""

from pathlib import Path
from time import perf_counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from modelo.configuracion import CONFIGURACIONES, CANTIDADES, NUM_INTERVALOS, NIVEL_SIGNIFICANCIA
from modelo.generador_lcg import GeneradorLCG
from modelo.pruebas_estadisticas import prueba_chi_cuadrado, prueba_kolmogorov_smirnov
from modelo.estimador_pi import estimar_pi
from vista.vista_consola import VistaConsola


class ControladorPractica:
    def __init__(self):
        # La carpeta resultados está en la raíz del proyecto.
        self.raiz = Path(__file__).resolve().parents[2]
        self.carpeta_resultados = self.raiz / "resultados"
        self.carpeta_graficas = self.carpeta_resultados / "graficas"
        self.carpeta_graficas.mkdir(parents=True, exist_ok=True)

    def ejecutar(self):
        VistaConsola.mostrar_encabezado()
        filas = []

        for configuracion in CONFIGURACIONES:
            print(f"\n>>> {configuracion.nombre}: {configuracion.descripcion}")

            for cantidad in CANTIDADES:
                inicio = perf_counter()

                generador = GeneradorLCG(configuracion)
                datos = generador.generar(cantidad)
                chi = prueba_chi_cuadrado(datos, NUM_INTERVALOS)
                ks = prueba_kolmogorov_smirnov(datos)
                pi = estimar_pi(datos)

                tiempo = perf_counter() - inicio
                estado_final = generador.estado_actual
                huella = generador.huella_secuencia

                VistaConsola.mostrar_resultado(
                    configuracion.nombre, cantidad, chi, ks, pi, tiempo, estado_final
                )

                filas.append({
                    "configuracion": configuracion.nombre,
                    "N": cantidad,
                    "chi_cuadrado": chi["estadistico"],
                    "grados_libertad": chi["grados_libertad"],
                    "frecuencias_observadas": ";".join(map(str, chi["observadas"])),
                    "frecuencia_esperada": chi["esperada"],
                    "p_chi_cuadrado": chi["valor_p"],
                    "ks_D": ks["estadistico"],
                    "p_KS_aproximado": ks["valor_p"],
                    "pi_estimado": pi["pi_estimado"],
                    "error_pi": pi["error_absoluto"],
                    "tiempo_segundos": tiempo,
                    "estado_final": estado_final,
                    "huella_secuencia": huella,
                    "decision_chi": "No se rechaza H0" if chi["valor_p"] >= NIVEL_SIGNIFICANCIA else "Se rechaza H0",
                    "decision_KS": "No se rechaza H0" if ks["valor_p"] >= NIVEL_SIGNIFICANCIA else "Se rechaza H0",
                })

                # Las gráficas se guardan con una muestra de 10 000 datos para
                # que sean claras y no demasiado pesadas.
                if cantidad == 10_000:
                    self._guardar_grafica_ks(datos, configuracion.nombre, ks)
                    self._guardar_grafica_frecuencias(chi, configuracion.nombre)

        archivo = self.carpeta_resultados / "python_resultados.csv"
        pd.DataFrame(filas).to_csv(archivo, index=False, float_format="%.12g")
        print("\n-----------------------------------------------")
        print(f"Resultados guardados en: {archivo}")
        print(f"Gráficas guardadas en: {self.carpeta_graficas}")
        print("Cuando Java termine, ejecuta comparar_resultados.py para unir las tablas.")

    def _guardar_grafica_ks(self, datos, nombre_configuracion, ks):
        ordenados = np.sort(datos)
        cantidad = len(ordenados)
        # Se muestran como máximo 10 000 puntos para que la gráfica sea ligera.
        paso = max(1, cantidad // 10_000)
        muestra_x = ordenados[::paso]
        muestra_y = np.arange(1, cantidad + 1)[::paso] / cantidad

        plt.figure(figsize=(8, 5))
        plt.step(muestra_x, muestra_y, where="post", label="Distribución empírica")
        plt.plot([0, 1], [0, 1], label="Distribución uniforme teórica")
        plt.xlabel("Valor generado")
        plt.ylabel("Probabilidad acumulada")
        plt.title(f"Prueba KS - {nombre_configuracion} (N=10 000)\nD = {ks['estadistico']:.5f}")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(self.carpeta_graficas / f"ks_{nombre_configuracion.lower()}.png", dpi=150)
        plt.close()

    def _guardar_grafica_frecuencias(self, chi, nombre_configuracion):
        intervalos = [f"{i/10:.1f}-{(i+1)/10:.1f}" for i in range(NUM_INTERVALOS)]
        esperada = [chi["esperada"]] * NUM_INTERVALOS

        posiciones = np.arange(NUM_INTERVALOS)
        ancho = 0.38
        plt.figure(figsize=(9, 5))
        plt.bar(posiciones - ancho / 2, chi["observadas"], ancho, label="Observadas")
        plt.bar(posiciones + ancho / 2, esperada, ancho, label="Esperadas")
        plt.xticks(posiciones, intervalos, rotation=35)
        plt.xlabel("Intervalos")
        plt.ylabel("Frecuencia")
        plt.title(f"Frecuencias para Chi-cuadrado - {nombre_configuracion} (N=10 000)")
        plt.grid(axis="y", alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(self.carpeta_graficas / f"chi_{nombre_configuracion.lower()}.png", dpi=150)
        plt.close()
