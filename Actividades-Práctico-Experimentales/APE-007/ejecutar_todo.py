"""
ejecutar_todo.py
----------------
Atajo para correr TODO el proyecto con un solo comando (desde la raiz):

    python ejecutar_todo.py

Pasos:  1) experimento en Python  2) compila y corre el experimento en Java
        3) genera la comparativa Python vs Java (resultados/comparativa.txt)

Requisitos: Python 3.8+ y JDK 17+ (javac y java disponibles en el PATH).
"""

import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


def ejecutar(titulo: str, comando: list) -> None:
    """Ejecuta un comando desde la raiz del proyecto; si falla, detiene todo."""
    print(f"\n######## {titulo} ########", flush=True)
    resultado = subprocess.run(comando, cwd=RAIZ)
    if resultado.returncode != 0:
        print(f"\nError en el paso: {titulo}")
        sys.exit(resultado.returncode)


def main() -> None:
    if shutil.which("javac") is None or shutil.which("java") is None:
        print("No se encontro 'javac'/'java' en el PATH. Instale un JDK 17 o superior "
              "(vea el README) y vuelva a intentar.")
        sys.exit(1)

    ejecutar("1/4  Experimento en Python",
             [sys.executable, "python/main.py", "--auto"])
    ejecutar("2/4  Compilando Java",
             ["javac", "-encoding", "UTF-8", "-sourcepath", "java/src",
              "-d", "java/out", "java/src/app/Main.java"])
    ejecutar("3/4  Experimento en Java",
             ["java", "-cp", "java/out", "app.Main", "--auto"])
    ejecutar("4/4  Comparativa Python vs Java",
             [sys.executable, "python/main.py", "--comparar"])


if __name__ == "__main__":
    main()
