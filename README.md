# Streaming Service User Analysis

Does watch time differ across user groups in a 1,000-user streaming dataset?

## Method
- Data quality audit (missing values, duplicates)
- Group comparisons with pandas
- Welch's ANOVA (significance level 0.05) and Levene's test
- Correlation of numeric features with watch hours

## Results

| Factor | Groups | Welch F | p-value |
|---|---|---|---|
| Favourite genre | 7 | 0.3555 | 0.9066 |
| Country | 7 | 1.9980 | 0.0647 |
| Viewing time | 4 | 1.7342 | 0.1589 |
| Age group | 5 | 1.6412 | 0.1626 |
| Monthly price | 3 | 0.1161 | 0.8904 |

No significant differences in mean watch hours were found. All numeric
features (excluding User_ID) had correlations with watch hours below 0.1
in absolute value.

## Files
- `analysis.py`: full analysis and charts
- `anova.ipynb`: statistical tests

## Run
    pip install -r requirements.txt
    python analysis.py
