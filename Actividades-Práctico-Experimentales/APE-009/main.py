"""APE 09: aceptación-rechazo de Von Neumann. Ejecutar: python main.py"""
import argparse, csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from src.aceptacion_rechazo import generar_muestra, calcular_eficiencia

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"resultados"
FIG=OUT/"graficas"

def graficar(nombre, potencia, x, u, mask, n):
    FIG.mkdir(parents=True,exist_ok=True)
    # Gráfica de candidatos aceptados/rechazados y frontera
    fig,ax=plt.subplots(figsize=(8,5))
    ax.scatter(x[~mask],u[~mask],s=8,alpha=.35,label=f"Rechazados ({(~mask).sum():,})")
    ax.scatter(x[mask],u[mask],s=8,alpha=.35,label=f"Aceptados ({mask.sum():,})")
    xx=np.linspace(0,1,300)
    ax.plot(xx,xx**potencia,lw=2.3,label=rf"Frontera $U=X^{potencia}$")
    ax.set(xlim=(0,1),ylim=(0,1),xlabel="Candidato X",ylabel="Valor uniforme U",
           title=f"Aceptación-rechazo: {nombre} (N={n:,})")
    ax.grid(alpha=.25); ax.legend(); fig.tight_layout()
    fig.savefig(FIG/f"{nombre}_curva.png",dpi=160); plt.close(fig)
    # Histograma y densidad objetivo
    fig,ax=plt.subplots(figsize=(8,5))
    ax.hist(x[mask],bins=30,density=True,alpha=.65,edgecolor="white",label="Muestra aceptada")
    ax.plot(xx,(potencia+1)*xx**potencia,lw=2.4,label="Densidad teórica")
    ax.set(xlim=(0,1),xlabel="Valor generado",ylabel="Densidad",
           title=f"Histograma de valores aceptados: {nombre} (N={n:,})")
    ax.grid(alpha=.25); ax.legend(); fig.tight_layout()
    fig.savefig(FIG/f"{nombre}_histograma.png",dpi=160); plt.close(fig)

def main():
    parser=argparse.ArgumentParser(description="Simulación del método de aceptación-rechazo.")
    parser.add_argument("--seed",type=int,default=2026,help="Semilla reproducible (por defecto 2026).")
    seed=parser.parse_args().seed
    filas=[]
    for nombre,k,semilla in [("f_2x",1,seed),("f_3x2",2,seed+1)]:
        for n in [1000,5000,10000]:
            x,u,mask=generar_muestra(n,k,semilla)
            na,nr,ef=calcular_eficiencia(mask)
            teorica=100/(k+1)
            filas.append({"distribucion":nombre,"candidatos":n,"aceptados":na,"rechazados":nr,
              "eficiencia_experimental_pct":round(ef,4),"eficiencia_teorica_pct":round(teorica,4),
              "diferencia_puntos_porcentuales":round(ef-teorica,4),"semilla":semilla})
            graficar(nombre,k,x,u,mask,n)
    OUT.mkdir(exist_ok=True)
    with (OUT/"resultados_aceptacion_rechazo.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)
    print("\nAPE 09 - Método de aceptación-rechazo de Von Neumann")
    print(f"Semilla principal: {seed}")
    print(f"{'Distribución':<12} {'N':>8} {'Aceptados':>10} {'Rechazados':>11} {'Eficiencia':>12} {'Teórica':>10}")
    for r in filas:
        print(f"{r['distribucion']:<12} {r['candidatos']:>8} {r['aceptados']:>10} {r['rechazados']:>11} "
              f"{r['eficiencia_experimental_pct']:>11.4f}% {r['eficiencia_teorica_pct']:>9.4f}%")
    print("\nCSV y gráficas guardados en la carpeta resultados/.")

if __name__=="__main__": main()
