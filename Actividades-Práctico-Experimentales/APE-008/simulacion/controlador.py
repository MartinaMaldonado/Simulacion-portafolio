"""Coordina el modelo y la vista, conservando la última simulación válida."""
from .modelo import simular
from .vista import exportar


class Controlador:
    def __init__(self):
        self.resultado = None

    def ejecutar(self, n, semilla, tasa):
        self.resultado = simular(n, semilla, tasa)
        return self.resultado

    def exportar(self, carpeta):
        if self.resultado is None:
            raise ValueError('Primero ejecuta la simulación.')
        return exportar(self.resultado, carpeta)
