# APE 08 — Generación de variables aleatorias por Transformada Inversa

Simulador académico en Python para generar variables uniformes y exponenciales, visualizar sus distribuciones y comparar medidas estadísticas. Utiliza una arquitectura Modelo–Vista–Controlador (MVC). No requiere servidor, base de datos ni conexión a Internet después de instalar las dependencias.

## 1. Fundamento matemático

### Distribución uniforme

Se genera una muestra U de N = 10 000 valores pseudoaleatorios uniformes en [0,1). La distribución continua U(0,1) tiene densidad f(u) = 1 para 0 ≤ u ≤ 1 y cero fuera del intervalo. Los extremos tienen probabilidad cero en el modelo continuo. El generador numérico excluye 1 para evitar ln(0).

Para una uniforme en [a,b], la media es (a+b)/2 y la varianza es (b−a)²/12. Sustituyendo a=0 y b=1:

- Media teórica: (0+1)/2 = 0.5.
- Varianza teórica: (1−0)²/12 = 1/12 ≈ 0.083333.

### Distribución exponencial y transformada inversa

La tasa λ representa la frecuencia media de ocurrencia de eventos y debe ser positiva. La densidad es f(x) = λ exp(−λx) para x ≥ 0 y cero para x < 0. Integrando desde 0 hasta x:

F(x) = ∫₀ˣ λ exp(−λt) dt = [−exp(−λt)]₀ˣ = 1 − exp(−λx).

Para transformar un número uniforme, se iguala la acumulada a U y se despeja x:

1. U = 1 − exp(−λx)
2. exp(−λx) = 1 − U
3. ln(exp(−λx)) = ln(1 − U)
4. −λx = ln(1 − U)
5. X = −ln(1 − U)/λ

Como 0 ≤ U < 1, el argumento del logaritmo es positivo y X ≥ 0. Para cualquier x ≥ 0, P(X ≤ x) = P(U ≤ F(x)) = F(x), porque U es uniforme. Por eso X sigue la distribución exponencial buscada. En el código, `-np.log1p(-u)/tasa` evalúa la misma fórmula con mejor precisión numérica. No se usa un generador exponencial directo.

### Medidas estadísticas

Para una muestra x₁,...,xₙ:

- Media experimental = (x₁ + ... + xₙ)/N.
- Varianza experimental = Σ(xᵢ − media)²/N. Se utiliza el divisor N (ddof=0) como medida descriptiva de la muestra; N−1 sería otra convención para estimar la varianza poblacional.
- Media teórica exponencial = 1/λ.
- Varianza teórica exponencial = 1/λ².
- Error porcentual absoluto = |experimental − teórico| / teórico × 100.

Las tasas obligatorias son 0.5, 1.0 y 2.0. Se reutiliza la misma muestra uniforme para aislar el efecto de la tasa. La muestra para λ=0.5 es el caso principal por defecto. El histograma se normaliza como densidad (área total uno), no como frecuencia absoluta, para compararlo con f(x).

## 2. Instalación y ejecución

Requisitos: Python 3.10 o superior (se recomienda 3.11 o 3.12), pip, entorno virtual y Tkinter si se desea utilizar la ventana. Extrae el ZIP y abre una terminal en la carpeta que contiene `main.py`.

### Linux (Ubuntu, Debian y derivados)

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip python3-tk
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

En Fedora se pueden instalar los paquetes del sistema con `sudo dnf install python3 python3-pip python3-tkinter` y luego utilizar los mismos comandos de entorno virtual. En otras distribuciones los nombres de paquetes pueden variar.

### Windows 10/11 (PowerShell)

Instala Python desde https://www.python.org/downloads/ (incluye Tcl/Tk y el lanzador py). Abre PowerShell en la carpeta del proyecto:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

No es necesario activar el entorno ni modificar la política de ejecución de PowerShell. Si se desea activarlo y la política lo permite, utiliza `.\.venv\Scripts\Activate.ps1` y después `python main.py`.

### Modo terminal (sin escritorio gráfico)

Linux, con el entorno virtual activado:

```bash
python main.py --cli
python main.py --cli --n 10000 --semilla 42 --lambda 0.5 --salida resultados
```

Windows:

```powershell
.\.venv\Scripts\python.exe main.py --cli --n 10000 --semilla 42 --lambda 0.5 --salida resultados
```

`--help` muestra los parámetros disponibles. El modo terminal no necesita Tkinter. Los resultados se guardan en la carpeta indicada (por defecto `resultados/`); si se repite una corrida en la misma carpeta, se reemplazan los archivos del mismo nombre.

## 3. Uso de la interfaz

