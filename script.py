import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import statsmodels.formula.api as smf

data = pd.read_csv('Mic/DataBase.csv')    
print(data.head())

# 1. MODELO DE REGRESIÓN Y RESUMEN ESTADÍSTICO
modelo_educacion = smf.ols(formula='Ingreso_Mensual ~ Years_Education', data=data).fit(cov_type='HC3')
print("="*60)
print("RESULTADOS DEL MODELO: INGRESO VS EDUCACIÓN")
print("="*60)
print(modelo_educacion.summary())

# 2. BOXPLOT: INGRESO VS EDUCACIÓN
plt.figure(figsize=(10, 6))
data.boxplot(column='Ingreso_Mensual', by='Years_Education', grid=False, 
                  patch_artist=True, boxprops=dict(facecolor='lightgreen', color='green'), 
                  medianprops=dict(color='red', linewidth=2))
plt.title('Distribución de Ingresos según Años de Educación', fontsize=12, fontweight='bold')
plt.suptitle('')
plt.xlabel('Años de Educación Formal')
plt.ylabel('Ingreso Mensual Neto (S/.)')
plt.show()

# 3. GRÁFICA FINAL DE REGRESIÓN
plt.figure(figsize=(10, 6))
plt.scatter(data['Years_Education'], data['Ingreso_Mensual'], alpha=0.5, color='gray', label='Datos reales')

predicciones_edu = modelo_educacion.predict(data)
plt.plot(data['Years_Education'], predicciones_edu, color='red', linewidth=3, label='Línea de Regresión OLS')

plt.title('Modelo Final de Regresión: Ingreso según Educación', fontsize=12, fontweight='bold')
plt.xlabel('Años de Educación Formal')
plt.ylabel('Ingreso Mensual Neto (S/.)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
