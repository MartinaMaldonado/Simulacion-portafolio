package vista;

import modelo.EstimadorPi;
import modelo.PruebasEstadisticas;

/** Vista: muestra de forma ordenada los resultados en la terminal. */
public class VistaConsola {
    public void mostrarEncabezado() {
        System.out.println("\n===============================================");
        System.out.println(" PRACTICA 06 - VALIDACION DE NUMEROS LCG");
        System.out.println("===============================================");
    }

    public void mostrarResultado(String nombre, int cantidad,
                                 PruebasEstadisticas.ResultadoChi chi,
                                 PruebasEstadisticas.ResultadoKS ks,
                                 EstimadorPi.ResultadoPi pi,
                                 double tiempo, long estadoFinal) {
        String decisionChi = chi.valorP >= 0.05 ? "NO se rechaza H0" : "Se rechaza H0";
        String decisionKS = ks.valorP >= 0.05 ? "NO se rechaza H0" : "Se rechaza H0";

        System.out.printf("\n%s | N = %,d%n", nombre, cantidad);
        System.out.printf("  Chi-cuadrado: %.6f | p = %.6g | %s%n",
                chi.estadistico, chi.valorP, decisionChi);
        System.out.print("  Frecuencias observadas: [");
        for (int i = 0; i < chi.observadas.length; i++) {
            System.out.print(chi.observadas[i] + (i < chi.observadas.length - 1 ? ", " : ""));
        }
        System.out.println("] | frecuencia esperada: " + chi.esperada);
        System.out.printf("  Kolmogorov-Smirnov: D = %.6f | p = %.6g | %s%n",
                ks.estadistico, ks.valorP, decisionKS);
        System.out.printf("  Pi estimado: %.6f | error: %.6f%n",
                pi.estimado, pi.errorAbsoluto);
        System.out.printf("  Tiempo total: %.4f segundos | estado final: %d%n",
                tiempo, estadoFinal);
    }
}
