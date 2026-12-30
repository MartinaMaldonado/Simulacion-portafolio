package app;

/**
 * Parámetros globales del experimento.
 *
 * IMPORTANTE: estos valores son IDÉNTICOS a los de python/config.py.
 * Para que Python y Java produzcan exactamente la misma secuencia de números
 * (y por tanto los mismos resultados) la semilla y el generador deben coincidir.
 */
public final class Configuracion {

    private Configuracion() { }

    /** Tamaños de muestra pedidos por la guía. */
    public static final int[] TAMANIOS = {1_000, 10_000, 100_000, 1_000_000};

    /** Semilla base del generador congruencial lineal (LCG). */
    public static final long SEMILLA = 12345L;

    /** Repeticiones de la medición de tiempo por cada N (se promedia). */
    public static final int REPETICIONES_TIEMPO = 5;

    /** Réplicas independientes por N para medir la variabilidad del error. */
    public static final int REPLICAS = 10;

    // --- Parámetros de las pruebas estadísticas (alfa = 5 %) ---
    public static final int CLASES_CHI = 10;                 // clases para la prueba de uniformidad
    public static final double CRITICO_CHI_UNIFORME = 16.919; // chi2 crítico, gl = 9
    public static final double CRITICO_CHI_1GL = 3.841;       // chi2 crítico, gl = 1
    public static final double CONSTANTE_KS = 1.358;          // D crítico KS = 1.358 / raíz(n)
}
