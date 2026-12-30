"""
vista_consola.py  (VISTA)
-------------------------
Única capa que imprime y lee de la terminal. No calcula nada: solo da formato
a los datos que le entrega el Controlador.

Nota: el texto es ASCII (sin tildes, "pi", "chi2") a propósito, para que se vea
bien en cualquier terminal de Windows sin problemas de codificación.
"""

from typing import List, Sequence

import config
from modelo.comparador import FilaComparativa
from modelo.resultado import ResultadoExperimento


class VistaConsola:

    # ------------------------------------------------------------ utilidades
    @staticmethod
    def _tabla(encabezados: Sequence[str], filas: Sequence[Sequence[str]]) -> str:
        """Dibuja una tabla de texto con columnas alineadas."""
        anchos = [len(h) for h in encabezados]
        for fila in filas:
            for i, celda in enumerate(fila):
                anchos[i] = max(anchos[i], len(celda))
        linea = "+-" + "-+-".join("-" * a for a in anchos) + "-+"

        def formatear(celdas):
            return "| " + " | ".join(c.rjust(a) for c, a in zip(celdas, anchos)) + " |"

        partes = [linea, formatear(encabezados), linea]
        partes += [formatear(f) for f in filas]
        partes.append(linea)
        return "\n".join(partes)

    @staticmethod
    def _decision(estadistico: float, critico: float) -> str:
        return "No rechaza H0" if estadistico < critico else "Rechaza H0"

    # -------------------------------------------------------------- entrada
    def mostrar_menu(self) -> None:
        print("\n==============================================")
        print("  MONTE CARLO - Estimacion de pi (Python)")
        print("==============================================")
        print("  1. Ejecutar experimento en Python")
        print("  2. Comparar Python vs Java (requiere haber corrido ambos)")
        print("  0. Salir")

    def leer_opcion(self) -> str:
        return input("Elija una opcion: ").strip()

    # --------------------------------------------------------------- salida
    def mostrar_mensaje(self, texto: str) -> None:
        print(texto)

    def mostrar_progreso(self, n: int) -> None:
        print(f"  Ejecutando N = {n:,} ...", flush=True)

    def construir_resultados(self, lenguaje: str,
                             resultados: List[ResultadoExperimento]) -> str:
        """Tablas de un solo lenguaje (formato pedido por la guia + pruebas)."""
        t1 = [[f"{r.n:,}", f"{r.aciertos:,}", f"{r.pi_estimado:.6f}",
               f"{r.error_absoluto:.6f}", f"{r.tiempo_ms:.4f}"] for r in resultados]
        t2 = []
        for r in resultados:
            ks_crit = config.CONSTANTE_KS / (r.n ** 0.5)
            ok = r.chi2_uniforme < config.CRITICO_CHI_UNIFORME and r.ks_d < ks_crit
            t2.append([f"{r.n:,}", f"{r.chi2_uniforme:.4f}", f"{r.ks_d:.5f}",
                       f"{ks_crit:.5f}", "No rechaza H0" if ok else "Rechaza H0"])
        t3 = [[f"{r.n:,}", f"{r.error_teorico:.6f}", f"{r.chi2_circulo:.4f}",
               self._decision(r.chi2_circulo, config.CRITICO_CHI_1GL),
               f"{r.err_medio_replicas:.6f}", f"{r.err_desv_replicas:.6f}"] for r in resultados]

        return "\n".join([
            f"=== RESULTADOS EN {lenguaje.upper()} ===",
            "",
            "TABLA 1. Estimacion de pi (formato de la guia)",
            self._tabla(["N", "Nc", "pi estimado", "Error abs.", "Tiempo (ms)"], t1),
            "",
            f"TABLA 2. Uniformidad del generador (chi2 crit. gl=9: {config.CRITICO_CHI_UNIFORME}"
            f"; KS crit. = {config.CONSTANTE_KS}/raiz(N); alfa=5%)",
            self._tabla(["N", "chi2", "KS D", "KS critico", "Decision"], t2),
            "",
            f"TABLA 3. Ajuste de aciertos a Binomial(N, pi/4) (chi2 crit. gl=1: "
            f"{config.CRITICO_CHI_1GL}) y variabilidad en {config.REPLICAS} replicas",
            self._tabla(["N", "EE teorico", "chi2 circulo", "Decision",
                         "Err. medio rep.", "Desv. rep."], t3),
        ])

    def mostrar_resultados(self, lenguaje: str,
                           resultados: List[ResultadoExperimento]) -> None:
        print("\n" + self.construir_resultados(lenguaje, resultados))

    def construir_informe(self, filas: List[FilaComparativa],
                          conclusiones: List[str]) -> str:
        """Informe comparativo Python vs Java (se muestra y se guarda en .txt)."""
        t1 = [[f"{f.n:,}", f"{f.py.pi_estimado:.6f}", f"{f.java.pi_estimado:.6f}",
               f"{f.py.error_absoluto:.6f}", f"{f.java.error_absoluto:.6f}",
               f"{f.py.tiempo_ms:.4f}", f"{f.java.tiempo_ms:.4f}",
               f"{f.razon_tiempo:.1f}x"] for f in filas]
        t2 = [[f"{f.n:,}", f"{f.py.aciertos:,}", f"{f.java.aciertos:,}",
               "SI" if f.misma_secuencia else "NO", f"{f.chi2_homogeneidad:.4f}",
               self._decision(f.chi2_homogeneidad, config.CRITICO_CHI_1GL)] for f in filas]
        t3 = [[f"{f.n:,}", f"{f.py.chi2_uniforme:.4f}", f"{f.java.chi2_uniforme:.4f}",
               f"{f.py.ks_d:.5f}", f"{f.java.ks_d:.5f}",
               f"{f.py.chi2_circulo:.4f}", f"{f.java.chi2_circulo:.4f}"] for f in filas]

        partes = [
            "=== COMPARATIVA PYTHON vs JAVA - Monte Carlo (estimacion de pi) ===",
            "",
            "TABLA 1. Resultados lado a lado (tabla de la guia)",
            self._tabla(["N", "pi Python", "pi Java", "Error Py", "Error Java",
                         "T Python (ms)", "T Java (ms)", "Py/Java"], t1),
            "",
            f"TABLA 2. Chi-cuadrado de homogeneidad Python vs Java (gl=1, critico "
            f"{config.CRITICO_CHI_1GL}, alfa=5%)",
            self._tabla(["N", "Nc Python", "Nc Java", "Misma secuencia", "chi2", "Decision"], t2),
            "",
            "TABLA 3. Pruebas estadisticas por lenguaje (menor al critico = pasa)",
            self._tabla(["N", "chi2 unif Py", "chi2 unif Java", "KS Py", "KS Java",
                         "chi2 circ Py", "chi2 circ Java"], t3),
            "",
            "CONCLUSIONES",
        ]
        partes += conclusiones
        return "\n".join(partes)

    def mostrar_informe(self, texto: str) -> None:
        print("\n" + texto)
