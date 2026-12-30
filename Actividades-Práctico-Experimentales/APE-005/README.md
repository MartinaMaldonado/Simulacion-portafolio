# Práctica 5 — Generador Congruencial Lineal (Python y Java)

Este proyecto implementa un Generador Congruencial Lineal (LCG) de forma paralela en Python y Java bajo los mismos parámetros matemáticos. Su propósito es generar series de 10 000 muestras en ambos lenguajes, contrastar la equivalencia de sus salidas, evaluar el comportamiento estadístico y comprobar el alcance del período con distintas semillas.

Ecuación del generador:
X(n+1) = (a * X(n) + c) mod m
U(n) = X(n) / m

Parámetros configurados:
- Multiplicador (a): 1664525
- Incremento (c): 1013904223
- Módulo (m): 2^32 (4294967296)
- Semillas evaluadas: 12345, 54321 y 2026
- Tamaño de muestra: 10 000 valores

## Tecnologías

- Python 3.10 o superior con Matplotlib
- Java JDK 17 o superior
- Módulo unittest para validación

## Instalación

Preparar el entorno desde el directorio de la práctica:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

## Uso

Ejecución integral y suite de pruebas:

    python3 main.py
    python3 main.py --sin-periodo
    python3 -m unittest -v

Al correr main.py, se compila el código Java en java/build/, se ejecuta y se coteja su secuencia contra la de Python.

Compilación y uso directo de Java:

    cd java
    javac -d build *.java
    java -cp build Main generar 10000 12345 lcg_java.csv
    java -cp build Main periodo 12345

## Estructura del proyecto

    model.py            Logica del LCG, calculo de periodo, Hull-Dobell y metricas
    controller.py       Orquestacion entre Python y Java y verificacion de igualdad
    view.py             Salida en consola, exportacion CSV y generacion de graficos
    main.py             Punto de entrada principal
    test_model.py       Pruebas unitarias del modelo
    test_controller.py  Pruebas de comparacion entre lenguajes
    java/Lcg.java       Implementacion del generador en Java
    java/Main.java      CLI para generar CSV o medir el periodo
    reporte/            Plantilla HTML del informe
    resultados/         Salidas generadas por la ejecucion

## Información adicional

Resumen comparativo por semilla:

    Semilla | Coincidencia | Media  | Varianza | Chi-cuadrado (crit. 16.919) | r(1)
    12345   | 10000/10000  | 0.4988 | 0.0830   | 214.16                      | -0.0153
    54321   | 10000/10000  | 0.4989 | 0.0836   | 607.23                      | -0.0020
    2026    | 10000/10000  | 0.4991 | 0.0845   | 517.52                      | 0.0021

Observaciones relevantes:
- Ambas implementaciones entregan exactamente la misma serie numérica.
- Al satisfacer Hull-Dobell, se alcanza el ciclo completo; la rutina en Java verificó los 4 294 967 296 estados.
- Los k bits inferiores repiten cada 2^k pasos (el bit menos significativo alterna).
- Al probar parámetros deficientes (m = 16), el ciclo se reduce a 8, 2 o 1.

Salidas guardadas en resultados/:
- comparacion_20.csv: primeros 20 registros comparados.
- lcg_python_<semilla>.csv y lcg_java_<semilla>.csv: series completas de 10 000 datos.
- secuencia.png, distribucion.png, semillas.png y periodo_parametros.png.

El desarrollo teórico y las respuestas a control se documentan en Reporte_Practica_05.pdf (construido a partir de reporte/reporte.html).
