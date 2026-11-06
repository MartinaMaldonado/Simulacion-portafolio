# Práctica 06 - Validación de números pseudoaleatorios

Proyecto de la asignatura **Simulación**. Incluye una implementación en Python y otra en Java, organizadas con el patrón MVC (Modelo, Vista y Controlador).

## 1. ¿Qué hace el proyecto?

1. Genera números pseudoaleatorios con el método congruencial lineal (LCG).
2. Aplica Chi-cuadrado usando 10 intervalos en [0, 1).
3. Aplica Kolmogorov-Smirnov y compara la distribución acumulada empírica con la uniforme teórica.
4. Calcula el valor p y muestra la decisión usando α = 0.05.
5. Ejecuta las cantidades 1 000, 10 000, 100 000 y 1 000 000.
6. Compara dos configuraciones del generador.
7. Calcula también una estimación de π por Monte Carlo porque la tabla de resultados de la guía incluye las columnas “π estimado” y “Error”. Este cálculo es complementario: el procedimiento de la guía no explica cómo estimar π, por lo que no reemplaza las pruebas Chi-cuadrado ni KS.

## 2. Organización MVC

En las dos implementaciones se separan las responsabilidades:

- **Modelo:** contiene los parámetros LCG, la generación de números y los cálculos estadísticos.
- **Vista:** se encarga de mostrar los resultados en la terminal.
- **Controlador:** coordina el proceso, ejecuta los experimentos y guarda los resultados.

### Carpetas principales

```text
Practica06_Validacion_Aleatorios/
├── python/
│   ├── modelo/
│   ├── vista/
│   ├── controlador/
│   ├── main.py
│   └── comparar_resultados.py
├── java/
│   └── src/
│       ├── modelo/
│       ├── vista/
│       ├── controlador/
│       └── Main.java
├── resultados/
│   └── graficas/
└── requirements.txt
```

## 3. Configuraciones LCG

Los dos lenguajes usan los mismos parámetros para que la secuencia sea reproducible.

| Parámetro | Configuración A | Configuración B |
|---|---:|---:|
| Semilla | 12345 | 7 |
| Multiplicador (a) | 1664525 | 5 |
| Incremento (c) | 1013904223 | 1 |
| Módulo (m) | 4294967296 | 16 |

La **Configuración A** es la principal y utiliza un módulo de 32 bits. La **Configuración B** tiene un módulo muy pequeño y se incluye como ejemplo de una configuración limitada para comparar sus resultados. No se presenta como un generador recomendado.

La fórmula utilizada es:

`X(n+1) = (a * X(n) + c) mod m`

Y cada estado se transforma a [0, 1) con:

`R(n) = X(n+1) / m`

## 4. Ejecutar en Visual Studio Code (Ubuntu)

Abre en VS Code la carpeta `Practica06_Validacion_Aleatorios` completa. Después abre la terminal integrada con **Terminal > New Terminal** o `Ctrl + Shift + ` (la tecla de acento grave).

### A. Ejecutar Python

En la terminal escribe estos comandos, uno por uno:

```bash
cd python
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r ../requirements.txt
python main.py
```

La primera vez se crea el entorno virtual `.venv` y se instalan NumPy, Matplotlib y Pandas. En las siguientes ejecuciones, no hace falta crear el entorno ni reinstalar las bibliotecas. Basta con:

```bash
cd python
source .venv/bin/activate
python main.py
```

Si Ubuntu indica que falta el módulo `venv`, instala el paquete y repite la creación del entorno:

```bash
sudo apt install python3-venv
```

### B. Ejecutar Java

Abre otra terminal en VS Code o vuelve a la terminal actual. Ejecuta:

```bash
cd java
java -version
javac -version
mkdir -p out
javac -encoding UTF-8 -d out $(find src -name "*.java")
java -cp out Main
```

La carpeta `out` guarda los archivos compilados `.class`. Si haces cambios en el código Java, vuelve a ejecutar los comandos `javac` y `java`.

Si Ubuntu indica que no encuentra `javac`, instala el JDK:

```bash
sudo apt update
sudo apt install default-jdk
```

### C. Crear la comparación Python-Java

Cuando ya hayas ejecutado Python y Java, vuelve a la carpeta `python` y ejecuta:

