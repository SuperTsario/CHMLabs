import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.utils import Bunch

# Создаем генератор
rng = np.random.default_rng(67)

# Выборки
A = rng.normal(loc = 0.0, scale = 1, size = 1000)
B = rng.uniform(low = -3.0, high = 3.0, size = 1000)
C1 = rng.normal(loc = -2.0, scale = 0.5, size = 500)
C2 = rng.normal(loc = 2.0, scale = 0.5, size = 500)
C = np.concatenate([C1, C2])
rng.shuffle(C)

np.save(r"..\out\A.npy", A)
np.save(r"..\out\B.npy", B)
np.save(r"..\out\C.npy", C)

# Датасет Ирисов
iris = load_iris(as_frame = True)
df: pd.DataFrame = iris.data.copy()
df.columns = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
df["species"] = pd.Categorical.from_codes(iris.target, iris.target_names)
# Каждая строка кроме заголовка содержит измерения по 4 параметрам и вид ириса, 
# каждый столбец - параметр измерения (длина/ширина чашелистника, длина/ширина лепестка), все единиицы измерения в см.

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df["species"].value_counts())

"""
   sepal_length  sepal_width  petal_length  petal_width species
0           5.1          3.5           1.4          0.2  setosa
1           4.9          3.0           1.4          0.2  setosa
2           4.7          3.2           1.3          0.2  setosa
3           4.6          3.1           1.5          0.2  setosa
4           5.0          3.6           1.4          0.2  setosa
(150, 5)
sepal_length     float64
sepal_width      float64
petal_length     float64
petal_width      float64
species         category
dtype: object
sepal_length    0
sepal_width     0
petal_length    0
petal_width     0
species         0
dtype: int64
species
setosa        50
versicolor    50
virginica     50
Name: count, dtype: int64

Расширофка:
1) В таблице 150 строк и 5 столбцов
2) Все характеристики - float64, кроме вида - категориален
3) Пропусков нет нигде
4) Каждого вида по 50 штук, датасет сбалансирован
"""

df.to_csv(r"..\out\iris.csv", index = False)




