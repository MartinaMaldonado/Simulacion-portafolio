# APE 09 – Generación de variables aleatorias mediante aceptación-rechazo de Von Neumann

**Asignatura:** Simulación  
**Carrera:** Computación – Quinto ciclo  
**Universidad:** Universidad Nacional de Loja  
**Estudiante:** Martina Alejandra Maldonado Machuca  
**Docente:** José O. Guamán Q.  
**Unidad:** U2 – Generación de números pseudoaleatorios y generación de variables aleatorias

---

## 1. Descripción del proyecto

Este proyecto implementa en Python el método de aceptación-rechazo de Von Neumann para generar muestras que sigan una distribución de probabilidad objetivo. El programa genera candidatos, aplica una condición matemática para aceptarlos o rechazarlos, calcula la eficiencia y compara el resultado experimental con el valor teórico.

Se incluyen dos casos:

- **Actividad principal:** \(f(x)=2x\), \(0\leq x\leq1\), distribución propuesta \(g(x)=1\), constante \(M=2\) y condición de aceptación \(U\leq X\). La eficiencia teórica es **50 %**.
- **Actividad complementaria:** \(f(x)=3x^2\), \(0\leq x\leq1\), \(g(x)=1\), \(M=3\) y condición \(U\leq X^2\). La eficiencia teórica es **33,33 %**.

Para cada caso se realizan experimentos con **1 000, 5 000 y 10 000 candidatos**, tal como solicita la guía. Se generan una tabla CSV, gráficas de aceptación-rechazo e histogramas de la muestra aceptada.

## 2. Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Lenguaje principal |
| NumPy | Generación de valores uniformes y operaciones numéricas |
| Matplotlib | Elaboración de gráficas |
| CSV | Almacenamiento de resultados |
| Visual Studio Code o terminal | Edición y ejecución |
| Git y GitHub | Control de versiones y publicación |

No se necesita una base de datos ni un servidor.

## 3. Instalación

### Requisitos previos
- Python 3.10 o superior.
- pip disponible.
- Git (opcional).

### Obtener el proyecto
Se puede descargar el ZIP y extraerlo. Si se publica en GitHub, se puede clonar con:

```bash
git clone URL_DEL_REPOSITORIO
cd APE09_Von_Neumann
```

### Crear un entorno virtual (recomendado)

**Windows:**
```bash
py -m venv .venv
.venv\Scripts\activate
```

**Linux o macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Instalar dependencias
```bash
python -m pip install -r requirements.txt
```

## 4. Uso

Desde la carpeta principal, ejecutar:

```bash
python main.py
```

En Windows también se puede utilizar `py main.py`.

El programa realiza los seis experimentos, muestra los candidatos aceptados y rechazados y calcula la eficiencia experimental. Los archivos generados se guardan en `resultados/`.

Para cambiar la semilla aleatoria y repetir el experimento con otra secuencia:

```bash
python main.py --seed 1234
```

La semilla predeterminada es `2026`, lo que permite reproducir los resultados.

## 5. Fundamento matemático

El método requiere una distribución propuesta \(g(x)\) y una constante \(M\) que cumpla:

\[
f(x)\leq M g(x)
\]

Se generan \(X\sim U(0,1)\) y \(U\sim U(0,1)\), independientes. Se acepta el candidato cuando:

\[
U\leq\frac{f(X)}{M g(X)}
\]

### Distribución principal

\[
f(x)=2x,\quad g(x)=1,\quad M=2
\]

Por tanto, la condición se reduce a \(U\leq X\). La eficiencia teórica es:

\[
E_T=\frac{1}{M}\times100=50\%
\]

### Actividad complementaria

\[
f(x)=3x^2,\quad g(x)=1,\quad M=3
\]

La condición es \(U\leq X^2\), y la eficiencia teórica es:

\[
E_T=\frac{1}{3}\times100\approx33,33\%
\]

La eficiencia experimental se calcula con:

\[
E=\frac{N_A}{N_G}\times100
\]

Donde \(N_A\) es el número de candidatos aceptados y \(N_G\) es el total de candidatos generados.

## 6. Estructura del proyecto

```text
APE09_Von_Neumann/
├── main.py
├── requirements.txt
├── README.md
├── src/
│   ├── __init__.py
│   └── aceptacion_rechazo.py
├── resultados/
│   ├── resultados_aceptacion_rechazo.csv
│   └── graficas/
│       ├── f_2x_curva.png
│       ├── f_2x_histograma.png
│       ├── f_3x2_curva.png
│       └── f_3x2_histograma.png
└── docs/
    └── metodologia.md
```