```bash
cd ../python
source .venv/bin/activate
python comparar_resultados.py
```

Este paso une los resultados de los dos lenguajes y crea `resultados/comparacion_final.csv`. Las columnas `mismo_estado_final` y `misma_huella_secuencia` permiten comprobar que ambos terminaron en el mismo estado y generaron la misma huella de secuencia para cada configuración y cantidad. Como ambos aplican la misma fórmula, semilla y parámetros, la secuencia debe coincidir.

## 5. Archivos que se generan

Después de ejecutar ambos programas encontrarás:

- `resultados/python_resultados.csv`: resultados calculados en Python.
- `resultados/java_resultados.csv`: resultados calculados en Java.
- `resultados/comparacion_final.csv`: tabla unificada para comparar los lenguajes.
- `resultados/graficas/ks_configuracion_a.png`: curva empírica frente a la uniforme teórica.
- `resultados/graficas/ks_configuracion_b.png`: la misma comparación para la configuración B.
- `resultados/graficas/chi_configuracion_a.png`: frecuencias observadas y esperadas.
- `resultados/graficas/chi_configuracion_b.png`: frecuencias observadas y esperadas para B.

Las gráficas se generan con 10 000 datos para que se puedan leer con facilidad. Las pruebas estadísticas sí se ejecutan con los cuatro tamaños indicados.

Los archivos CSV se pueden abrir con LibreOffice Calc o Excel para preparar las tablas del informe.

En esta carpeta se dejan resultados de una ejecución de comprobación para que puedas ver el formato esperado. Al ejecutar los programas en tu computador, los CSV se vuelven a generar y los tiempos reflejarán tu equipo.

## 6. Cómo interpretar las pruebas

La hipótesis nula de la guía es:

- **H0:** los números siguen una distribución uniforme U(0,1).
- **H1:** los números no siguen una distribución uniforme.

Se usa `α = 0.05`:

- Si `p >= 0.05`, **no se rechaza H0**. Los resultados no muestran evidencia suficiente para descartar la uniformidad.
- Si `p < 0.05`, **se rechaza H0**. Los resultados muestran evidencia de que la secuencia no se ajusta a la distribución uniforme.

No rechazar H0 no demuestra que los números sean verdaderamente aleatorios. Solo indica que esta prueba no encontró evidencia suficiente para rechazar la hipótesis de uniformidad.

### Sobre los valores p

- El valor p de Chi-cuadrado se obtiene usando la distribución Chi-cuadrado con `10 - 1 = 9` grados de libertad.
- El valor p de KS se calcula con una aproximación asintótica de la distribución de Kolmogorov, adecuada como aproximación para estos tamaños de muestra. Se usa la misma fórmula en Python y Java para que la comparación sea coherente.

## 7. Sobre la estimación de π

La tabla de la página 6 de la guía solicita `π estimado` y `Error`, aunque el procedimiento de las páginas anteriores no describe esa parte. Para no dejar esas columnas vacías, el proyecto agrega una estimación Monte Carlo sencilla:

1. Se toman los números generados de dos en dos para formar puntos `(x, y)`.
2. Se cuenta cuántos cumplen `x² + y² <= 1`.
3. Se calcula `π estimado = 4 * (puntos dentro del cuarto de círculo / total de puntos)`.
4. El error se calcula como `|π estimado - π real|`.

En esta implementación, `N` representa la cantidad de números pseudoaleatorios generados, por lo que se usan `N/2` puntos. Es importante mencionar esta suposición en el informe y confirmar con el docente si esperaba otra interpretación de la columna.

## 8. Recomendaciones para la entrega

1. Ejecuta primero Python y después Java, sin cambiar los parámetros.
2. Ejecuta `comparar_resultados.py` al final.
3. Abre `comparacion_final.csv` y comprueba que `mismo_estado_final` aparezca como `True` en todas las filas.
4. Incluye las cuatro gráficas en el informe y comenta las diferencias entre las configuraciones A y B.
5. Explica que la estimación de π se añadió para completar la tabla de resultados de la guía, pero que las pruebas principales de la práctica son Chi-cuadrado y KS.

**Importante:** los tiempos pueden variar entre ejecuciones y entre computadores. No tienen que ser idénticos; precisamente se registran para comparar el rendimiento de Python y Java en el mismo equipo.
