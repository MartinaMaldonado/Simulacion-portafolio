"""Une los resultados de Python y Java en una sola tabla comparativa."""

from pathlib import Path
import pandas as pd


raiz = Path(__file__).resolve().parents[1]
archivo_python = raiz / "resultados" / "python_resultados.csv"
archivo_java = raiz / "resultados" / "java_resultados.csv"
archivo_salida = raiz / "resultados" / "comparacion_final.csv"

if not archivo_python.exists() or not archivo_java.exists():
    raise SystemExit(
        "Faltan resultados. Ejecuta primero Python y Java para crear "
        "python_resultados.csv y java_resultados.csv."
    )

python = pd.read_csv(archivo_python)
java = pd.read_csv(archivo_java)

comparacion = python.merge(
    java,
    on=["configuracion", "N"],
    suffixes=("_python", "_java"),
    validate="one_to_one",
)

# El estado final debe coincidir porque ambos programas usan la misma fórmula,
# semilla y parámetros. Es una comprobación práctica de la secuencia generada.
comparacion["misma_huella_secuencia"] = (
    comparacion["huella_secuencia_python"] == comparacion["huella_secuencia_java"]
)
comparacion["mismo_estado_final"] = (
    comparacion["estado_final_python"] == comparacion["estado_final_java"]
)

# Esta es la tabla solicitada en la guía, acompañada de resultados estadísticos.
columnas = [
    "configuracion", "N", "pi_estimado_python", "error_pi_python",
    "tiempo_segundos_python", "tiempo_segundos_java", "mismo_estado_final",
    "misma_huella_secuencia",
    "chi_cuadrado_python", "p_chi_cuadrado_python", "ks_D_python",
    "p_KS_aproximado_python", "chi_cuadrado_java", "p_chi_cuadrado_java",
    "ks_D_java", "p_KS_aproximado_java",
]
comparacion[columnas].to_csv(archivo_salida, index=False, float_format="%.12g")

print("Comparación creada correctamente:")
print(archivo_salida)
print("\nResumen de coincidencia de estado final:")
print(comparacion[["configuracion", "N", "mismo_estado_final", "misma_huella_secuencia"]].to_string(index=False))
print("\nNota: el tiempo depende del computador y de los procesos que estén ejecutándose.")
