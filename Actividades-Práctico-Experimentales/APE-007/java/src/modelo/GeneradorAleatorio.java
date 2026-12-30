package modelo;

/**
 * Patrón STRATEGY: interfaz de cualquier generador de números pseudoaleatorios.
 * El modelo de Monte Carlo solo conoce esta interfaz, no la implementación.
 */
public interface GeneradorAleatorio {

    /** Devuelve el siguiente número pseudoaleatorio uniforme en [0, 1). */
    double siguiente();
}
