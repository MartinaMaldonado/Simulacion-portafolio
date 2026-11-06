import controlador.ControladorPractica;

/** Punto de entrada del programa Java. */
public class Main {
    public static void main(String[] args) {
        try {
            new ControladorPractica().ejecutar();
        } catch (Exception error) {
            System.err.println("No se pudo ejecutar la práctica: " + error.getMessage());
            error.printStackTrace();
        }
    }
}
