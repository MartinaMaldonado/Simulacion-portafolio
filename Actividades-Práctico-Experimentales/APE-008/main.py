"""Punto de entrada: interfaz de escritorio o ejecución por terminal."""
import argparse
from simulacion.controlador import Controlador
from simulacion.vista import VistaGUI, resumen


def main():
    parser = argparse.ArgumentParser(description='APE 08: Transformada inversa')
    parser.add_argument('--cli', action='store_true', help='Ejecutar sin ventana y exportar resultados')
    parser.add_argument('--n', type=int, default=10000, help='Cantidad de datos')
    parser.add_argument('--semilla', type=int, default=42, help='Semilla reproducible')
    parser.add_argument('--lambda', dest='tasa', type=float, default=0.5, help='Tasa principal')
    parser.add_argument('--salida', default='resultados', help='Carpeta de exportación en modo CLI')
    args = parser.parse_args()
    controlador = Controlador()
    if args.cli:
        try:
            r = controlador.ejecutar(args.n, args.semilla, args.tasa)
            print(resumen(r))
            print('\nArchivos guardados en:', controlador.exportar(args.salida))
        except (ValueError, OSError, OverflowError) as e:
            parser.error(str(e))
    else:
        try:
            import tkinter as tk
        except ImportError:
            parser.error('Tkinter no está instalado. Consulta el README o usa --cli.')
        try:
            VistaGUI(controlador, args.n, args.semilla, args.tasa).iniciar()
        except tk.TclError as e:
            parser.error(f'No se pudo abrir la ventana: {e}. Usa --cli si no tienes entorno gráfico.')


if __name__ == '__main__':
    main()
