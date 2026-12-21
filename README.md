[README.md](https://github.com/user-attachments/files/36639039/README.md)
# Streaming Service User Behaviour Analysis

Exploratory data analysis of a 1,000-user streaming service dataset using Python, Pandas, NumPy, Matplotlib, Seaborn and SciPy.

## Dataset
`data/streaming_service_data.csv`: 1,000 users and 23 columns (watch hours, favourite genre, country, price plan, viewing time, age group, devices, ratings and more).
The data looks synthetic (evenly spread values, every user marked `Active`), so treat the results as practice, not real business findings.

## What I did
- Audited the data: types, missing values (none) and duplicates (none).
- Compared watch hours by genre, country, viewing time, age group and price plan using `groupby`.
- Compared movies and series watched, and new sign-ups per quarter.
- Ran one-way ANOVA to check whether the group differences are bigger than chance.
- Visualised the results with Matplotlib and Seaborn.

## Key findings
- **Genre:** Horror is the most popular favourite genre (157 users) and has the most total watch hours (40,243). Comedy has the highest average per user (263 h) and Action the lowest (243 h).
- **Country:** Germany has the most total watch hours (42,033) and the highest average per user (288 h). India has the fewest (27,534), partly because it has the fewest users (116).
- **Viewing time:** Late Night is the most common slot (271 users), but Morning viewers watch the most on average (272 h, against 246 h for Late Night).
- **Age group:** 25-34 has the highest average (269 h) and 18-24 the lowest (237 h).
- **Movies vs series:** users watched about 516,000 movies against 100,000 series, and 92% watched more movies than series.
- **Price plan:** average watch hours are almost the same on all three plans (252-257 h).
- **Sign-ups:** steady at about 100-135 new users per quarter from 2023 Q1 to 2024 Q4.
- **Are the differences real?** No ANOVA test was significant at the 5% level (country was closest, p = 0.06). The gaps above are small and could be chance. All numeric correlations are weak (strongest 0.06).

## Charts
![Watch hours distribution](charts/1_watch_hours_hist.png)
![Average watch hours by genre](charts/2_genre_avg_hours.png)
![Total watch hours by country](charts/3_country_total_hours.png)
![Average watch hours by viewing time](charts/4_watch_time_avg_hours.png)
![Correlation heatmap](charts/5_corr_heatmap.png)

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```

## Next steps
- Repeat the workflow on a dataset with a clear target and fit a Scikit-Learn model.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy
