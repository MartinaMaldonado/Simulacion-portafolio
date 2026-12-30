package modelo;

/**
 * Objeto de datos (record inmutable) con todo lo medido para un tamaño N.
 * Los nombres coinciden con las columnas del CSV (los mismos que usa Python).
 */
public record ResultadoExperimento(
        int n,                       // tamaño de muestra
        long aciertos,               // Nc: puntos dentro del círculo
        double piEstimado,           // 4 * Nc / N
        double errorAbsoluto,        // |pi_estimado - pi|
        double errorTeorico,         // error estándar teórico
        double tiempoMs,             // tiempo medio de ejecución (ms)
        double chi2Uniforme,         // chi2 de uniformidad
        double ksD,                  // estadístico D de KS
        double chi2Circulo,          // chi2 de ajuste de los aciertos
        double errMedioReplicas,     // error absoluto medio en las réplicas
        double errDesvReplicas) {    // desviación estándar del error en las réplicas
}
