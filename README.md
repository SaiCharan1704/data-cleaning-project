# 📊 Data Cleaning & Visualization Project

> **Due Date:** 08 Jun 2026 &nbsp;|&nbsp; **Status:** ✅ Complete

A complete data preprocessing and visual analytics workflow on a retail sales dataset using Python, Pandas, Matplotlib, and Seaborn.

---

## 📁 Project Structure

```
data-cleaning-project/
│
├── sales_data_raw.csv          # Raw dataset (with missing values, duplicates, outliers)
├── analysis.py                 # Main script — cleaning + EDA + visualisations
├── requirements.txt            # Python dependencies
│
└── outputs/
    ├── sales_data_cleaned.csv  # Cleaned & processed dataset
    ├── dashboard.png           # 4-panel analytical dashboard
    ├── correlation_heatmap.png # Feature correlation heatmap
    ├── boxplot_category.png    # Revenue distribution by category
    ├── rating_distribution.png # Customer rating histogram + KDE
    └── summary_report.txt      # Auto-generated text summary
```

---

## 🔧 Key Features

### 1. Data Cleaning
| Issue | Action |
|---|---|
| **Duplicate rows** | Detected & removed using `drop_duplicates()` |
| **Missing values** | Customer → `"Unknown"`, Product → mode, Rating → median |
| **Outliers** | Detected via IQR method, removed extreme `TotalAmount` values |
| **Data types** | Parsed `Date` as datetime; extracted `Month` / `MonthName` columns |

### 2. Exploratory Data Analysis (EDA)
- Monthly revenue trend
- Top products & categories by revenue
- Regional sales breakdown
- Customer rating distribution

### 3. Visualisations
| Chart | File |
|---|---|
| 4-Panel Dashboard | `outputs/dashboard.png` |
| Correlation Heatmap | `outputs/correlation_heatmap.png` |
| Box Plot by Category | `outputs/boxplot_category.png` |
| Rating Distribution | `outputs/rating_distribution.png` |

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/data-cleaning-project.git
cd data-cleaning-project

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the analysis
python analysis.py
```

All outputs will be saved in the `outputs/` folder.

---

## 📸 Sample Output

> Run `python analysis.py` to generate the full dashboard and charts.

---

## 🛠 Tech Stack

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-orange)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12%2B-4C72B0)

---

## 📝 Expected Outcome

Learn and demonstrate:
- **Data preprocessing** — handling real-world data issues
- **Visualization** — turning raw numbers into insights
- **Storytelling with data** — summarizing findings clearly

---

*Project submitted for Data Cleaning & Visualization Assignment.*
