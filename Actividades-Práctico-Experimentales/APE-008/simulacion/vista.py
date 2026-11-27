"""Presentación en texto, exportación y ventana opcional Tkinter."""
from pathlib import Path
import pandas as pd
from .graficas import figuras


def resumen(r):
    x = r.exponenciales[r.tasa_principal]
    lineas = [f'Muestra: {len(r.uniformes)} | Semilla: {r.semilla}',
        f'Uniforme: media = {r.media_uniforme:.6f} (teórica 0.5)',
        f'Uniforme: varianza = {r.varianza_uniforme:.6f} (teórica 0.083333)',
        f'Exponencial λ = {r.tasa_principal:g}: {len(x)} datos',
        'Primeros 10 valores (o todos si N < 10):', ', '.join(f'{v:.6f}' for v in x[:10]),
        '', r.tabla.to_string(index=False, float_format=lambda v: f'{v:.6f}'), '',
        'Interpretación:',
        'El histograma uniforme debe ser aproximadamente plano; el exponencial tiene mayor densidad cerca de cero.',
        'Al aumentar lambda, la media y la varianza disminuyen: los tiempos se concentran cerca de cero.',
        'Las diferencias respecto de la teoría se deben a la variabilidad de una muestra finita.',
        f"En esta corrida, el error máximo de la media es {r.tabla['Error media (%)'].max():.3f}% y el de la varianza es {r.tabla['Error varianza (%)'].max():.3f}%.",
        'La cercanía visual y estadística es descriptiva; no constituye una prueba formal de ajuste.']
    return '\n'.join(lineas)


def exportar(r, destino):
    carpeta = Path(destino)
    carpeta.mkdir(parents=True, exist_ok=True)
    datos = {'U': r.uniformes}
    datos.update({f'X_lambda_{t:g}': x for t, x in r.exponenciales.items()})
    pd.DataFrame(datos).to_csv(carpeta / 'muestras.csv', index=False)
    r.tabla.to_csv(carpeta / 'estadisticas.csv', index=False)
    (carpeta / 'resumen.txt').write_text(resumen(r) + '\n', encoding='utf-8')
    for nombre, figura in figuras(r).items():
        figura.savefig(carpeta / f'{nombre}.png', dpi=150)
    return carpeta.resolve()


class VistaGUI:
    def __init__(self, controlador, n, semilla, tasa):
        import tkinter as tk
        from tkinter import ttk, messagebox, filedialog
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        self.controlador = controlador
        self.tk, self.ttk = tk, ttk
        self.messagebox, self.filedialog = messagebox, filedialog
        self.canvas_class = FigureCanvasTkAgg
        self.root = tk.Tk()
        self.root.title('APE 08 | Transformada inversa')
        self.root.geometry('1050x730')
        self.root.minsize(760, 520)
        barra = ttk.Frame(self.root, padding=12)
        barra.pack(fill='x')
        self.campos = []
        for etiqueta, valor in [('N', n), ('Semilla', semilla), ('Lambda', tasa)]:
            ttk.Label(barra, text=etiqueta).pack(side='left', padx=(0, 4))
            entrada = ttk.Entry(barra, width=10)
            entrada.insert(0, str(valor))
            entrada.pack(side='left', padx=(0, 12))
            self.campos.append(entrada)
        ttk.Button(barra, text='Ejecutar', command=self.ejecutar).pack(side='left')
        ttk.Button(barra, text='Exportar', command=self.guardar).pack(side='left', padx=8)
        self.estado = ttk.Label(self.root, padding=8)
        self.estado.pack(fill='x')
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill='both', expand=True, padx=12, pady=(0,12))
        self.ejecutar()

    def ejecutar(self):
        try:
            n, semilla, tasa = [c.get() for c in self.campos]
            r = self.controlador.ejecutar(int(n), int(semilla), float(tasa))
        except (ValueError, OverflowError) as e:
            self.messagebox.showerror('Datos inválidos', str(e))
            return
        for tab in self.tabs.tabs():
            self.tabs.nametowidget(tab).destroy()
        for nombre, figura in figuras(r).items():
            marco = self.ttk.Frame(self.tabs)
            self.tabs.add(marco, text=nombre.replace('_', ' ').capitalize())
            canvas = self.canvas_class(figura, master=marco)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
        marco = self.ttk.Frame(self.tabs)
        self.tabs.add(marco, text='Estadísticas y análisis')
        texto = self.tk.Text(marco, wrap='none', font=('TkFixedFont', 10))
        sy = self.ttk.Scrollbar(marco, orient='vertical', command=texto.yview)
        sx = self.ttk.Scrollbar(marco, orient='horizontal', command=texto.xview)
        texto.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        sy.pack(side='right', fill='y'); sx.pack(side='bottom', fill='x')
        texto.pack(fill='both', expand=True)
        texto.insert('1.0', resumen(r)); texto.configure(state='disabled')
        self.estado.configure(text=f'{len(r.uniformes):,} datos generados por distribución | λ principal = {r.tasa_principal:g}')

    def guardar(self):
        if self.controlador.resultado is None:
            return
        carpeta = self.filedialog.askdirectory(title='Carpeta para los resultados')
        if carpeta:
            try:
                ruta = self.controlador.exportar(carpeta)
                self.messagebox.showinfo('Exportación', f'Resultados guardados en {ruta}')
            except OSError as e:
                self.messagebox.showerror('Error de exportación', str(e))

    def iniciar(self):
        self.root.mainloop()
