import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(67)
iris = pd.read_csv(r"..\out\data\iris.csv")
for name, group in iris.groupby("species")["petal_length"]:
    break
init_mean = np.mean(group)
init_median = np.median(group)
means = []
medians = []
for i in range(1000):
    q = [group[rng.integers(0, len(group))] for _ in range(len(group))]
    means.append(np.mean(q))
    medians.append(np.median(q))

fig, axes = plt.subplots(1,2,sharey=True)
axes[0].hist(means, 30)
axes[0].axvline(init_mean, color="red", linestyle="--", label="исходное среднее")
axes[1].hist(medians, 30)
axes[1].axvline(init_median, color="red", linestyle="--", label="исходная медиана")
axes[0].set_title("Распределение среднего")
axes[1].set_title("Распределение медианы")
axes[0].set_xlabel("Значение среднего")
axes[1].set_xlabel("Значение медианы")
axes[0].set_ylabel("Число бутстреп-выборок")

axes[0].annotate(
    f"{init_mean:.2f}",
    xy=(init_mean, 0.5),
    xycoords=("data", "axes fraction"),
    xytext=(5, 0),
    textcoords="offset points",
    ha="left", va="center",
    rotation=90,
    color="red", fontsize=10,
    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8),
)

axes[1].annotate(
    f"{init_median:.2f}",
    xy=(init_median, 0.5),                   
    xycoords=("data", "axes fraction"),
    xytext=(5, 0),                 
    textcoords="offset points",
    ha="left", va="center",
    rotation=90,
    color="red", fontsize=10,
    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8),
)

fig.tight_layout()
fig.savefig(r'..\out\graphs\5.png', dpi=300, bbox_inches="tight")