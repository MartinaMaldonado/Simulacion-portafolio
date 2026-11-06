"""Vista: presenta en pantalla los datos calculados por el programa."""


class VistaConsola:
    @staticmethod
    def mostrar_encabezado():
        print("\n===============================================")
        print(" PRACTICA 06 - VALIDACION DE NUMEROS LCG")
        print("===============================================")

    @staticmethod
    def mostrar_resultado(nombre_configuracion, cantidad, chi, ks, pi, tiempo, estado_final):
        decision_chi = "NO se rechaza H0" if chi["valor_p"] >= 0.05 else "Se rechaza H0"
        decision_ks = "NO se rechaza H0" if ks["valor_p"] >= 0.05 else "Se rechaza H0"

        print(f"\n{nombre_configuracion} | N = {cantidad:,}")
        print(f"  Chi-cuadrado: {chi['estadistico']:.6f} | p = {chi['valor_p']:.6g} | {decision_chi}")
        print(f"  Frecuencias observadas: {chi['observadas']}")
        print(f"  Frecuencia esperada por intervalo: {chi['esperada']:.2f}")
        print(f"  Kolmogorov-Smirnov: D = {ks['estadistico']:.6f} | p = {ks['valor_p']:.6g} | {decision_ks}")
        print(f"  Pi estimado: {pi['pi_estimado']:.6f} | error: {pi['error_absoluto']:.6f}")
        print(f"  Tiempo total: {tiempo:.4f} segundos | estado final: {estado_final}")
