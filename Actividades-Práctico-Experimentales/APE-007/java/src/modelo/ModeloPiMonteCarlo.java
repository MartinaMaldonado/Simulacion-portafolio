package modelo;

/**
 * MODELO MATEMÁTICO del experimento Monte Carlo para estimar pi.
 *
 * Sea (X, Y) un punto uniforme en el cuadrado unitario [0,1] x [0,1].
 * Variable indicadora (Bernoulli):
 *
 *      I = 1  si  X^2 + Y^2 <= 1   (el punto cae dentro del cuarto de círculo)
 *      I = 0  en otro caso
 *
 * El área del cuarto de círculo es pi/4 y la del cuadrado es 1, entonces:
 *
 *      P(I = 1) = p = pi / 4
 *
 * Con N puntos, Nc = suma de I ~ Binomial(N, p). El estimador es:
 *
 *      pi_hat = 4 * Nc / N
 *
 * Propiedades:
 *      E[pi_hat]   = pi                           (insesgado)
 *      Var[pi_hat] = 16 p (1-p) / N = pi (4 - pi) / N
 *      EE(pi_hat)  = sqrt(pi (4 - pi) / N) ~ 1.642 / sqrt(N)   (error estándar)
 *
 * El error típico decrece como 1/sqrt(N): para dividirlo entre 10 hacen falta
 * 100 veces más puntos.
 */
public final class ModeloPiMonteCarlo {

    /**
     * Lanza n puntos aleatorios y cuenta cuántos caen dentro del círculo (Nc).
     * ESTA es la parte que se cronometra.
     */
    public long contarAciertos(int n, GeneradorAleatorio generador) {
        long aciertos = 0;
        for (int i = 0; i < n; i++) {
            double x = generador.siguiente();   // coordenada x en [0,1)
            double y = generador.siguiente();   // coordenada y en [0,1)
            if (x * x + y * y <= 1.0) {         // ¿dentro del cuarto de círculo?
                aciertos++;
            }
        }
        return aciertos;
    }

    /** Estimador de Monte Carlo: pi ~ 4 * Nc / N. */
    public static double estimarPi(long aciertos, int n) {
        return 4.0 * aciertos / n;
    }

    /** Error absoluto respecto al valor real: |pi_hat - pi|. */
    public static double errorAbsoluto(double estimacion) {
        return Math.abs(estimacion - Math.PI);
    }

    /** Error estándar teórico del estimador: sqrt(pi (4 - pi) / N). */
    public static double errorEstandarTeorico(int n) {
        return Math.sqrt(Math.PI * (4.0 - Math.PI) / n);
    }
}
