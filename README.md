# Streaming Service User Behaviour Analysis

Exploratory data analysis of a 1,000-user streaming service dataset using Python, Pandas, NumPy, Matplotlib and Seaborn.

## Dataset
`data/streaming_service_data.csv` — 1,000 users, 23 columns (watch hours, favourite genre, price tier, devices, country, payment method, ratings, loyalty points and more).
The data appears to be synthetic: values are evenly spread and every user is marked `Active`. Treat the results as a practice exercise, not real business findings.

## What I did
- **Data audit:** checked types, missing values (none) and duplicate rows (none).
- **Summary statistics:** profiled every numeric column.
- **Group comparisons:** used `groupby` to compare average watch hours across 7 genres, 3 price tiers and 4 viewing time slots.
- **Visualisation:** histogram, bar chart and correlation heatmap.

## Key findings
- Average watch time is about **255 hours** per user.
- Genre averages are close together: Comedy is highest (263 h) and Action lowest (243 h).
- All numeric correlations are weak (strongest: |r| = 0.06), so no feature clearly predicts another.
- Every user is `Active`, so the file cannot support churn analysis.

## Charts
![Watch hours distribution](charts/1_watch_hours_hist.png)
![Watch hours by genre](charts/2_genre_bar.png)
![Correlation heatmap](charts/3_corr_heatmap.png)

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```
Charts are saved to the `charts/` folder.

## Next steps
- Apply the same workflow to a dataset with a clear target and fit a Scikit-Learn model.

## Tools
Python · Pandas · NumPy · Matplotlib · Seaborn
