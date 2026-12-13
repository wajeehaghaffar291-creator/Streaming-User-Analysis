"""Streaming service user behaviour analysis.

Loads the dataset, audits data quality, compares watch hours across groups,
and saves three charts to the charts/ folder.
Run from the repo root:  python analysis.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

DATA = Path("data/streaming_service_data.csv")
CHARTS = Path("charts")
CHARTS.mkdir(exist_ok=True)

df = pd.read_csv(DATA)

# ---- 1. Data quality audit ----
print("Shape:", df.shape)
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print(df.describe().T.round(2))

# ---- 2. Group comparisons ----
print("\nMean watch hours by genre:")
print(df.groupby("Favorite_Genre")["Watch_Hours"].mean().round(1).sort_values(ascending=False))
print("\nMean watch hours by price tier:")
print(df.groupby("Monthly_Price")["Watch_Hours"].mean().round(1))
print("\nMean watch hours by viewing time:")
print(df.groupby("Primary_Watch_Time")["Watch_Hours"].mean().round(1))

# ---- 3. Charts ----
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(df["Watch_Hours"], bins=20, color="#3b6ea5", edgecolor="white")
ax.axvline(df["Watch_Hours"].mean(), color="#c0392b", ls="--",
           label=f"Mean = {df['Watch_Hours'].mean():.0f} h")
ax.set(title="Distribution of Watch Hours per User", xlabel="Watch hours", ylabel="Users")
ax.legend()
fig.tight_layout()
fig.savefig(CHARTS / "1_watch_hours_hist.png", dpi=150)
plt.close(fig)

genre = df.groupby("Favorite_Genre")["Watch_Hours"].mean().sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(genre.index, genre.values, color="#3b6ea5")
ax.set(title="Average Watch Hours by Favourite Genre", xlabel="Mean watch hours")
fig.tight_layout()
fig.savefig(CHARTS / "2_genre_bar.png", dpi=150)
plt.close(fig)

corr = df.select_dtypes("number").drop(columns="User_ID").corr()
fig, ax = plt.subplots(figsize=(8, 6.5))
sns.heatmap(corr, cmap="coolwarm", vmin=-1, vmax=1, annot=True, fmt=".2f",
            annot_kws={"size": 7}, ax=ax)
ax.set_title("Correlation Heatmap (numeric features)")
fig.tight_layout()
fig.savefig(CHARTS / "3_corr_heatmap.png", dpi=150)
plt.close(fig)

# ---- 4. Strongest correlation pair ----
pairs = corr.where(np.triu(np.ones(corr.shape), 1).astype(bool)).stack()
top = pairs.abs().sort_values(ascending=False).head(1)
print("\nStrongest correlation:", top.index[0], round(pairs[top.index[0]], 2))
