import numpy as np
import pandas as pd

np.random.seed(42)
n = 8000 

edad = np.random.choice(['Joven', 'Adulto'], n, p=[0.86, 0.14])
trabajo = []
for e in edad:
    if e == 'Joven':
        trabajo.append(np.random.choice(['Solo_estudia', 'Trabaja'], p=[0.7, 0.3]))
    else:
        trabajo.append(np.random.choice(['Solo_estudia', 'Trabaja'], p=[0.4, 0.6]))
trabajo = np.array(trabajo)

promedio = np.random.choice(['Alto', 'Medio', 'Bajo'], n, p=[0.41, 0.44, 0.15])
cursos_desap = np.random.choice(['Ninguno', 'Uno', 'Dos_o_mas'], n, p=[0.60, 0.25, 0.15])
creditos = np.random.choice(['Completo', 'Parcial'], n, p=[0.73, 0.27])
deudor = np.random.choice(['Si', 'No'], n, p=[0.22, 0.78])
beca = np.random.choice(['Si', 'No'], n, p=[0.17, 0.83])
tutoria = np.random.choice(['Si', 'No'], n, p=[0.40, 0.60])

riesgo_score = (
    (trabajo == 'Trabaja').astype(int) * 0.35 +
    (promedio == 'Bajo').astype(int) * 0.50 +
    (cursos_desap == 'Dos_o_mas').astype(int) * 0.40 +
    (deudor == 'Si').astype(int) * 0.30 -
    (beca == 'Si').astype(int) * 0.25 -
    (tutoria == 'Si').astype(int) * 0.20 +
    np.random.normal(0, 0.1, n)
)

riesgo = pd.cut(riesgo_score, bins=[-np.inf, 0.2, 0.6, np.inf], labels=['Bajo', 'Medio', 'Alto'])
riesgo = riesgo.astype(str)

desercion = []
for r in riesgo:
    if r == 'Alto':
        desercion.append(np.random.choice(['Si', 'No'], p=[0.85, 0.15]))
    elif r == 'Medio':
        desercion.append(np.random.choice(['Si', 'No'], p=[0.40, 0.60]))
    else:
        desercion.append(np.random.choice(['Si', 'No'], p=[0.05, 0.95]))
desercion = np.array(desercion)

df = pd.DataFrame({
    'Edad': edad, 'Trabajo': trabajo, 'Promedio': promedio,
    'CursosDesap': cursos_desap, 'Creditos': creditos, 'Deudor': deudor,
    'Beca': beca, 'Tutoria': tutoria, 'Riesgo': riesgo, 'Desercion': desercion
})

df.to_csv('dataset_sintetico.csv', index=False, encoding='utf-8-sig')
print("¡Dataset de 8000 registros generado exitosamente!")
print(df['Desercion'].value_counts(normalize=True) * 100)
