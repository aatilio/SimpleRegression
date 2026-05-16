# Reporte de Regresión: Ingreso vs Educación en el Sector Minero

Este reporte explica de manera sencilla la relación entre los años de educación formal y el ingreso mensual neto de los trabajadores en el **sector minero**, basado en el análisis de los datos.

## ¿De qué trata esta regresión?
El objetivo de este análisis es entender cómo influye la educación en los ingresos de las personas que laboran en el **sector minero**. Específicamente, buscamos responder a la pregunta: **¿Cuánto aumenta el ingreso mensual por cada año adicional de educación?**

Para esto, se utilizó un modelo de regresión lineal simple, donde:
- **Variable Independiente (X):** Años de Educación Formal (`Años de Educación`).
- **Variable Dependiente (Y):** Ingreso Mensual Neto (`Ingreso Mensual`).

---

## Ecuación Final del Modelo
Tras procesar los datos (y aplicar correcciones por heterocedasticidad), la función estimada es:

$$Y = 419.87 + 170.02 \times X$$

O escrito de forma más clara:
**Ingreso Mensual = 419.87 + 170.02 × (Años de Educación)**

### Interpretación simple:
*   **S/. 419.87** es el ingreso base estimado (teórico) para alguien con 0 años de educación.
*   **S/. 170.02** es lo que **aumenta tu sueldo mensual en promedio** por cada año que estudias. Por ejemplo, si estudias 5 años más, tu sueldo aumentaría en promedio unos S/. 850.

---

## Resultados Clave
*   **R-cuadrado ($R^2$):** `0.1517` (15.17%). Esto significa que la educación explica el 15.17% de la diferencia de ingresos entre las personas. El otro 85% depende de otras cosas (experiencia, tipo de trabajo, suerte, etc.).
*   **Heterocedasticidad:** Se detectó que la variabilidad de los ingresos crece a mayor educación (los profesionales pueden ganar muy poco o muchísimo). Por eso se usó un método "robusto" para que los cálculos sean confiables.

---

## Gráficas de los Resultados

### 1. Distribución de Ingresos (Boxplot)
Este gráfico muestra cómo se distribuyen los sueldos según los años de estudio. Las cajas verdes muestran dónde se concentra la mayoría de la gente y la línea roja es la mediana.

![Boxplot](boxplot.png)

### 2. Línea de Regresión Final
Aquí puedes ver los datos reales (puntos grises) y la línea roja que representa nuestro modelo. Se nota claramente la tendencia hacia arriba.

![Regresión Final](regresion_final.png)

### 3. Captura de Resultados (Statsmodels)
Aquí se muestra la salida oficial del software estadístico con todos los detalles técnicos del modelo:

```text
                            OLS Regression Results                            
==============================================================================
Dep. Variable:        Ingreso_Mensual   R-squared:                       0.152
Model:                            OLS   Adj. R-squared:                  0.150
Method:                 Least Squares   F-statistic:                     109.8
Date:                Sat, 16 May 2026   Prob (F-statistic):           1.71e-23
Time:                        13:27:33   Log-Likelihood:                -4595.4
No. Observations:                 536   AIC:                             9195.
Df Residuals:                     534   BIC:                             9203.
Df Model:                           1                                         
Covariance Type:                  HC3                                         
===================================================================================
                      coef    std err          z      P>|z|      [0.025      0.975]
-----------------------------------------------------------------------------------
Intercept         419.8748    173.643      2.418      0.016      79.542     760.208
Years_Education   170.0231     16.225     10.479      0.000     138.223     201.823
==============================================================================
Omnibus:                       56.022   Durbin-Watson:                   1.520
Prob(Omnibus):                  0.000   Jarque-Bera (JB):               70.887
Skew:                           0.865   Prob(JB):                     4.05e-16
Kurtosis:                       3.427   Cond. No.                         46.6
==============================================================================

Notes:
[1] Standard Errors are heteroscedasticity robust (HC3)
```

