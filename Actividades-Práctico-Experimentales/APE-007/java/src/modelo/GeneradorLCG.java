package modelo;

/**
 * Generador congruencial lineal (LCG) de 64 bits.
 *
 * ¿Por qué no usamos java.util.Random?
 *   La guía exige que Python y Java produzcan LA MISMA secuencia con los mismos
 *   parámetros. Los generadores por defecto de cada lenguaje son distintos, así
 *   que implementamos el MISMO algoritmo en ambos (constantes de Knuth, MMIX):
 *
 *       estado(k+1) = (A * estado(k) + C) mod 2^64
 *       u(k)        = (estado(k) >>> 11) / 2^53        -> número en [0, 1)
 *
 * En Java, la aritmética de 'long' ya es módulo 2^64 (desborda y "da la vuelta"),
 * por eso no hace falta ninguna máscara como en Python.
 */
public final class GeneradorLCG implements GeneradorAleatorio {

    private static final long A = 6364136223846793005L;
    private static final long C = 1442695040888963407L;
    private static final double ESCALA = 1.0 / (1L << 53);   // 2^-53 (conversión exacta)

    private long estado;

    public GeneradorLCG(long semilla) {
        this.estado = semilla;
    }

    @Override
    public double siguiente() {
        // 1) Avanzamos el estado (desbordamiento = mod 2^64)
        estado = A * estado + C;
        // 2) Tomamos los 53 bits altos (>>> es desplazamiento SIN signo) y escalamos a [0,1)
        return (estado >>> 11) * ESCALA;
    }

    /**
     * Mezclador de bits (SplitMix64): deriva semillas bien separadas a partir de
     * enteros consecutivos, para que las réplicas sean independientes.
     */
    public static long mezclarSemilla(long valor) {
        long z = valor + 0x9E3779B97F4A7C15L;
        z = (z ^ (z >>> 30)) * 0xBF58476D1CE4E5B9L;
        z = (z ^ (z >>> 27)) * 0x94D049BB133111EBL;
        return z ^ (z >>> 31);
    }
}
