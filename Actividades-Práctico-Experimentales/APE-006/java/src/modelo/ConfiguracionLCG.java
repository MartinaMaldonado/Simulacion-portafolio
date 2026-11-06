package modelo;

/** Guarda los cuatro parámetros necesarios para el generador LCG. */
public class ConfiguracionLCG {
    public final String nombre;
    public final long semilla;
    public final long multiplicador;
    public final long incremento;
    public final long modulo;
    public final String descripcion;

    public ConfiguracionLCG(String nombre, long semilla, long multiplicador,
                            long incremento, long modulo, String descripcion) {
        this.nombre = nombre;
        this.semilla = semilla;
        this.multiplicador = multiplicador;
        this.incremento = incremento;
        this.modulo = modulo;
        this.descripcion = descripcion;
    }

    /** Configuración principal de 32 bits. */
    public static ConfiguracionLCG configuracionA() {
        return new ConfiguracionLCG(
                "Configuracion_A", 12345L, 1664525L, 1013904223L,
                4294967296L, "LCG de 32 bits (configuración principal)."
        );
    }

    /** Configuración de módulo pequeño para observar un generador limitado. */
    public static ConfiguracionLCG configuracionB() {
        return new ConfiguracionLCG(
                "Configuracion_B", 7L, 5L, 1L, 16L,
                "LCG con módulo pequeño (configuración de baja calidad)."
        );
    }
}
