"""
comparador.py  (MODELO)
-----------------------
Compara los resultados de Python contra los de Java:
  - ¿Obtuvieron la misma secuencia (mismo Nc)?       -> comparación directa
  - ¿Difieren estadísticamente?                       -> chi-cuadrado de homogeneidad
  - ¿Cuál es más rápido y cuántas veces?              -> razón de tiempos
Además redacta las conclusiones automáticamente a partir de los datos.
"""

from dataclasses import dataclass
from typing import List

import config
from modelo.pruebas import PruebasEstadisticas
from modelo.resultado import ResultadoExperimento


@dataclass
class FilaComparativa:
    n: int
    py: ResultadoExperimento
    java: ResultadoExperimento
    misma_secuencia: bool      # Nc idéntico en ambos lenguajes
    chi2_homogeneidad: float   # chi-cuadrado Python vs Java (gl = 1)
    razon_tiempo: float        # tiempo Python / tiempo Java


class ComparadorLenguajes:

    @staticmethod
    def comparar(res_py: List[ResultadoExperimento],
                 res_java: List[ResultadoExperimento]) -> List[FilaComparativa]:
        por_n_java = {r.n: r for r in res_java}
        filas = []
        for p in res_py:
            j = por_n_java.get(p.n)
            if j is None:
                continue  # N que Java no tiene: se omite
            chi2 = PruebasEstadisticas.chi2_homogeneidad(p.aciertos, p.n, j.aciertos, j.n)
            razon = p.tiempo_ms / j.tiempo_ms if j.tiempo_ms > 0 else float("inf")
            filas.append(FilaComparativa(p.n, p, j, p.aciertos == j.aciertos, chi2, razon))
        return filas

    @staticmethod
    def conclusiones(filas: List[FilaComparativa]) -> List[str]:
        """Genera conclusiones en texto a partir de los datos medidos."""
        if not filas:
            return ["No hay tamanos de muestra en comun entre Python y Java."]
        texto = []
        crit = config.CRITICO_CHI_1GL
        py = [f.py for f in filas]

        # 1) Misma secuencia
        iguales = sum(1 for f in filas if f.misma_secuencia)
        if iguales == len(filas):
            texto.append("1. Ambos programas obtuvieron EXACTAMENTE el mismo Nc en los "
                         f"{len(filas)} tamanos de muestra: usan la misma secuencia "
                         "(mismo LCG y misma semilla), como pide la guia.")
        else:
            texto.append(f"1. Solo {iguales} de {len(filas)} tamanos coinciden en Nc: "
                         "revise que la semilla y el generador sean iguales.")

        # 2) Homogeneidad
        rechazos = sum(1 for f in filas if f.chi2_homogeneidad >= crit)
        if rechazos == 0:
            texto.append("2. Chi-cuadrado de homogeneidad (gl=1, critico "
                         f"{crit}): en todos los N el estadistico es menor al critico, "
                         "no hay diferencia estadistica entre Python y Java.")
        else:
            texto.append(f"2. Chi-cuadrado de homogeneidad: se rechaza H0 en {rechazos} "
                         "tamano(s); Python y Java difieren estadisticamente.")

        # 3) Aproximación de pi
        mejor = min(py, key=lambda r: r.error_absoluto)
        texto.append(f"3. La mejor aproximacion de una sola corrida fue con N = {mejor.n:,} "
                     f"(pi ~ {mejor.pi_estimado:.6f}, error {mejor.error_absoluto:.6f}).")
        ee_ini, ee_fin = py[0].error_teorico, py[-1].error_teorico
        texto.append(f"4. El error estandar teorico baja de {ee_ini:.5f} (N = {py[0].n:,}) a "
                     f"{ee_fin:.5f} (N = {py[-1].n:,}): decrece como 1/raiz(N); para dividir "
                     "el error entre 10 se necesitan 100 veces mas puntos.")
        medio_ini, medio_fin = py[0].err_medio_replicas, py[-1].err_medio_replicas
        texto.append(f"5. Con {config.REPLICAS} replicas por N, el error medio pasa de "
                     f"{medio_ini:.5f} a {medio_fin:.5f}. Aumentar N reduce el error en promedio, "
                     "pero NO garantiza que cada corrida individual quede mas cerca de pi "
                     "(hay variabilidad aleatoria).")

        # 4) Bondad de ajuste del círculo
        no_ajusta = [f.n for f in filas if f.py.chi2_circulo >= crit]
        if not no_ajusta:
            texto.append(f"6. Chi-cuadrado de ajuste del circulo (gl=1, critico {crit}): "
                         "los aciertos son compatibles con Binomial(N, pi/4) en todos los N.")
        else:
            texto.append("6. Chi-cuadrado de ajuste del circulo: se rechaza H0 en N = "
                         + ", ".join(f"{n:,}" for n in no_ajusta)
                         + " (con alfa = 5% puede ocurrir por azar en 1 de cada 20 casos).")

        # 5) Uniformidad
        ks_ok = all(f.py.ks_d < config.CONSTANTE_KS / (f.n ** 0.5) for f in filas)
        chi_ok = all(f.py.chi2_uniforme < config.CRITICO_CHI_UNIFORME for f in filas)
        texto.append("7. Uniformidad del generador: chi-cuadrado "
                     + ("aprobada" if chi_ok else "NO aprobada en algun N")
                     + " y Kolmogorov-Smirnov "
                     + ("aprobada" if ks_ok else "NO aprobada en algun N")
                     + " (alfa = 5%).")

        # 6) Tiempos
        py_gana = sum(1 for f in filas if f.razon_tiempo < 1.0)
        mayor = filas[-1]
        if py_gana == 0:
            texto.append(f"8. Java fue mas rapido en todos los N; con N = {mayor.n:,} es "
                         f"{mayor.razon_tiempo:.1f} veces mas rapido que Python "
                         "(Java compila a codigo maquina via JIT; Python interpreta el bucle).")
        elif py_gana == len(filas):
            texto.append("8. Python fue mas rapido en todos los N (en este equipo).")
        else:
            texto.append(f"8. Python fue mas rapido en {py_gana} de {len(filas)} tamanos; "
                         "Java gana en los demas (la JVM necesita calentamiento en N pequenos).")

        # 7) Precisión vs costo
        texto.append("9. Precision vs costo: el tiempo crece aproximadamente lineal con N, mientras el "
                     "error solo baja como 1/raiz(N). Ganar un digito decimal cuesta 100 veces "
                     "mas computo.")
        return texto
