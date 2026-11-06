package modelo;

/** Cálculo complementario de pi mediante el método Monte Carlo. */
public class EstimadorPi {
    public static class ResultadoPi {
        public final double estimado;
        public final double errorAbsoluto;
        public final int cantidadPares;

        public ResultadoPi(double estimado, double errorAbsoluto, int cantidadPares) {
            this.estimado = estimado;
            this.errorAbsoluto = errorAbsoluto;
            this.cantidadPares = cantidadPares;
        }
    }

    public static ResultadoPi estimar(double[] datos) {
        int cantidadPares = datos.length / 2;
        if (cantidadPares == 0) {
            throw new IllegalArgumentException("Se necesitan al menos dos números.");
        }

        int dentro = 0;
        for (int i = 0; i < cantidadPares * 2; i += 2) {
            double x = datos[i];
            double y = datos[i + 1];
            if (x * x + y * y <= 1.0) {
                dentro++;
            }
        }

        double estimado = 4.0 * dentro / cantidadPares;
        return new ResultadoPi(estimado, Math.abs(estimado - Math.PI), cantidadPares);
    }
}
