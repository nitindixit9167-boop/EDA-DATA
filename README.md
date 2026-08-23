# Restaurant Tips — Exploratory Data Analysis

Exploratory data analysis of 244 real restaurant bills, examining what factors
are associated with how much customers tip: bill size, party size, day of
week, time of day, and smoking status.

## Dataset

`tips` dataset (built into seaborn) — 244 rows, 7 columns:
`total_bill`, `tip`, `sex`, `smoker`, `day`, `time`, `size`.

## Tools

Python, Pandas, NumPy, Matplotlib, Seaborn

## Key findings

- **Bill size and tip amount are strongly correlated (r = 0.68)** — larger
  bills lead to larger absolute tips, as expected.
- **Tip *percentage* actually trends down slightly as the bill grows**
  (r = -0.34) — big spenders tip a smaller share of the total, not a bigger one.
- **Friday has the highest average tip percentage (~17%)**, Saturday the
  lowest (~15.3%).
- **Lunch tips are marginally more generous by percentage than dinner**
  (16.4% vs 15.9%), despite dinner bills being larger overall.
- **Smokers tip a slightly higher percentage on average** than non-smokers,
  though the spread (variance) is wider for smokers.
- **Average tip rises with party size up to a point**, then flattens — a two-
  top and a six-top don't scale tips linearly per head.

## Charts

| Chart | Description |
|---|---|
| `images/bill_vs_tip.png` | Scatter plot of tip vs. total bill, split by time of day and smoker status |
| `images/tip_pct_by_day.png` | Average tip % by day of the week |
| `images/tip_pct_smoker.png` | Tip % distribution: smokers vs. non-smokers |
| `images/correlation_heatmap.png` | Correlation matrix across numeric features |
| `images/tip_by_party_size.png` | Average tip amount by party size |

## How to run

```bash
pip install pandas numpy matplotlib seaborn
python analysis.py
```

This regenerates `data/tips.csv` and all charts in `images/`.

An equivalent step-by-step version is in
`notebooks/eda_tips_analysis.ipynb` for anyone who wants to explore the
data interactively.

## What I'd extend next

- Test whether the day-of-week difference in tip % is statistically
  significant (t-test / ANOVA) rather than just descriptive.
- Build a simple regression model to predict tip amount from bill, size,
  and day — natural follow-on to the `titanic-survival-prediction` project
  in my other repo.
