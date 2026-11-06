package controlador;

import modelo.ConfiguracionLCG;
import modelo.EstimadorPi;
import modelo.GeneradorLCG;
import modelo.PruebasEstadisticas;
import vista.VistaConsola;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/** Controlador: ejecuta los experimentos y guarda el archivo de resultados. */
public class ControladorPractica {
    private static final int[] CANTIDADES = {1_000, 10_000, 100_000, 1_000_000};
    private static final int INTERVALOS = 10;
    private static final double ALFA = 0.05;

    private final VistaConsola vista = new VistaConsola();
    private final List<String> filas = new ArrayList<>();

    public void ejecutar() throws IOException {
        vista.mostrarEncabezado();

        ConfiguracionLCG[] configuraciones = {
                ConfiguracionLCG.configuracionA(),
                ConfiguracionLCG.configuracionB()
        };

        for (ConfiguracionLCG configuracion : configuraciones) {
            System.out.println("\n>>> " + configuracion.nombre + ": "
                    + configuracion.descripcion);

            for (int cantidad : CANTIDADES) {
                long inicio = System.nanoTime();

                GeneradorLCG generador = new GeneradorLCG(configuracion);
                double[] datos = generador.generar(cantidad);
                PruebasEstadisticas.ResultadoChi chi =
                        PruebasEstadisticas.chiCuadrado(datos, INTERVALOS);
                PruebasEstadisticas.ResultadoKS ks =
                        PruebasEstadisticas.kolmogorovSmirnov(datos);
                EstimadorPi.ResultadoPi pi = EstimadorPi.estimar(datos);

                double tiempo = (System.nanoTime() - inicio) / 1_000_000_000.0;
                long estadoFinal = generador.getEstadoFinal();
                vista.mostrarResultado(configuracion.nombre, cantidad,
                        chi, ks, pi, tiempo, estadoFinal);

                filas.add(crearFila(configuracion.nombre, cantidad, chi, ks,
                        pi, tiempo, estadoFinal, generador.getHuellaSecuencia()));
            }
        }

        guardarResultados();
    }

    private String crearFila(String nombre, int cantidad,
                             PruebasEstadisticas.ResultadoChi chi,
                             PruebasEstadisticas.ResultadoKS ks,
                             EstimadorPi.ResultadoPi pi,
                             double tiempo, long estadoFinal, long huella) {
        String decisionChi = chi.valorP >= ALFA ? "No se rechaza H0" : "Se rechaza H0";
        String decisionKS = ks.valorP >= ALFA ? "No se rechaza H0" : "Se rechaza H0";

        return String.join(",",
                nombre,
                Integer.toString(cantidad),
                formato(chi.estadistico),
                Integer.toString(chi.gradosLibertad),
                unirFrecuencias(chi.observadas),
                formato(chi.esperada),
                formato(chi.valorP),
                formato(ks.estadistico),
                formato(ks.valorP),
                formato(pi.estimado),
                formato(pi.errorAbsoluto),
                formato(tiempo),
                Long.toString(estadoFinal),
                Long.toString(huella),
                decisionChi,
                decisionKS
        );
    }

    private String unirFrecuencias(int[] frecuencias) {
        StringBuilder texto = new StringBuilder();
        for (int i = 0; i < frecuencias.length; i++) {
            if (i > 0) texto.append(";");
            texto.append(frecuencias[i]);
        }
        return texto.toString();
    }

    private String formato(double valor) {
        return String.format(Locale.US, "%.12g", valor);
    }

    private void guardarResultados() throws IOException {
        // El programa se ejecuta desde la carpeta java, por eso subimos un nivel.
        Path carpeta = Path.of("..").toAbsolutePath().normalize().resolve("resultados");
        Files.createDirectories(carpeta);
        Path archivo = carpeta.resolve("java_resultados.csv");

        try (BufferedWriter escritor = Files.newBufferedWriter(
                archivo, StandardCharsets.UTF_8)) {
            escritor.write("configuracion,N,chi_cuadrado,grados_libertad,frecuencias_observadas,frecuencia_esperada,p_chi_cuadrado,"
                    + "ks_D,p_KS_aproximado,pi_estimado,error_pi,tiempo_segundos,"
                    + "estado_final,huella_secuencia,decision_chi,decision_KS");
            escritor.newLine();
            for (String fila : filas) {
                escritor.write(fila);
                escritor.newLine();
            }
        }

        System.out.println("\nResultados guardados en: " + archivo);
    }
}
