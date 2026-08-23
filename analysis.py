"""
Restaurant Tips - Exploratory Data Analysis
--------------------------------------------
Explores factors that influence how much customers tip at a restaurant:
party size, bill amount, day of week, time of day, and smoker status.

Dataset: seaborn's built-in 'tips' dataset (244 real restaurant bills).

Run:
    python analysis.py

Outputs:
    images/*.png  -> saved charts
    Console        -> key summary statistics
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# ---------------------------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------------------------
df = sns.load_dataset("tips")
df.to_csv("data/tips.csv", index=False)

print("Dataset shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nColumn info:")
print(df.info())

# ---------------------------------------------------------------------------
# 2. Feature engineering
# ---------------------------------------------------------------------------
df["tip_pct"] = (df["tip"] / df["total_bill"]) * 100

# ---------------------------------------------------------------------------
# 3. Summary statistics
# ---------------------------------------------------------------------------
print("\n--- Summary statistics ---")
print(df[["total_bill", "tip", "tip_pct", "size"]].describe().round(2))

print("\nAverage tip % by day:")
print(df.groupby("day", observed=True)["tip_pct"].mean().round(2).sort_values(ascending=False))

print("\nAverage tip % by time:")
print(df.groupby("time", observed=True)["tip_pct"].mean().round(2))

print("\nAverage tip % smoker vs non-smoker:")
print(df.groupby("smoker", observed=True)["tip_pct"].mean().round(2))

corr = df[["total_bill", "tip", "size", "tip_pct"]].corr()
print("\nCorrelation matrix:\n", corr.round(2))

# ---------------------------------------------------------------------------
# 4. Visualizations
# ---------------------------------------------------------------------------

# 4a. Total bill vs tip, colored by time of day
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="total_bill", y="tip", hue="time", style="smoker", s=70)
plt.title("Tip Amount vs Total Bill")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.tight_layout()
plt.savefig("images/bill_vs_tip.png", dpi=150)
plt.close()

# 4b. Average tip % by day of week
plt.figure(figsize=(7, 5))
order = ["Thur", "Fri", "Sat", "Sun"]
sns.barplot(data=df, x="day", y="tip_pct", order=order, estimator="mean",
            errorbar=None, palette="viridis")
plt.title("Average Tip Percentage by Day")
plt.xlabel("Day")
plt.ylabel("Tip (%)")
plt.tight_layout()
plt.savefig("images/tip_pct_by_day.png", dpi=150)
plt.close()

# 4c. Tip % distribution: smoker vs non-smoker
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="smoker", y="tip_pct", palette="Set2")
plt.title("Tip Percentage: Smoker vs Non-Smoker")
plt.xlabel("Smoker")
plt.ylabel("Tip (%)")
plt.tight_layout()
plt.savefig("images/tip_pct_smoker.png", dpi=150)
plt.close()

# 4d. Correlation heatmap
plt.figure(figsize=(6, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation Between Numeric Features")
plt.tight_layout()
plt.savefig("images/correlation_heatmap.png", dpi=150)
plt.close()

# 4e. Party size vs tip
plt.figure(figsize=(7, 5))
sns.barplot(data=df, x="size", y="tip", estimator="mean", errorbar=None, palette="mako")
plt.title("Average Tip by Party Size")
plt.xlabel("Party Size")
plt.ylabel("Average Tip ($)")
plt.tight_layout()
plt.savefig("images/tip_by_party_size.png", dpi=150)
plt.close()

print("\nAll charts saved to images/. Analysis complete.")
