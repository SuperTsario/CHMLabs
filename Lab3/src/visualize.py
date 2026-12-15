import matplotlib.pyplot as plt
import plotly as pl
import numpy as np
import pandas as pd

# Загрузка
A = np.load(r"..\out\data\A.npy")
B = np.load(r"..\out\data\B.npy")
C = np.load(r"..\out\data\C.npy")
iris = pd.read_csv(r"..\out\iris.csv")

# Гистограммы синтетических данных
fig, axes = plt.subplots(1, 3, sharey=True)
edges = np.histogram_bin_edges(np.concatenate([A, B, C]), bins=20)
axes[0].hist(A, bins = edges)
axes[1].hist(B, bins = edges)
axes[2].hist(C, bins = edges)

axes[0].axvline(A.mean(), color="red", linestyle="--", label="mean")
axes[0].axvline(np.median(A), color="green", linestyle=":", label="median")

axes[1].axvline(B.mean(), color="red", linestyle="--", label="mean")
axes[1].axvline(np.median(B), color="green", linestyle=":", label="median")

axes[2].axvline(C.mean(), color="red", linestyle="--", label="mean")
axes[2].axvline(np.median(C), color="green", linestyle=":", label="median")

axes[0].set_ylabel("Число измерений")
fig.savefig(r'..\out\graphs\3.1.png', dpi=300, bbox_inches="tight")

# Настройка гистограммы
fig, axes = plt.subplots(1, 3)
edges5 = np.histogram_bin_edges(C, bins=5)
edges15 = np.histogram_bin_edges(C, bins=15)
edges40 = np.histogram_bin_edges(C, bins=40)

axes[0].hist(C, bins = edges5)
axes[1].hist(C, bins = edges15)
axes[2].hist(C, bins = edges40)

axes[0].set_ylabel("Число измерений")
axes[0].set_xlabel("5 интервалов")
axes[1].set_xlabel("15 интервалов")
axes[2].set_xlabel("40 интервалов")
fig.tight_layout()
fig.savefig(r'..\out\graphs\3.2.png', dpi=300, bbox_inches="tight")

# Столбчатая диаграмма
counts = iris["species"].value_counts()
fig, ax = plt.subplots(1, 1)
bars = ax.bar(counts.index, counts.to_numpy())
labels = [f"{v} ({v/len(iris):.0%})" for v in counts.to_numpy()]
ax.bar_label(bars, labels=labels, padding=3)
ax.set_ylabel("Количество растений")
ax.set_ylim(0, iris.shape[0])
ax.set_xlabel("Вид ириса")
fig.savefig(r'..\out\graphs\3.3.png', dpi=300, bbox_inches="tight")

# Ящик с усами
fig, ax = plt.subplots(1, 1)
length_dict = {name: group.to_numpy() for name, group in iris.groupby("species")["petal_length"]}
ax.boxplot(length_dict.values(), whis=1.5, medianprops=dict(linewidth=0))
ax.set_xticks(range(1, len(length_dict) + 1))
ax.set_xticklabels(list(length_dict.keys()))
for name, vals in length_dict.items():
    med = float(np.median(vals))
    ax.axhline(med, linestyle="--", color="red", linewidth=1, alpha=0.6)
    ax.text(
        1.01, med, f"{med:.2f}",
        transform=ax.get_yaxis_transform(),
        va="center", ha="left",
        color="red", clip_on=False,
    )
ax.set_xlabel("Вид ириса")
ax.set_ylabel("Длина лепестка")
fig.savefig(r'..\out\graphs\3.4.png', dpi=300, bbox_inches="tight")

# Связь двух признаков + проверка
cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
colors = {
    "setosa":     "red",
    "versicolor": "green",
    "virginica":  "blue",
}
for i in range(4):
    for j in range(4):
        fig, ax = plt.subplots(1, 1)
        for name, group in iris.groupby("species"):
            ax.scatter(
                group[cols[i]],
                group[cols[j]],
                color = colors[name],
                label = name,
                alpha = 0.7,
                linewidths=0.5
            )

        ax.set_xlabel(f"{cols[i]}, см")
        ax.set_ylabel(f"{cols[j]}, см")
        ax.legend(title="Виды")
        fig.savefig(rf"..\out\exp\3.{i}{j}.png", dpi=300, bbox_inches="tight")

# Корреляционная матрица
matrix = iris[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']].corr(method="pearson")
fig, ax = plt.subplots(1, 1)
ax.imshow(matrix, "coolwarm", vmin = -1, vmax = 1, origin="upper")
for i in range(matrix.shape[0]):
    for j in range(matrix.shape[1]):
        val = matrix.iloc[i, j]
        ax.text(
            j, i, f"{val:.2f}",
            ha="center", va="center",
            color="white" if abs(val) > 0.6 else "black",
            fontsize=11
        )
ax.set_xticks([0,1,2,3])
ax.set_xticklabels(['sepal_length', 'sepal_width', 'petal_length', 'petal_width'])
ax.set_yticks([0,1,2,3])
ax.set_yticklabels(['sepal_length', 'sepal_width', 'petal_length', 'petal_width'])
fig.savefig(r"..\out\graphs\3.6.png", dpi=300, bbox_inches="tight")

# Наибольший модуль корреляции - 0.96, между длиной и шириной лепестка, график уже построен в пункте 5

# Эмпирическая функция распределения
def emp_func(x, array):
    res = 0
    for k in array:
        res += (k <= x)
    return res/len(array)

# Пункт A
A = np.sort(A)
B = np.sort(B)
C = np.sort(C)

empA = [emp_func(x, A) for x in A]
empB = [emp_func(x, B) for x in B]
empC = [emp_func(x, C) for x in C]

fig, ax = plt.subplots(1, 1)

ax.step(A, empA, color = "red", label = "Выборка A")
ax.axvline(np.median(A), color = "red", linestyle = "--")

ax.step(B, empB, color = "green", label = "Выборка B")
ax.axvline(np.median(B), color = "green", linestyle = "--")

ax.step(C, empC, color = "blue", label = "Выборка C")
ax.axvline(np.median(C), color = "blue", linestyle = "--")

ax.axhline(0.5, color="black", linestyle=":")
ax.axhline(0.0, color="black", linestyle="--")
ax.axhline(1.0, color="black", linestyle="--")
ax.legend(loc="lower right", framealpha=1.0)
ax.set_xlabel("Значение элемента")
ax.set_ylabel("Накопленная доля")
fig.savefig(r"..\out\graphs\3.8A.png", dpi=300, bbox_inches="tight")

# Пункт B
fig, ax = plt.subplots(1, 1)
colors = ['red', 'green', 'blue']
i = 0
for spec, values in iris.groupby("species")["petal_length"]:
    values = np.sort(values)
    empVal = [emp_func(x, values) for x in values]
    ax.step(values, empVal, color = colors[i], label = f"Вид {spec}")
    ax.axvline(np.median(values), color = colors[i], linestyle = "--")
    i+=1

ax.axhline(0.5, color="black", linestyle=":")
ax.axhline(0.0, color="black", linestyle="--")
ax.axhline(1.0, color="black", linestyle="--")
ax.legend(loc="lower right", framealpha=1.0)
ax.set_xlabel("Длина лепестка")
ax.set_ylabel("Накопленная доля")
fig.savefig(r"..\out\graphs\3.8B.png", dpi=300, bbox_inches="tight")

# Пункт C
persentages = {spec: (sum((x <= 4.0) for x in vals) / len(vals)) for spec, vals in iris.groupby("species")["petal_length"]}
print(persentages)