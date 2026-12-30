package modelo;

import app.Configuracion;

/**
 * Orquesta el experimento completo para UN tamaño de muestra N:
 *   1) Estimación de pi con la semilla base y su tiempo de ejecución.
 *   2) Pruebas de uniformidad (chi-cuadrado y KS) sobre los N números.
 *   3) Chi-cuadrado de ajuste de los aciertos.
 *   4) Réplicas con semillas distintas para medir la variabilidad del error.
 *
 * No imprime ni lee archivos: eso es trabajo de la Vista y del Repositorio.
 */
public final class ExperimentoMonteCarlo {

    private final ModeloPiMonteCarlo modelo = new ModeloPiMonteCarlo();
    private boolean calentado = false;

    /**
     * Calentamiento de la JVM: las primeras ejecuciones corren interpretadas y
     * son lentas hasta que el compilador JIT optimiza el bucle. Se ejecuta una
     * vez, sin cronometrar, para que las mediciones sean justas.
     */
    private void calentarJvm() {
        if (calentado) {
            return;
        }
        for (int i = 0; i < 5; i++) {
            modelo.contarAciertos(200_000, new GeneradorLCG(Configuracion.SEMILLA));
        }
        calentado = true;
    }

    public ResultadoExperimento ejecutar(int n) {
        calentarJvm();

        // ---- 1) Estimación + cronómetro (misma semilla => mismo resultado) ----
        double sumaMs = 0.0;
        long aciertos = 0;
        for (int r = 0; r < Configuracion.REPETICIONES_TIEMPO; r++) {
            GeneradorAleatorio generador = new GeneradorLCG(Configuracion.SEMILLA);
            long inicio = System.nanoTime();
            aciertos = modelo.contarAciertos(n, generador);
            sumaMs += (System.nanoTime() - inicio) / 1_000_000.0;
        }
        double tiempoMs = sumaMs / Configuracion.REPETICIONES_TIEMPO;

        double piEstimado = ModeloPiMonteCarlo.estimarPi(aciertos, n);
        double error = ModeloPiMonteCarlo.errorAbsoluto(piEstimado);
        double errorTeorico = ModeloPiMonteCarlo.errorEstandarTeorico(n);

        // ---- 2) Pruebas de uniformidad del generador (fuera del cronómetro) ----
        GeneradorAleatorio generador = new GeneradorLCG(Configuracion.SEMILLA);
        double[] valores = new double[n];
        for (int i = 0; i < n; i++) {
            valores[i] = generador.siguiente();
        }
        double chi2Uniforme = PruebasEstadisticas.chi2Uniformidad(valores, Configuracion.CLASES_CHI);
        double ksD = PruebasEstadisticas.ksUniformidad(valores);

        // ---- 3) Ajuste de los aciertos a Binomial(N, pi/4) ----
        double chi2Circulo = PruebasEstadisticas.chi2Circulo(aciertos, n);

        // ---- 4) Réplicas independientes (semillas mezcladas) ----
        int replicas = Configuracion.REPLICAS;
        double[] errores = new double[replicas];
        double suma = 0.0;
        for (int i = 1; i <= replicas; i++) {
            long semillaI = GeneradorLCG.mezclarSemilla(Configuracion.SEMILLA + i);
            long ncI = modelo.contarAciertos(n, new GeneradorLCG(semillaI));
            errores[i - 1] = ModeloPiMonteCarlo.errorAbsoluto(ModeloPiMonteCarlo.estimarPi(ncI, n));
            suma += errores[i - 1];
        }
        double errMedio = suma / replicas;
        double errDesv = 0.0;
        if (replicas > 1) {
            double acum = 0.0;
            for (double e : errores) {
                acum += (e - errMedio) * (e - errMedio);
            }
            errDesv = Math.sqrt(acum / (replicas - 1));   // desviación muestral (n-1)
        }

        return new ResultadoExperimento(n, aciertos, piEstimado, error, errorTeorico,
                tiempoMs, chi2Uniforme, ksD, chi2Circulo, errMedio, errDesv);
    }
}
