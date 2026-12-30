"""
main.py
-------
Punto de entrada de la versión Python.  Se ejecuta desde la RAIZ del proyecto:

    python python/main.py              -> menu interactivo
    python python/main.py --auto       -> corre el experimento sin menu
    python python/main.py --comparar   -> compara Python vs Java sin menu

Aquí solo se "arma" la aplicación (inyección de dependencias) y se inicia.
"""

import sys

from controlador.controlador import ControladorExperimento
from modelo.experimento import ExperimentoMonteCarlo
from modelo.repositorio import RepositorioResultados
from vista.vista_consola import VistaConsola


def main() -> None:
    controlador = ControladorExperimento(
        VistaConsola(), ExperimentoMonteCarlo(), RepositorioResultados())

    if "--auto" in sys.argv:
        controlador.ejecutar_experimento()
    elif "--comparar" in sys.argv:
        controlador.comparar()
    else:
        controlador.iniciar()


if __name__ == "__main__":
    main()
