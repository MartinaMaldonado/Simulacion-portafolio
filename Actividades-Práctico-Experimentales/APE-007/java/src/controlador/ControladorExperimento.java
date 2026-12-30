package controlador;

import app.Configuracion;
import modelo.ExperimentoMonteCarlo;
import modelo.RepositorioResultados;
import modelo.ResultadoExperimento;
import vista.VistaConsola;

import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/**
 * CONTROLADOR: coordina Modelo y Vista. Recibe la opción del usuario, le pide al
 * modelo que trabaje y a la vista que muestre el resultado. No contiene fórmulas
 * (modelo) ni System.out/Scanner (vista).
 */
public final class ControladorExperimento {

    private final VistaConsola vista;
    private final ExperimentoMonteCarlo experimento;
    private final RepositorioResultados repositorio;

    public ControladorExperimento(VistaConsola vista, ExperimentoMonteCarlo experimento,
                                  RepositorioResultados repositorio) {
        this.vista = vista;
        this.experimento = experimento;
        this.repositorio = repositorio;
    }

    /** Corre el experimento para cada N, lo muestra y lo guarda en CSV. */
    public void ejecutarExperimento() {
        vista.mostrarMensaje("\nIniciando experimento en Java...");
        List<ResultadoExperimento> resultados = new ArrayList<>();
        for (int n : Configuracion.TAMANIOS) {
            vista.mostrarProgreso(n);
            resultados.add(experimento.ejecutar(n));
        }
        vista.mostrarResultados("Java", resultados);
        try {
            Path ruta = repositorio.guardar("java", resultados);
            vista.mostrarMensaje("\nResultados guardados en: " + ruta);
        } catch (IOException e) {
            vista.mostrarMensaje("\nNo se pudo guardar el CSV: " + e.getMessage());
        }
    }

    /** Bucle del menú interactivo. */
    public void iniciar() {
        while (true) {
            vista.mostrarMenu();
            String opcion = vista.leerOpcion();
            if (opcion.equals("0")) {
                vista.mostrarMensaje("Hasta luego.");
                break;
            } else if (opcion.equals("1")) {
                ejecutarExperimento();
            } else {
                vista.mostrarMensaje("Opcion no valida.");
            }
        }
    }
}
