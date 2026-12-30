package modelo;

import java.util.Arrays;

/**
 * Pruebas estadísticas (nivel de significancia alfa = 5 %).
 *
 * 1) Chi-cuadrado de UNIFORMIDAD del generador.      H0: los datos son U(0,1)
 * 2) Kolmogorov-Smirnov (KS) contra la U(0,1).       H0: los datos son U(0,1)
 * 3) Chi-cuadrado de ajuste de los aciertos Nc a Binomial(N, pi/4).
 *
 * Regla: estadístico < valor crítico  =>  NO se rechaza H0.
 */
public final class PruebasEstadisticas {

    private PruebasEstadisticas() { }

    /** Chi-cuadrado = suma (Oi - Ei)^2 / Ei, con Ei = N / k. */
    public static double chi2Uniformidad(double[] valores, int clases) {
        int n = valores.length;
        long[] observados = new long[clases];
        for (double u : valores) {
            int indice = Math.min((int) (u * clases), clases - 1);  // clase de u
            observados[indice]++;
        }
        double esperado = (double) n / clases;
        double chi2 = 0.0;
        for (long o : observados) {
            chi2 += (o - esperado) * (o - esperado) / esperado;
        }
        return chi2;
    }

    /** Estadístico D = máxima distancia entre la F empírica y la F(x) = x. */
    public static double ksUniformidad(double[] valores) {
        double[] ordenados = valores.clone();
        Arrays.sort(ordenados);
        int n = ordenados.length;
        double d = 0.0;
        for (int i = 1; i <= n; i++) {
            double u = ordenados[i - 1];
            double dMas = (double) i / n - u;          // distancia por arriba
            double dMenos = u - (double) (i - 1) / n;  // distancia por abajo
            d = Math.max(d, Math.max(dMas, dMenos));
        }
        return d;
    }

    /** Ajuste a Binomial: categorías 'dentro' (p = pi/4) y 'fuera' (1 - p). gl = 1. */
    public static double chi2Circulo(long aciertos, int n) {
        double p = Math.PI / 4.0;
        double espDentro = n * p;
        double espFuera = n * (1.0 - p);
        double dif1 = aciertos - espDentro;
        double dif2 = (n - aciertos) - espFuera;
        return dif1 * dif1 / espDentro + dif2 * dif2 / espFuera;
    }
}
