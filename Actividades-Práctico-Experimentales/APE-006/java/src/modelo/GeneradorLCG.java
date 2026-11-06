package modelo;

/** Modelo encargado de generar la secuencia mediante la fórmula LCG. */
public class GeneradorLCG {
    private final ConfiguracionLCG configuracion;
    private long estadoActual;
    private long huellaSecuencia;

    public GeneradorLCG(ConfiguracionLCG configuracion) {
        this.configuracion = configuracion;
        this.estadoActual = configuracion.semilla;
        this.huellaSecuencia = 0L;
    }

    public double[] generar(int cantidad) {
        if (cantidad <= 0) {
            throw new IllegalArgumentException("La cantidad debe ser mayor que cero.");
        }

        double[] valores = new double[cantidad];
        for (int i = 0; i < cantidad; i++) {
            // X(n+1) = (a * X(n) + c) módulo m.
            // Con los parámetros de esta práctica, la operación cabe en un long.
            estadoActual = (configuracion.multiplicador * estadoActual
                    + configuracion.incremento) % configuracion.modulo;

            // Normalizamos el estado para obtener un número entre 0 y 1.
            valores[i] = (double) estadoActual / configuracion.modulo;

            // Huella sencilla para comparar la secuencia entre Python y Java.
            huellaSecuencia = (huellaSecuencia * 31L + estadoActual) % 1_000_000_007L;
        }
        return valores;
    }

    public long getEstadoFinal() {
        return estadoActual;
    }

    public long getHuellaSecuencia() {
        return huellaSecuencia;
    }
}
