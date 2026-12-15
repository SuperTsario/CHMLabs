import numpy as np
import pandas as pd

A = np.load(r"..\out\A.npy")
B = np.load(r"..\out\B.npy")
C = np.load(r"..\out\C.npy")
iris = pd.read_csv(r"..\out\iris.csv")

# Соберем сводную таблицу
def data_info(data):
    array = np.asarray(data, dtype = float)
    q25, q75 = np.percentile(array, [25, 75])
    info = {
        "size": array.size,
        "min": array.min(),
        "max": array.max(),
        "average": array.mean(),
        "median": np.median(array),
        "std": array.std(ddof=0.0),
        "Q25": q25,
        "Q75": q75,
        "R": array.max() - array.min(),
        "IQR": q75 - q25,
    }
    return info

sets = {"A": A, "B": B, "C": C,
        "sepal_length": iris["sepal_length"], 
        "sepal_width": iris["sepal_width"], 
        "petal_length": iris["petal_length"], 
        "petal_width": iris["petal_width"]}

df = pd.DataFrame({ds: data_info(sets[ds]) for ds in sets}).T
df.index.name = "sample"
df.to_csv(r"..\out\tables.csv", index=True, float_format="%.3f")

# Для petal_length
groupped = iris.groupby("species")["petal_length"]
info = {"average": groupped.mean(), "median": groupped.median(), "std": groupped.std(ddof = 0.0), "size": groupped.size()}
petal_df = pd.DataFrame(info).reset_index()
petal_df.to_csv(r"..\out\petal.csv", index=False, float_format="%.3f")

# Для выборки A
A = np.sort(A)
print(A[:5])
print(A[-5:])


