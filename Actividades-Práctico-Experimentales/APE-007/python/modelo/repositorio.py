"""
repositorio.py  (MODELO)
------------------------
Patrón REPOSITORY: aísla el acceso a archivos del resto del programa.
Guarda/lee los resultados en CSV dentro de la carpeta  resultados/  (raíz del
proyecto). Java escribe en el MISMO formato, y así Python puede compararlos.
"""

import csv
from dataclasses import fields
from pathlib import Path
from typing import List

from modelo.resultado import ResultadoExperimento

# Carpeta  <raiz del proyecto>/resultados  (calculada a partir de este archivo)
CARPETA_RESULTADOS = Path(__file__).resolve().parent.parent.parent / "resultados"
COLUMNAS = [campo.name for campo in fields(ResultadoExperimento)]


class RepositorioResultados:

    def ruta_csv(self, lenguaje: str) -> Path:
        return CARPETA_RESULTADOS / f"resultados_{lenguaje}.csv"

    def guardar(self, lenguaje: str, resultados: List[ResultadoExperimento]) -> Path:
        CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)
        ruta = self.ruta_csv(lenguaje)
        with open(ruta, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(COLUMNAS)
            for r in resultados:
                escritor.writerow([getattr(r, columna) for columna in COLUMNAS])
        return ruta

    def cargar(self, lenguaje: str) -> List[ResultadoExperimento]:
        """Lee el CSV de un lenguaje. Lanza FileNotFoundError si aún no existe."""
        ruta = self.ruta_csv(lenguaje)
        resultados = []
        with open(ruta, newline="", encoding="utf-8") as archivo:
            for fila in csv.DictReader(archivo):
                resultados.append(ResultadoExperimento(
                    n=int(fila["n"]), aciertos=int(fila["aciertos"]),
                    pi_estimado=float(fila["pi_estimado"]),
                    error_absoluto=float(fila["error_absoluto"]),
                    error_teorico=float(fila["error_teorico"]),
                    tiempo_ms=float(fila["tiempo_ms"]),
                    chi2_uniforme=float(fila["chi2_uniforme"]),
                    ks_d=float(fila["ks_d"]),
                    chi2_circulo=float(fila["chi2_circulo"]),
                    err_medio_replicas=float(fila["err_medio_replicas"]),
                    err_desv_replicas=float(fila["err_desv_replicas"]),
                ))
        return resultados

    def guardar_informe(self, texto: str) -> Path:
        CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)
        ruta = CARPETA_RESULTADOS / "comparativa.txt"
        ruta.write_text(texto, encoding="utf-8")
        return ruta
