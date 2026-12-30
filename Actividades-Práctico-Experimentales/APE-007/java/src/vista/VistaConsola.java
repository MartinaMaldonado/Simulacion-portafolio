package vista;

import app.Configuracion;
import modelo.ResultadoExperimento;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Scanner;

/**
 * VISTA: única capa que imprime y lee de la terminal. No calcula nada; solo da
 * formato a los datos que le entrega el Controlador.
 *
 * El texto es ASCII (sin tildes, "pi", "chi2") a propósito, para que se vea bien
 * en cualquier terminal de Windows sin problemas de codificación.
 */
public final class VistaConsola {

    private final Scanner teclado = new Scanner(System.in);

    // ------------------------------------------------------------ utilidades
    /** Formatea con punto decimal siempre (Locale.US), sin depender del sistema. */
    private static String f(String formato, Object... args) {
        return String.format(Locale.US, formato, args);
    }

    /** Dibuja una tabla de texto con columnas alineadas a la derecha. */
    private static String tabla(String[] encabezados, List<String[]> filas) {
        int[] anchos = new int[encabezados.length];
        for (int i = 0; i < encabezados.length; i++) {
            anchos[i] = encabezados[i].length();
        }
        for (String[] fila : filas) {
            for (int i = 0; i < fila.length; i++) {
                anchos[i] = Math.max(anchos[i], fila[i].length());
            }
        }
        StringBuilder linea = new StringBuilder("+");
        for (int a : anchos) {
            linea.append("-".repeat(a + 2)).append("+");
        }
        StringBuilder sb = new StringBuilder();
        sb.append(linea).append("\n").append(filaTexto(encabezados, anchos)).append("\n").append(linea).append("\n");
        for (String[] fila : filas) {
            sb.append(filaTexto(fila, anchos)).append("\n");
        }
        sb.append(linea);
        return sb.toString();
    }

    private static String filaTexto(String[] celdas, int[] anchos) {
        StringBuilder sb = new StringBuilder("|");
        for (int i = 0; i < celdas.length; i++) {
            sb.append(" ").append(" ".repeat(anchos[i] - celdas[i].length())).append(celdas[i]).append(" |");
        }
        return sb.toString();
    }

    private static String decision(double estadistico, double critico) {
        return estadistico < critico ? "No rechaza H0" : "Rechaza H0";
    }

    // -------------------------------------------------------------- entrada
    public void mostrarMenu() {
        System.out.println("\n==============================================");
        System.out.println("  MONTE CARLO - Estimacion de pi (Java)");
        System.out.println("==============================================");
        System.out.println("  1. Ejecutar experimento en Java");
        System.out.println("  0. Salir");
        System.out.println("  (La comparativa se genera desde el programa de Python, opcion 2)");
    }

    /** Devuelve la opción elegida, o "0" si ya no hay más entrada. */
    public String leerOpcion() {
        System.out.print("Elija una opcion: ");
        return teclado.hasNextLine() ? teclado.nextLine().trim() : "0";
    }

    // --------------------------------------------------------------- salida
    public void mostrarMensaje(String texto) {
        System.out.println(texto);
    }

    public void mostrarProgreso(int n) {
        System.out.println(f("  Ejecutando N = %,d ...", n));
    }

    public void mostrarResultados(String lenguaje, List<ResultadoExperimento> resultados) {
        List<String[]> t1 = new ArrayList<>();
        List<String[]> t2 = new ArrayList<>();
        List<String[]> t3 = new ArrayList<>();
        for (ResultadoExperimento r : resultados) {
            t1.add(new String[]{f("%,d", r.n()), f("%,d", r.aciertos()), f("%.6f", r.piEstimado()),
                    f("%.6f", r.errorAbsoluto()), f("%.4f", r.tiempoMs())});

            double ksCrit = Configuracion.CONSTANTE_KS / Math.sqrt(r.n());
            boolean ok = r.chi2Uniforme() < Configuracion.CRITICO_CHI_UNIFORME && r.ksD() < ksCrit;
            t2.add(new String[]{f("%,d", r.n()), f("%.4f", r.chi2Uniforme()), f("%.5f", r.ksD()),
                    f("%.5f", ksCrit), ok ? "No rechaza H0" : "Rechaza H0"});

            t3.add(new String[]{f("%,d", r.n()), f("%.6f", r.errorTeorico()), f("%.4f", r.chi2Circulo()),
                    decision(r.chi2Circulo(), Configuracion.CRITICO_CHI_1GL),
                    f("%.6f", r.errMedioReplicas()), f("%.6f", r.errDesvReplicas())});
        }

        System.out.println("\n=== RESULTADOS EN " + lenguaje.toUpperCase() + " ===\n");
        System.out.println("TABLA 1. Estimacion de pi (formato de la guia)");
        System.out.println(tabla(new String[]{"N", "Nc", "pi estimado", "Error abs.", "Tiempo (ms)"}, t1));
        System.out.println();
        System.out.println(f("TABLA 2. Uniformidad del generador (chi2 crit. gl=9: %s; KS crit. = %s/raiz(N); alfa=5%%)",
                Configuracion.CRITICO_CHI_UNIFORME, Configuracion.CONSTANTE_KS));
        System.out.println(tabla(new String[]{"N", "chi2", "KS D", "KS critico", "Decision"}, t2));
        System.out.println();
        System.out.println(f("TABLA 3. Ajuste de aciertos a Binomial(N, pi/4) (chi2 crit. gl=1: %s) y variabilidad en %d replicas",
                Configuracion.CRITICO_CHI_1GL, Configuracion.REPLICAS));
        System.out.println(tabla(new String[]{"N", "EE teorico", "chi2 circulo", "Decision",
                "Err. medio rep.", "Desv. rep."}, t3));
    }
}