- **`main.py`:** coordina los experimentos, presenta los resultados y genera las gráficas.
- **`src/aceptacion_rechazo.py`:** contiene las funciones para generar candidatos y calcular la eficiencia.
- **`requirements.txt`:** registra las bibliotecas necesarias.
- **`resultados/`:** almacena la tabla CSV y las gráficas.
- **`docs/`:** contiene una síntesis del procedimiento.\n- **`tests/`:** incluye pruebas sencillas para comprobar reproducibilidad y cálculos básicos.\n- **`.gitignore`:** evita publicar archivos temporales del entorno de desarrollo.

## 7. Resultados y análisis

La tabla `resultados/resultados_aceptacion_rechazo.csv` contiene los candidatos generados, aceptados, rechazados, la eficiencia experimental y la eficiencia teórica de cada experimento.

Al aumentar el número de candidatos, la eficiencia experimental tiende a aproximarse al valor teórico, aunque puede presentar variaciones por el carácter aleatorio del proceso. Para la distribución principal se espera un valor cercano al 50 %; para la complementaria, uno cercano al 33,33 %.

Las gráficas de curva muestran los candidatos aceptados y rechazados respecto a la frontera de aceptación. Los histogramas permiten observar la distribución de los valores aceptados y compararla con la densidad teórica.

Los valores exactos se obtienen al ejecutar el programa y quedan registrados en el archivo CSV.

## 8. Preguntas de control

**1. ¿Cuál es el fundamento matemático del método de aceptación-rechazo de Von Neumann?**  
Se basa en generar candidatos a partir de una distribución propuesta y aceptarlos con una probabilidad que depende de la relación entre la distribución objetivo y la propuesta. Así, los valores aceptados siguen la distribución que se desea obtener.

**2. ¿Por qué es necesario utilizar una constante M para aplicar este método?**  
Porque establece un límite para la relación entre la distribución objetivo y la propuesta. Debe cumplirse \(f(x)\leq Mg(x)\) en todo el intervalo, para que la probabilidad de aceptación no sea mayor que uno.

**3. ¿Qué representa la variable aleatoria uniforme U en el algoritmo?**  
Es un valor aleatorio entre cero y uno que se utiliza para decidir si el candidato se acepta o se rechaza al compararlo con la probabilidad de aceptación.

**4. ¿Por qué algunos candidatos generados son rechazados?**  
Porque no todos cumplen la condición de aceptación. Los candidatos que quedan fuera de la región establecida por dicha condición se descartan y no forman parte de la muestra final.

**5. ¿Qué relación existe entre la constante M y la eficiencia del algoritmo?**  
La eficiencia teórica es inversamente proporcional a M. Si M aumenta, la probabilidad de aceptar candidatos disminuye y se necesitan más intentos.

**6. ¿Qué consecuencias tiene seleccionar una distribución propuesta muy diferente de la distribución objetivo?**  
Puede aumentar el valor de M y provocar que se rechacen más candidatos. Esto reduce la eficiencia y hace que se necesiten más generaciones para obtener la muestra final.

**7. ¿Qué sucede con la precisión de los resultados cuando se incrementa el número de muestras?**  
Generalmente, las estimaciones se estabilizan y la eficiencia experimental tiende a acercarse a la teórica. Aun así, pueden mantenerse pequeñas variaciones por el azar.

**8. ¿En qué situaciones resulta conveniente utilizar aceptación-rechazo en lugar del método de la transformada inversa?**  
Es conveniente cuando no se dispone fácilmente de la función inversa de la distribución acumulada, pero sí se puede generar desde una distribución propuesta y calcular la probabilidad de aceptación.

## 9. Información adicional\n\n### Ejecutar pruebas básicas\n\nDesde la carpeta principal, ejecutar `python -m unittest discover -s tests`. Estas pruebas verifican la repetibilidad con la misma semilla y el cálculo de la eficiencia.

### Consideraciones
- Los experimentos utilizan una semilla para facilitar la repetición de los resultados.
- Los candidatos aceptados constituyen la muestra final; los rechazados no se incorporan al histograma.
- La eficiencia se calcula respecto al total de candidatos generados, como indica la guía.
- La actividad complementaria se mantiene separada de la principal para facilitar la comparación.

### Autoría
**Martina Alejandra Maldonado Machuca**  
Estudiante de quinto ciclo – Carrera de Computación  
Universidad Nacional de Loja

### Licencia
Proyecto desarrollado con fines académicos para la asignatura de Simulación. Se comparte como material de aprendizaje y consulta.

---
**Práctica:** APE 09 | **Año:** 2026
