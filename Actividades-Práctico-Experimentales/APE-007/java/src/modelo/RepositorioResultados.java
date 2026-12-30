package modelo;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;

/**
 * Patrón REPOSITORY: aísla el acceso a archivos. Guarda los resultados en
 * resultados/resultados_java.csv con el MISMO formato que Python, para que el
 * comparador de Python pueda leerlos.
 *
 * Se ejecuta desde la raíz del proyecto, donde está la carpeta "resultados".
 */
public final class RepositorioResultados {

    private static final String ENCABEZADO =
            "n,aciertos,pi_estimado,error_absoluto,error_teorico,tiempo_ms,"
          + "chi2_uniforme,ks_d,chi2_circulo,err_medio_replicas,err_desv_replicas";

    /** Busca la carpeta "resultados" en la raíz (o un nivel arriba si se corre desde java/). */
    private Path carpetaResultados() {
        Path actual = Paths.get("resultados");
        Path padre = Paths.get("..", "resultados");
        if (Files.isDirectory(actual)) {
            return actual;
        }
        if (Files.isDirectory(padre)) {
            return padre;
        }
        return actual;   // si no existe, se crea
    }

    public Path guardar(String lenguaje, List<ResultadoExperimento> resultados) throws IOException {
        Path carpeta = carpetaResultados();
        Files.createDirectories(carpeta);
        Path ruta = carpeta.resolve("resultados_" + lenguaje + ".csv");
        try (BufferedWriter escritor = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
            escritor.write(ENCABEZADO);
            escritor.write("\n");
            for (ResultadoExperimento r : resultados) {
                // Double.toString no depende del idioma del sistema (siempre usa punto decimal)
                escritor.write(String.join(",",
                        Integer.toString(r.n()), Long.toString(r.aciertos()),
                        Double.toString(r.piEstimado()), Double.toString(r.errorAbsoluto()),
                        Double.toString(r.errorTeorico()), Double.toString(r.tiempoMs()),
                        Double.toString(r.chi2Uniforme()), Double.toString(r.ksD()),
                        Double.toString(r.chi2Circulo()), Double.toString(r.errMedioReplicas()),
                        Double.toString(r.errDesvReplicas())));
                escritor.write("\n");
            }
        }
        return ruta.toAbsolutePath().normalize();
    }
}
