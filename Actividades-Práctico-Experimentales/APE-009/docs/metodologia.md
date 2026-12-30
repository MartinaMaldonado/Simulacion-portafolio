# Metodología de la APE 09

1. Definir la distribución objetivo y la distribución propuesta.
2. Establecer la constante M que acota la razón entre ambas densidades.
3. Generar N candidatos X con distribución uniforme en [0,1].
4. Generar N valores U independientes con distribución uniforme en [0,1].
5. Para f(x)=2x, aceptar X si U <= X. Para f(x)=3x², aceptar X si U <= X².
6. Contabilizar candidatos aceptados y rechazados.
7. Calcular eficiencia = (aceptados / candidatos) * 100.
8. Comparar la eficiencia experimental con 50 % o 33,33 %, según el caso.
9. Elaborar la gráfica de aceptación-rechazo y el histograma de la muestra aceptada.
