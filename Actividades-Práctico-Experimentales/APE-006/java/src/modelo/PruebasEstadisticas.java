package modelo;

import java.util.Arrays;

/** Contiene los cálculos de Chi-cuadrado y Kolmogorov-Smirnov. */
public class PruebasEstadisticas {
    public static class ResultadoChi {
        public final double estadistico;
        public final int gradosLibertad;
        public final double valorP;
        public final int[] observadas;
        public final double esperada;

        public ResultadoChi(double estadistico, int gradosLibertad,
                            double valorP, int[] observadas, double esperada) {
            this.estadistico = estadistico;
            this.gradosLibertad = gradosLibertad;
            this.valorP = valorP;
            this.observadas = observadas;
            this.esperada = esperada;
        }
    }

    public static class ResultadoKS {
        public final double estadistico;
        public final double valorP;
        public final double[] ordenados;

        public ResultadoKS(double estadistico, double valorP, double[] ordenados) {
            this.estadistico = estadistico;
            this.valorP = valorP;
            this.ordenados = ordenados;
        }
    }

    public static ResultadoChi chiCuadrado(double[] datos, int intervalos) {
        int cantidad = datos.length;
        double esperada = (double) cantidad / intervalos;
        int[] observadas = new int[intervalos];

        // Contamos cuántos valores caen en cada intervalo de [0,1).
        for (double numero : datos) {
            int indice = Math.min((int) (numero * intervalos), intervalos - 1);
            observadas[indice]++;
        }

        double estadistico = 0.0;
        for (int observada : observadas) {
            double diferencia = observada - esperada;
            estadistico += diferencia * diferencia / esperada;
        }

        int gradosLibertad = intervalos - 1;
        double valorP = gammaQ(gradosLibertad / 2.0, estadistico / 2.0);
        return new ResultadoChi(estadistico, gradosLibertad, valorP,
                observadas, esperada);
    }

    public static ResultadoKS kolmogorovSmirnov(double[] datos) {
        int cantidad = datos.length;
        double[] ordenados = datos.clone();
        Arrays.sort(ordenados);

        double diferenciaPositiva = 0.0;
        double diferenciaNegativa = 0.0;

        for (int i = 0; i < cantidad; i++) {
            double posicion = i + 1.0;
            double positiva = posicion / cantidad - ordenados[i];
            double negativa = ordenados[i] - i / (double) cantidad;
            diferenciaPositiva = Math.max(diferenciaPositiva, positiva);
            diferenciaNegativa = Math.max(diferenciaNegativa, negativa);
        }

        double estadistico = Math.max(diferenciaPositiva, diferenciaNegativa);

        // Aproximación habitual del valor p de KS para muestras grandes.
        double raizN = Math.sqrt(cantidad);
        double lambda = (raizN + 0.12 + 0.11 / raizN) * estadistico;
        double valorP = 0.0;
        for (int j = 1; j <= 100; j++) {
            double termino = 2.0 * Math.pow(-1.0, j - 1)
                    * Math.exp(-2.0 * j * j * lambda * lambda);
            valorP += termino;
            if (Math.abs(termino) < 1e-14) {
                break;
            }
        }
        valorP = Math.max(0.0, Math.min(1.0, valorP));
        return new ResultadoKS(estadistico, valorP, ordenados);
    }

    /** Probabilidad acumulada complementaria de la distribución Gamma. */
    private static double gammaQ(double a, double x) {
        if (x <= 0.0) return 1.0;

        final double epsilon = 1e-14;
        final int limite = 10000;
        double factor = Math.exp(-x + a * Math.log(x) - logGamma(a));

        // Para x pequeño calculamos P(a,x) con una serie y luego Q = 1 - P.
        if (x < a + 1.0) {
            double ap = a;
            double termino = 1.0 / a;
            double suma = termino;

            for (int i = 1; i <= limite; i++) {
                ap += 1.0;
                termino *= x / ap;
                suma += termino;
                if (Math.abs(termino) < Math.abs(suma) * epsilon) break;
            }
            double p = suma * factor;
            return Math.max(0.0, Math.min(1.0, 1.0 - p));
        }

        // Para x grande calculamos Q directamente mediante fracción continua.
        double b = x + 1.0 - a;
        double c = 1.0 / 1e-300;
        double d = 1.0 / b;
        double h = d;

        for (int i = 1; i <= limite; i++) {
            double an = -i * (i - a);
            b += 2.0;
            d = an * d + b;
            if (Math.abs(d) < 1e-300) d = 1e-300;
            c = b + an / c;
            if (Math.abs(c) < 1e-300) c = 1e-300;
            d = 1.0 / d;
            double cambio = d * c;
            h *= cambio;
            if (Math.abs(cambio - 1.0) < epsilon) break;
        }

        double q = factor * h;
        return Math.max(0.0, Math.min(1.0, q));
    }

    /** Aproximación de logaritmo Gamma (fórmula de Lanczos). */
    private static double logGamma(double z) {
        double[] coeficientes = {
                676.5203681218851, -1259.1392167224028,
                771.32342877765313, -176.61502916214059,
                12.507343278686905, -0.13857109526572012,
                9.9843695780195716e-6, 1.5056327351493116e-7
        };

        if (z < 0.5) {
            return Math.log(Math.PI) - Math.log(Math.sin(Math.PI * z))
                    - logGamma(1.0 - z);
        }

        z -= 1.0;
        double x = 0.99999999999980993;
        for (int i = 0; i < coeficientes.length; i++) {
            x += coeficientes[i] / (z + i + 1.0);
        }
        double t = z + coeficientes.length - 0.5;
        return 0.5 * Math.log(2.0 * Math.PI)
                + (z + 0.5) * Math.log(t) - t + Math.log(x);
    }
}
