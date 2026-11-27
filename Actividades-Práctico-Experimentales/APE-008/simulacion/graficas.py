"""Funciones de presentación de gráficas, reutilizables en GUI y consola."""
import numpy as np
from matplotlib.figure import Figure
from .modelo import TASAS, densidad


def figuras(resultado):
    u = resultado.uniformes
    tasa = resultado.tasa_principal
    x = resultado.exponenciales[tasa]
    f1 = Figure(figsize=(8, 4.5), layout='constrained')
    ax = f1.subplots()
    ax.hist(u, bins=30, range=(0, 1), density=True, color='#4984ac', edgecolor='white', label='Muestra uniforme')
    ax.axhline(1, color='#b64b38', label='Densidad teórica')
    ax.set(title='Distribución uniforme U(0,1)', xlabel='U', ylabel='Densidad', xlim=(0, 1))
    ax.legend()
    f2 = Figure(figsize=(8, 4.5), layout='constrained')
    ax = f2.subplots()
    ax.hist(x, bins=50, density=True, color='#4984ac', alpha=.8, label='Muestra exponencial')
    puntos = np.linspace(0, x.max(), 500)
    ax.plot(puntos, densidad(puntos, tasa), color='#b64b38', lw=2, label='Densidad teórica')
    ax.set(title=f'Distribución exponencial (λ = {tasa:g})', xlabel='X', ylabel='Densidad')
    ax.legend()
    f3 = Figure(figsize=(9, 4.8), layout='constrained')
    ax = f3.subplots()
    # Los mismos límites y bordes permiten comparar las tres distribuciones.
    limite = max(resultado.exponenciales[t].max() for t in TASAS)
    bordes = np.linspace(0, limite, 61)
    for t, color in zip(TASAS, ['#3977ab', '#26856b', '#b65c32']):
        ax.hist(resultado.exponenciales[t], bins=bordes, density=True, histtype='step', lw=2, color=color, label=f'λ = {t:g}')
    ax.set(title='Comparación de histogramas exponenciales', xlabel='X', ylabel='Densidad')
    ax.legend()
    for f in (f1, f2, f3):
        f.axes[0].grid(axis='y', alpha=.2)
    return {'uniforme': f1, 'exponencial': f2, 'comparacion_lambda': f3}
