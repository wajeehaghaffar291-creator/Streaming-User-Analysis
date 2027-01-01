# Streaming Service User Analysis

Does watch time differ across user groups in a 1,000-user streaming dataset?

## Tools & Technologies
- Python
- pandas and NumPy for data cleaning and aggregation
- Matplotlib and Seaborn for charts
- SciPy for Welch's ANOVA and Levene's test
- Jupyter Notebook
- Git and GitHub

## Method
- Data quality audit (missing values, duplicates)
- Group comparisons with pandas
- Welch's ANOVA (significance level 0.05) and Levene's test
- Correlation of numeric features with watch hours

## Exploratory analysis
- Audited data types, missing values and duplicates
- Comedy had the highest average watch time per user (263 h), though Welch's ANOVA found no significant
  difference between genres (p = 0.9066)
- Germany led countries (288 h per user)
- Morning viewers watched most (272 h, against 246 h for late night)
- Averages by price plan were similar (252-257 h)
- Also compared age groups, movies against series, and new users per quarter

These are differences in sample averages. The tests below show that the gaps
by genre, country, viewing time, age group and price are not significant.

## Charts
The script saves these to `charts/`:

![Watch hours distribution](charts/1_watch_hours_hist.png)
![Average hours by genre](charts/2_genre_avg_hours.png)
![Total hours by country](charts/3_country_total_hours.png)
![Average hours by viewing time](charts/4_watch_time_avg_hours.png)
![Correlation heatmap](charts/5_corr_heatmap.png)

## Statistical tests

| Factor | Groups | Welch F | p-value |
|---|---|---|---|
| Favourite genre | 7 | 0.3555 | 0.9066 |
| Country | 7 | 1.9980 | 0.0647 |
| Viewing time | 4 | 1.7342 | 0.1589 |
| Age group | 5 | 1.6412 | 0.1626 |
| Monthly price | 3 | 0.1161 | 0.8904 |

No significant differences in mean watch hours were found. All eight numeric
features tested (excluding `User_ID` and `Watch_Hours` itself) showed very weak
Pearson correlations with watch hours (|r| < 0.1).

Levene's test indicated unequal variances across favourite genres (p = 0.0359),
so Welch's ANOVA, which does not assume equal variances, was used.

## Files
- `analysis.py`: full analysis and charts
- `anova.ipynb`: statistical tests

## Run
    pip install -r requirements.txt
    python analysis.py
