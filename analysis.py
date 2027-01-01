"""Streaming service user behaviour analysis.

Audits the data, compares watch hours across genres, countries,
viewing times, age groups and price plans, performs statistical
hypothesis testing, and saves charts to the charts/ folder.

Run from the repo root: python analysis.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

DATA = Path("data/streaming_service_data.csv")
CHARTS = Path("charts")
CHARTS.mkdir(exist_ok=True)
BLUE = "#3b6ea5"

df = pd.read_csv(DATA, parse_dates=["Join_Date", "Last_Login"])

# ---- 1. Data quality audit ----
print("Shape:", df.shape)
print("Data types:\n", df.dtypes)
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("Membership status:", df["Membership_Status"].value_counts().to_dict())
print(f"Mean watch hours per user: {df['Watch_Hours'].mean():.1f}")

# ---- 2. Genre ----
genre = df.groupby("Favorite_Genre")["Watch_Hours"].agg(users="size", total="sum", average="mean")
print("\nBy favourite genre:\n", genre.sort_values("total", ascending=False).round(1))

# ---- 3. Country ----
country = df.groupby("Country")["Watch_Hours"].agg(users="size", total="sum", average="mean")
print("\nBy country:\n", country.sort_values("total", ascending=False).round(1))

# ---- 4. Viewing time, age group, price plan ----
for col in ["Primary_Watch_Time", "Age_Group", "Monthly_Price"]:
    print(f"\nAverage watch hours by {col}:\n",
          df.groupby(col)["Watch_Hours"].mean().sort_values(ascending=False).round(1))

# ---- 5. Movies vs series ----
print("\nTotal movies watched:", int(df["Total_Movies_Watched"].sum()),
      "| total series watched:", int(df["Total_Series_Watched"].sum()))
print("Share of users who watched more movies than series:",
      round((df["Total_Movies_Watched"] > df["Total_Series_Watched"]).mean(), 3))

# ---- 6. New users per quarter ----
signups = df.groupby(df["Join_Date"].dt.to_period("Q")).size()
print("\nNew users per quarter:\n", signups)

# ---- 7. Statistical Analysis: Welch's ANOVA and Levene's Test ----

print("\nStatistical Hypothesis Testing")

factors = [
    "Favorite_Genre",
    "Country",
    "Primary_Watch_Time",
    "Age_Group",
    "Monthly_Price"
]

alpha = 0.05
rows = []

for col in factors:
    clean = df[[col, "Watch_Hours"]].dropna()

    groups = [
        g["Watch_Hours"].to_numpy()
        for _, g in clean.groupby(col)
        if len(g) >= 2
    ]

    if len(groups) < 2:
        print(f"Skipping {col}: insufficient groups")
        continue

    res = stats.f_oneway(*groups, equal_var=False)
    lev_stat, lev_p = stats.levene(*groups)

    rows.append({
        "Factor": col,
        "Groups": len(groups),
        "F_statistic": round(res.statistic, 4),
        "P_value": round(res.pvalue, 4),
        "Significant": res.pvalue < alpha,
        "Levene_P": round(lev_p, 4)
    })

results = pd.DataFrame(rows)

print(results.to_string(index=False))

# ---- Charts ----
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(df["Watch_Hours"], bins=20, color=BLUE, edgecolor="white")
ax.axvline(df["Watch_Hours"].mean(), color="#c0392b", ls="--",
           label=f"Mean = {df['Watch_Hours'].mean():.0f} h")
ax.set(title="Distribution of Watch Hours per User", xlabel="Watch hours", ylabel="Users")
ax.legend()
fig.tight_layout(); fig.savefig(CHARTS / "1_watch_hours_hist.png", dpi=150); plt.close(fig)

g = genre["average"].sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(g.index, g.values, color=BLUE)
ax.set(title="Average Watch Hours per User by Favourite Genre", xlabel="Mean watch hours")
fig.tight_layout(); fig.savefig(CHARTS / "2_genre_avg_hours.png", dpi=150); plt.close(fig)

c = country["total"].sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(c.index, c.values, color=BLUE)
ax.set(title="Total Watch Hours by Country", xlabel="Total watch hours")
fig.tight_layout(); fig.savefig(CHARTS / "3_country_total_hours.png", dpi=150); plt.close(fig)

t = df.groupby("Primary_Watch_Time")["Watch_Hours"].mean().sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(t.index, t.values, color=BLUE)
ax.set(title="Average Watch Hours by Preferred Viewing Time", xlabel="Mean watch hours")
fig.tight_layout(); fig.savefig(CHARTS / "4_watch_time_avg_hours.png", dpi=150); plt.close(fig)

corr = df.select_dtypes("number").drop(columns="User_ID").corr()
fig, ax = plt.subplots(figsize=(8, 6.5))
sns.heatmap(corr, cmap="coolwarm", vmin=-1, vmax=1, annot=True, fmt=".2f",
            annot_kws={"size": 7}, ax=ax)
ax.set_title("Correlation Heatmap (numeric features)")
fig.tight_layout(); fig.savefig(CHARTS / "5_corr_heatmap.png", dpi=150); plt.close(fig)

pairs = corr.where(np.triu(np.ones(corr.shape), 1).astype(bool)).stack()
top = pairs.abs().sort_values(ascending=False).index[0]
print("\nStrongest correlation:", top, round(pairs[top], 2))

# ---- 8. Correlation Analysis with Watch Hours ----

print("\nCorrelation Analysis with Watch Hours")

correlations = corr["Watch_Hours"].drop(
    ["Watch_Hours"], errors="ignore"
)

print(correlations)

print("\nAll absolute correlations below 0.1:",
      (correlations.abs() < 0.1).all())
