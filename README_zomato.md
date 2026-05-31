# 🍽️ Zomato Restaurant Data Analysis — Bengaluru

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-EDA-green)
![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-orange)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 📌 Project Overview

End-to-end data cleaning and exploratory data analysis on a Bengaluru restaurant dataset with **50,000+ records**. The project answers key business questions about restaurant ratings, pricing, popular cuisines, top delivery channels, and location-based restaurant density.

---

## 📁 Files

| File | Description |
|---|---|
| `Zomato_pro.py` | Data cleaning script — handles missing values, duplicates, data types, feature engineering |
| `EDA_Analysis.py` | EDA script — generates 8 visualisations and KPI summary |
| `zomato.xlsx` | Raw dataset (not included — available on Kaggle) |
| `zomato_cleaned.csv` | Output of cleaning script (auto-generated) |

---

## 🔧 Tools & Libraries

`Python` · `Pandas` · `NumPy` · `Matplotlib` · `Seaborn`

---

## 🚀 How to Run

```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn openpyxl

# Step 1: Clean the data
python Zomato_pro.py

# Step 2: Run EDA (requires zomato_cleaned.csv from Step 1)
python EDA_Analysis.py
```

---

## 🔍 What the Scripts Do

### `Zomato_pro.py` — Data Cleaning
- Loads relevant columns only (memory-efficient)
- Removes duplicates and null rows on key fields
- Fixes `rate` column — strips `/5`, handles NEW/- values, imputes median
- Fixes `cost_for_two` — removes commas, converts to numeric
- Standardises text columns (Title Case)
- Filters out corrupted Boolean rows
- **Engineers `cost_category` feature**: Budget / Moderate / Premium / Luxury
- Saves clean output as `zomato_cleaned.csv`

### `EDA_Analysis.py` — Analysis & Visualisation
- Distribution of restaurant ratings (histogram + KDE)
- Distribution of cost for two (histogram + KDE)
- Top 10 locations by restaurant count (bar chart)
- Online order availability analysis
- Rating comparison: online vs offline restaurants
- Top 10 most popular cuisines in Bengaluru (bar chart)
- Top restaurant chains by outlet count (bar chart)
- KPI summary printed to console

---

## 💡 Key Business Insights

1. Most restaurants are rated between **3.5 and 4.2** — a clear quality benchmark for new entrants
2. **North Indian and Chinese cuisines** dominate — over-served market; niche cuisines have opportunity
3. Restaurants **with online ordering** have higher average ratings — adoption drives satisfaction
4. **Koramangala, BTM, and Indiranagar** have the highest restaurant density — prime real estate for F&B
5. Budget and Moderate price segments dominate — **premium dining is underserved**

---

## 📊 KPI Summary (Sample Output)

```
Total Restaurants       : 51,717
Average Rating          : 3.72
Median Cost for Two     : ₹300
% with Online Delivery  : 57.8%
% with Table Booking    : 12.4%
```

---

## 👩‍💻 Author

**Navya Sri Murari** | navyasrimurari8@gmail.com | Hyderabad, India
🔗 [Tableau Public](https://public.tableau.com/app/profile/navya.murari/vizzes)
