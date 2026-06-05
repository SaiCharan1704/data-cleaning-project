"""
Data Cleaning & Visualization Project
======================================
Dataset  : Sales Data (sample)
Libraries: Pandas, Matplotlib, Seaborn
Author   : [Your Name]
Due Date : 08 Jun 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")

# ── Output folder ──────────────────────────────────────────────────────────────
os.makedirs("outputs", exist_ok=True)

# ══════════════════════════════════════════════════════════════════════════════
# 1. LOAD DATA
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("  DATA CLEANING & VISUALIZATION PROJECT")
print("=" * 60)

df = pd.read_csv("sales_data_raw.csv")
print(f"\n[1] Raw data loaded  →  {df.shape[0]} rows × {df.shape[1]} columns")
print(df.head())

# ══════════════════════════════════════════════════════════════════════════════
# 2. INITIAL INSPECTION
# ══════════════════════════════════════════════════════════════════════════════
print("\n[2] Dataset info:")
print(df.info())

print("\n[2] Missing values per column:")
print(df.isnull().sum())

print("\n[2] Descriptive statistics:")
print(df.describe())

# ══════════════════════════════════════════════════════════════════════════════
# 3. DATA CLEANING
# ══════════════════════════════════════════════════════════════════════════════
print("\n[3] Starting data cleaning …")

df_clean = df.copy()

# ── 3a. Duplicates ─────────────────────────────────────────────────────────
dupes = df_clean.duplicated().sum()
print(f"    Duplicates found: {dupes}")
df_clean.drop_duplicates(inplace=True)
print(f"    After removing duplicates: {df_clean.shape[0]} rows")

# ── 3b. Missing values ─────────────────────────────────────────────────────
print(f"\n    Missing values before cleaning:\n{df_clean.isnull().sum()}")

# Fill missing Customer with 'Unknown'
df_clean["Customer"].fillna("Unknown", inplace=True)

# Fill missing Product with mode
df_clean["Product"].fillna(df_clean["Product"].mode()[0], inplace=True)

# Fill missing Rating with median
df_clean["Rating"].fillna(df_clean["Rating"].median(), inplace=True)

print(f"\n    Missing values after cleaning:\n{df_clean.isnull().sum()}")

# ── 3c. Outliers (IQR method on TotalAmount) ───────────────────────────────
Q1 = df_clean["TotalAmount"].quantile(0.25)
Q3 = df_clean["TotalAmount"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df_clean[(df_clean["TotalAmount"] < lower) | (df_clean["TotalAmount"] > upper)]
print(f"\n    Outliers in TotalAmount (IQR method): {len(outliers)} row(s)")
print(outliers[["OrderID", "Customer", "Product", "TotalAmount"]])

df_clean = df_clean[
    (df_clean["TotalAmount"] >= lower) & (df_clean["TotalAmount"] <= upper)
]
print(f"    After removing outliers: {df_clean.shape[0]} rows")

# ── 3d. Data types ─────────────────────────────────────────────────────────
df_clean["Date"] = pd.to_datetime(df_clean["Date"])
df_clean["Month"] = df_clean["Date"].dt.to_period("M").astype(str)
df_clean["MonthName"] = df_clean["Date"].dt.strftime("%b %Y")

print(f"\n[3] Cleaning complete  →  {df_clean.shape[0]} rows × {df_clean.shape[1]} columns")

# ── Save cleaned data ──────────────────────────────────────────────────────
df_clean.to_csv("outputs/sales_data_cleaned.csv", index=False)
print("    Cleaned data saved → outputs/sales_data_cleaned.csv")

# ══════════════════════════════════════════════════════════════════════════════
# 4. EXPLORATORY DATA ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
print("\n[4] Running EDA …")

# Aggregations
monthly_revenue = df_clean.groupby("Month")["TotalAmount"].sum().reset_index()
monthly_revenue.columns = ["Month", "Revenue"]
monthly_revenue = monthly_revenue.sort_values("Month")

category_sales = df_clean.groupby("Category")["TotalAmount"].sum().reset_index()
product_sales = (
    df_clean.groupby("Product")["TotalAmount"]
    .sum()
    .reset_index()
    .sort_values("TotalAmount", ascending=False)
)
region_sales = df_clean.groupby("Region")["TotalAmount"].sum().reset_index()
avg_rating = df_clean.groupby("Product")["Rating"].mean().reset_index().sort_values(
    "Rating", ascending=False
)

print(f"    Monthly revenue summary:\n{monthly_revenue}")
print(f"\n    Top products by revenue:\n{product_sales}")

# ══════════════════════════════════════════════════════════════════════════════
# 5. VISUALISATIONS
# ══════════════════════════════════════════════════════════════════════════════
print("\n[5] Generating visualisations …")

PALETTE = "Set2"
sns.set_theme(style="whitegrid", palette=PALETTE)

# ── Fig 1 : Dashboard (4-panel) ────────────────────────────────────────────
fig = plt.figure(figsize=(18, 12))
fig.suptitle("Sales Data — Analytical Dashboard", fontsize=20, fontweight="bold", y=0.98)
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.35)

# Panel A – Monthly Revenue Trend
ax1 = fig.add_subplot(gs[0, 0])
colors_line = sns.color_palette(PALETTE, len(monthly_revenue))
ax1.bar(monthly_revenue["Month"], monthly_revenue["Revenue"],
        color=sns.color_palette(PALETTE, len(monthly_revenue)), edgecolor="white")
ax1.plot(monthly_revenue["Month"], monthly_revenue["Revenue"],
         marker="o", color="#333333", linewidth=2, zorder=5)
ax1.set_title("Monthly Revenue Trend", fontweight="bold")
ax1.set_xlabel("Month")
ax1.set_ylabel("Total Revenue ($)")
ax1.tick_params(axis="x", rotation=45)
for bar, val in zip(ax1.patches, monthly_revenue["Revenue"]):
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20,
             f"${val:,.0f}", ha="center", va="bottom", fontsize=8)

# Panel B – Revenue by Product
ax2 = fig.add_subplot(gs[0, 1])
bars = ax2.barh(product_sales["Product"], product_sales["TotalAmount"],
                color=sns.color_palette(PALETTE, len(product_sales)))
ax2.set_title("Revenue by Product", fontweight="bold")
ax2.set_xlabel("Total Revenue ($)")
ax2.invert_yaxis()
for bar in bars:
    ax2.text(bar.get_width() + 20, bar.get_y() + bar.get_height() / 2,
             f"${bar.get_width():,.0f}", va="center", fontsize=8)

# Panel C – Sales Distribution by Region (Pie)
ax3 = fig.add_subplot(gs[1, 0])
wedge_colors = sns.color_palette(PALETTE, len(region_sales))
wedges, texts, autotexts = ax3.pie(
    region_sales["TotalAmount"], labels=region_sales["Region"],
    autopct="%1.1f%%", colors=wedge_colors, startangle=140,
    wedgeprops=dict(edgecolor="white", linewidth=2)
)
for at in autotexts:
    at.set_fontsize(9)
ax3.set_title("Revenue by Region", fontweight="bold")

# Panel D – Avg Rating by Product
ax4 = fig.add_subplot(gs[1, 1])
bar_colors = sns.color_palette(PALETTE, len(avg_rating))
ax4.bar(avg_rating["Product"], avg_rating["Rating"],
        color=bar_colors, edgecolor="white")
ax4.axhline(y=avg_rating["Rating"].mean(), color="red",
            linestyle="--", linewidth=1.5, label=f'Mean: {avg_rating["Rating"].mean():.2f}')
ax4.set_title("Avg Customer Rating by Product", fontweight="bold")
ax4.set_xlabel("Product")
ax4.set_ylabel("Average Rating (1–5)")
ax4.tick_params(axis="x", rotation=30)
ax4.legend(fontsize=9)
ax4.set_ylim(0, 5.5)

plt.savefig("outputs/dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved → outputs/dashboard.png")

# ── Fig 2 : Correlation Heatmap ───────────────────────────────────────────
fig2, ax = plt.subplots(figsize=(8, 6))
numeric_cols = df_clean[["Quantity", "UnitPrice", "TotalAmount", "Rating"]]
corr = numeric_cols.corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            mask=mask, ax=ax, linewidths=0.5,
            cbar_kws={"shrink": 0.8})
ax.set_title("Correlation Heatmap — Numeric Features", fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig("outputs/correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved → outputs/correlation_heatmap.png")

# ── Fig 3 : Boxplot – TotalAmount by Category ────────────────────────────
fig3, ax = plt.subplots(figsize=(8, 5))
sns.boxplot(data=df_clean, x="Category", y="TotalAmount",
            palette=PALETTE, ax=ax, width=0.5)
sns.stripplot(data=df_clean, x="Category", y="TotalAmount",
              color="black", alpha=0.4, size=4, ax=ax)
ax.set_title("TotalAmount Distribution by Category", fontweight="bold")
ax.set_ylabel("Total Amount ($)")
plt.tight_layout()
plt.savefig("outputs/boxplot_category.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved → outputs/boxplot_category.png")

# ── Fig 4 : Rating Distribution (Histogram + KDE) ────────────────────────
fig4, ax = plt.subplots(figsize=(8, 5))
sns.histplot(df_clean["Rating"], bins=10, kde=True, color="#4C72B0", ax=ax)
ax.axvline(df_clean["Rating"].mean(), color="red", linestyle="--",
           label=f'Mean: {df_clean["Rating"].mean():.2f}')
ax.axvline(df_clean["Rating"].median(), color="green", linestyle="--",
           label=f'Median: {df_clean["Rating"].median():.2f}')
ax.set_title("Customer Rating Distribution", fontweight="bold")
ax.set_xlabel("Rating")
ax.legend()
plt.tight_layout()
plt.savefig("outputs/rating_distribution.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved → outputs/rating_distribution.png")

# ══════════════════════════════════════════════════════════════════════════════
# 6. SUMMARY REPORT
# ══════════════════════════════════════════════════════════════════════════════
total_revenue = df_clean["TotalAmount"].sum()
top_product = product_sales.iloc[0]["Product"]
best_region = region_sales.sort_values("TotalAmount", ascending=False).iloc[0]["Region"]
avg_rating_overall = df_clean["Rating"].mean()

summary = f"""
DATA CLEANING & VISUALIZATION — SUMMARY REPORT
================================================
Raw Rows            : {df.shape[0]}
Duplicates Removed  : {dupes}
Outliers Removed    : {len(outliers)}
Clean Rows          : {df_clean.shape[0]}

KEY INSIGHTS
------------
Total Revenue       : ${total_revenue:,.2f}
Top-Selling Product : {top_product}  (${product_sales.iloc[0]['TotalAmount']:,.2f})
Best Region         : {best_region}  (${region_sales.sort_values('TotalAmount', ascending=False).iloc[0]['TotalAmount']:,.2f})
Avg Customer Rating : {avg_rating_overall:.2f} / 5.0

OUTPUTS GENERATED
-----------------
outputs/sales_data_cleaned.csv
outputs/dashboard.png
outputs/correlation_heatmap.png
outputs/boxplot_category.png
outputs/rating_distribution.png
"""

print(summary)
with open("outputs/summary_report.txt", "w") as f:
    f.write(summary)
print("    Saved → outputs/summary_report.txt")
print("\n✅  All done! Check the 'outputs/' folder for results.")
