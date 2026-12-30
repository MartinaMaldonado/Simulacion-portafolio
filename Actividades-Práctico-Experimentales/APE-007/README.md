# Práctica 7 – Estimación de π con el método de Monte Carlo (Python y Java)

**Asignatura:** Simulación · **Unidad 2** · Carrera de Computación – UNL
Programa de consola (sin interfaz gráfica) con arquitectura **MVC**, implementado en **Python** y **Java**, con comparativa estadística (chi-cuadrado y Kolmogorov-Smirnov).

---

## 1. Modelo matemático

Se lanza un punto uniforme `(X, Y)` en el cuadrado `[0,1]²` y se define la variable indicadora:

```
I = 1  si  X² + Y² ≤ 1   (cae dentro del cuarto de círculo)
I = 0  en otro caso
P(I = 1) = p = π/4
```

Con `N` puntos, `Nc ~ Binomial(N, p)` y el estimador es **π ≈ 4·Nc / N**.

- Es insesgado: `E[π̂] = π`
- Varianza: `Var[π̂] = π(4 − π)/N`
- Error estándar: `EE = √(π(4−π)/N) ≈ 1.642/√N` → el error baja como `1/√N`.

## 2. Estructura del proyecto (MVC)

```
montecarlo_pi/
├── README.md
├── ejecutar_todo.py            <- corre Python + Java + comparativa con un comando
├── python/
│   ├── main.py                 <- punto de entrada
│   ├── config.py               <- N, semilla, réplicas, valores críticos
│   ├── modelo/                 <- MODELO (lógica y matemática, sin print)
│   │   ├── generador.py        (generador LCG, patrón Strategy)
│   │   ├── modelo_pi.py        (modelo matemático de π)
│   │   ├── pruebas.py          (chi-cuadrado y Kolmogorov-Smirnov)
│   │   ├── experimento.py      (orquesta el experimento para un N)
│   │   ├── comparador.py       (Python vs Java + conclusiones)
│   │   ├── repositorio.py      (lee/escribe CSV, patrón Repository)
│   │   └── resultado.py        (objeto de datos)
│   ├── vista/vista_consola.py  <- VISTA (menú y tablas en terminal)
│   └── controlador/controlador.py  <- CONTROLADOR
├── java/src/
│   ├── app/                    (Main.java y Configuracion.java)
│   ├── modelo/                 (mismas clases del modelo en Java)
│   ├── vista/VistaConsola.java
│   └── controlador/ControladorExperimento.java
└── resultados/                 <- aquí se guardan los CSV y comparativa.txt
```

**Patrones de diseño:** MVC, Strategy (interfaz `GeneradorAleatorio`), Repository (acceso a CSV) e inyección de dependencias en `main`.

## 3. Requisitos

- **Python 3.8 o superior** (solo librería estándar; no hay que instalar nada).
- **JDK 17 o superior** (debe estar `javac` y `java` en el PATH).
  Verifique con: `python --version`, `javac -version`, `java -version`.

> En Linux/Mac use `python3` en lugar de `python` si es necesario.

## 4. Cómo ejecutarlo en VS Code

Abra la carpeta `montecarlo_pi` en VS Code (**File → Open Folder**) y abra una terminal (**Terminal → New Terminal**). Todos los comandos se escriben **desde la raíz** del proyecto.

### Opción A – Un solo comando (recomendada)

```
python ejecutar_todo.py
```

Ejecuta en orden: experimento en Python → compila y corre Java → comparativa Python vs Java.

### Opción B – Paso a paso (con menú)

```
# 1) Python
python python/main.py            # menú: 1 = ejecutar experimento, 0 = salir

# 2) Java (compilar y ejecutar)
javac -encoding UTF-8 -sourcepath java/src -d java/out java/src/app/Main.java
java -cp java/out app.Main       # menú: 1 = ejecutar experimento, 0 = salir

# 3) Comparativa (necesita haber corrido 1 y 2)
python python/main.py            # menú: 2 = comparar Python vs Java
```

Atajos sin menú: `python python/main.py --auto`, `java -cp java/out app.Main --auto` y `python python/main.py --comparar`.

El experimento completo tarda unos 10–20 segundos (el N = 1 000 000 en Python es el más lento).

## 5. Qué produce

| Archivo | Contenido |
|---|---|
| `resultados/resultados_python.csv` | Resultados y pruebas de Python |
| `resultados/resultados_java.csv` | Resultados y pruebas de Java |
| `resultados/comparativa.txt` | Tablas comparativas y conclusiones (listo para copiar al informe) |

Tablas que muestra cada programa:

1. **Tabla 1** – N, Nc, π estimado, error absoluto y tiempo (formato de la guía).
2. **Tabla 2** – Uniformidad del generador: chi-cuadrado (gl = 9, crítico 16.919) y Kolmogorov-Smirnov (crítico 1.358/√N).
3. **Tabla 3** – Ajuste de los aciertos a Binomial(N, π/4) (chi-cuadrado, gl = 1, crítico 3.841), error estándar teórico y variabilidad del error en 10 réplicas.

La **comparativa** agrega: π y tiempos lado a lado, **chi-cuadrado de homogeneidad** Python vs Java (tabla 2×2, gl = 1) y conclusiones automáticas. Todas las pruebas usan α = 5 %: si el estadístico es menor al crítico, **no se rechaza H0**.

## 6. Detalles importantes

- **Misma secuencia en ambos lenguajes:** la guía lo exige, pero `random`/NumPy y `java.util.Random` usan algoritmos distintos. Por eso se implementó el **mismo LCG de 64 bits** (constantes de Knuth) con la misma semilla en los dos lenguajes; así Nc y π̂ coinciden exactamente y solo cambian los tiempos.
- **Tiempos:** se mide solo el bucle de Monte Carlo, promediando 5 repeticiones. En Java se hace un calentamiento previo de la JVM (JIT). Los tiempos dependen de su equipo.
- **Cambiar parámetros:** edite `python/config.py` **y** `java/src/app/Configuracion.java` con los mismos valores (N, semilla, réplicas); si no coinciden, las secuencias serán distintas. Después vuelva a compilar Java.
- **Salida en ASCII:** el texto de la terminal no lleva tildes a propósito para evitar problemas de codificación en Windows.
- **Rúbrica de la guía:** menciona "modelo M/M/1", que parece un error de otra práctica; aquí corresponde al modelo de Monte Carlo de π.

## 7. Solución de problemas

| Problema | Solución |
|---|---|
| `javac` no se reconoce | Instale un JDK 17+ (p. ej. Temurin) y agréguelo al PATH; reinicie VS Code. |
| `python` no se reconoce | Use `python3` o `py`. |
| `Falta un archivo de resultados` al comparar | Ejecute primero el experimento en Python **y** en Java. |
| Carpeta `resultados` vacía o en otro sitio | Ejecute siempre desde la raíz `montecarlo_pi/`. |
