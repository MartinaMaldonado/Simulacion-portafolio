package app;

import controlador.ControladorExperimento;
import modelo.ExperimentoMonteCarlo;
import modelo.RepositorioResultados;
import vista.VistaConsola;

/**
 * Punto de entrada de la versión Java. Se ejecuta desde la RAIZ del proyecto:
 *
 *   java -cp java/out app.Main            -> menú interactivo
 *   java -cp java/out app.Main --auto     -> corre el experimento sin menú
 *
 * Aquí solo se "arma" la aplicación (inyección de dependencias) y se inicia.
 */
public final class Main {

    public static void main(String[] args) {
        ControladorExperimento controlador = new ControladorExperimento(
                new VistaConsola(), new ExperimentoMonteCarlo(), new RepositorioResultados());

        if (args.length > 0 && args[0].equals("--auto")) {
            controlador.ejecutarExperimento();
        } else {
            controlador.iniciar();
        }
    }
}
