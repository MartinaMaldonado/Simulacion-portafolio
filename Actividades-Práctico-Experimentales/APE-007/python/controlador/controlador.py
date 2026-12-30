"""
controlador.py  (CONTROLADOR)
-----------------------------
Coordina Modelo y Vista: recibe la opción del usuario, le pide al modelo que
trabaje y le pide a la vista que muestre el resultado.
No contiene fórmulas (modelo) ni print/input (vista).
"""

import config
from modelo.comparador import ComparadorLenguajes
from modelo.experimento import ExperimentoMonteCarlo
from modelo.repositorio import RepositorioResultados
from vista.vista_consola import VistaConsola


class ControladorExperimento:

    def __init__(self, vista: VistaConsola, experimento: ExperimentoMonteCarlo,
                 repositorio: RepositorioResultados):
        self._vista = vista
        self._experimento = experimento
        self._repositorio = repositorio

    # ---------------------------------------------------------- casos de uso
    def ejecutar_experimento(self) -> None:
        """Corre el experimento para cada N, lo muestra y lo guarda en CSV."""
        self._vista.mostrar_mensaje("\nIniciando experimento en Python (puede tardar unos segundos)...")
        resultados = []
        for n in config.TAMANIOS:
            self._vista.mostrar_progreso(n)
            resultados.append(self._experimento.ejecutar(n))
        self._vista.mostrar_resultados("Python", resultados)
        ruta = self._repositorio.guardar("python", resultados)
        self._vista.mostrar_mensaje(f"\nResultados guardados en: {ruta}")

    def comparar(self) -> None:
        """Lee los CSV de Python y Java, compara y guarda el informe."""
        try:
            res_py = self._repositorio.cargar("python")
            res_java = self._repositorio.cargar("java")
        except FileNotFoundError as error:
            self._vista.mostrar_mensaje(
                f"\nFalta un archivo de resultados ({error.filename}).\n"
                "Ejecute primero el experimento en Python (opcion 1) y en Java.")
            return
        filas = ComparadorLenguajes.comparar(res_py, res_java)
        conclusiones = ComparadorLenguajes.conclusiones(filas)
        informe = self._vista.construir_informe(filas, conclusiones)
        self._vista.mostrar_informe(informe)
        ruta = self._repositorio.guardar_informe(informe)
        self._vista.mostrar_mensaje(f"\nInforme guardado en: {ruta}")

    # --------------------------------------------------------- bucle del menú
    def iniciar(self) -> None:
        acciones = {"1": self.ejecutar_experimento, "2": self.comparar}
        while True:
            self._vista.mostrar_menu()
            opcion = self._vista.leer_opcion()
            if opcion == "0":
                self._vista.mostrar_mensaje("Hasta luego.")
                break
            accion = acciones.get(opcion)
            if accion:
                accion()
            else:
                self._vista.mostrar_mensaje("Opcion no valida.")