1. Mantener N=10000, semilla=42 y lambda=0.5 para reproducir la corrida de ejemplo.
2. Pulsar **Ejecutar**. La aplicación genera la muestra y actualiza las pestañas.
3. Revisar el histograma uniforme, el exponencial con densidad teórica y la comparación de las tres tasas.
4. Abrir **Estadísticas y análisis** para observar los primeros diez valores, cantidad de datos, tabla y errores.
5. Pulsar **Exportar** y seleccionar una carpeta para guardar CSV, imágenes PNG y resumen.

La semilla y la tasa principal pueden cambiarse; las tres tasas obligatorias siempre se calculan. Una tasa adicional aparece en la tabla y en la gráfica principal. Para la práctica mantener N=10000. No hay necesidad de escribir los 10 000 valores en pantalla: quedan disponibles en el CSV.

## 4. Organización MVC

```text
ape08_transformada_inversa/
├── main.py                   # Entrada y argumentos de consola
├── simulacion/
│   ├── __init__.py
│   ├── modelo.py             # Generación, transformación y estadísticas
│   ├── controlador.py        # Coordina la ejecución
│   ├── vista.py              # Interfaz, resumen y exportación
│   └── graficas.py           # Histogramas y curvas teóricas
├── tests/test_simulacion.py  # Pruebas unitarias
├── resultados_ejemplo/      # Corrida real reproducible
├── requirements.txt
├── .gitignore
└── README.md
```

El modelo no depende de la interfaz. El controlador conserva la última corrida válida. La vista solicita una ejecución al controlador y presenta el resultado; las funciones de gráficas son compartidas entre la interfaz y el modo terminal.

## 5. Resultados e interpretación

Corrida de ejemplo: N=10000, semilla=42, λ principal=0.5. Los archivos incluidos fueron producidos ejecutando el programa.

| λ | Media teórica | Media experimental | Varianza teórica | Varianza experimental | Error media (%) | Error varianza (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 2.00 | 1.987719 | 4.00 | 4.064723 | 0.614071 | 1.618068 |
| 1.0 | 1.00 | 0.993859 | 1.00 | 1.016181 | 0.614071 | 1.618068 |
| 2.0 | 0.50 | 0.496930 | 0.25 | 0.254045 | 0.614071 | 1.618068 |

La media uniforme fue 0.497122 y su varianza 0.083063. Ambas se aproximan a los valores teóricos. El histograma uniforme es aproximadamente plano, mientras el exponencial presenta mayor densidad en los valores pequeños y una cola hacia la derecha. Las tasas mayores reducen los tiempos de espera y su dispersión. Como Xλ = X₁/λ, la media cambia en proporción a 1/λ y la varianza a 1/λ². Al usar la misma muestra, los errores relativos coinciden para las tres tasas. Las diferencias se explican por la variabilidad de una muestra finita; esta comparación no es una prueba formal de bondad de ajuste.

![Uniforme](resultados_ejemplo/uniforme.png)
![Exponencial](resultados_ejemplo/exponencial.png)
![Comparación](resultados_ejemplo/comparacion_lambda.png)

Archivos exportados: `muestras.csv` (U y X para cada tasa), `estadisticas.csv` (tabla y errores), `resumen.txt` (interpretación y primeros diez valores), y tres imágenes PNG.

## 6. Preguntas de control

1. **¿Por qué generar uniformes primero?** Porque la acumulada inversa convierte una probabilidad uniforme en un valor de la distribución objetivo.
2. **¿Relación entre acumulada e inversa?** F(x) entrega la probabilidad acumulada hasta x; F⁻¹(u) devuelve el cuantil asociado a u.
3. **¿Por qué hay concentración cerca de cero?** La densidad exponencial es máxima en cero y decrece para x positivo.
4. **¿Qué pasa si λ aumenta?** Disminuyen la media (1/λ) y la varianza (1/λ²).
5. **¿Por qué difieren las medidas experimentales?** Por la variabilidad aleatoria de una muestra finita.
6. **¿Ventajas de la transformada inversa?** Permite generar diferentes distribuciones a partir de uniformes si se conoce una inversa calculable; hace explícita la transformación. No siempre es el método más eficiente.
7. **¿Aplicaciones reales?** Tiempos entre llegadas, llamadas o fallos cuando el proceso tiene tasa constante y cumple los supuestos del modelo exponencial.

## 7. Pruebas y solución de problemas

Con el entorno virtual activo: `python -m unittest discover -s tests -v`. En Windows sin activar: `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`.

Si falta un módulo, instala las dependencias con el mismo intérprete que ejecuta el programa. Si Tkinter no está disponible, instala el paquete correspondiente o utiliza `--cli`. Si Linux no tiene un servidor gráfico, usa `--cli` para generar los archivos sin ventana.

La ejecución de referencia se verificó en Linux con NumPy 2.3.5, Matplotlib 3.10.8 y Pandas 2.2.3. Los comandos de Windows están preparados para Python nativo, pero no se ha ejecutado el programa en un equipo Windows real.
