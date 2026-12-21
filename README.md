# Superstore Sales and Profit Analysis

Exploratory data analysis of a US retail store's sales, profit and discounts, built in Python (Pandas, Matplotlib, Seaborn) in a Jupyter Notebook.

## Business questions
1. Which regions and products make or lose money?
2. How do discounts affect profit?
3. How have sales changed over time?
4. Which customers, states and shipping modes matter?

## Dataset
Sample Superstore dataset: 9,994 order lines (5,009 orders), 2014 to 2017, 21 columns (sales, profit, discount, region, category, customer, shipping). This is a public sample dataset, not real company data. There are no missing values or duplicate rows.

## Key findings
| Area | Finding |
|---|---|
| Overall | $2.30M sales, $286k profit, 12.47% margin |
| Discounts | Lines discounted above 20% (30% and higher in this data) lost about $135k. Undiscounted lines earned about $321k |
| Category | Furniture margin is 2.49%, against about 17% for Technology and Office Supplies |
| Sub-category | Tables (-$17.7k) and Bookcases (-$3.5k) lose money |
| Tables | Profit of $13.0k at discounts up to 20%, loss of $30.7k above 20% |
| Region | Central has the lowest margin (7.92%) and the highest average discount (24.04%) |
| States | Texas, Ohio, Pennsylvania, Illinois and North Carolina lose about $78k combined |
| Time | Sales peak from September to December. Growth was 29.5% in 2016 and 20.4% in 2017 |

## Recommendations
- Review or cap discounts above 20%.
- Fix pricing on Tables and Bookcases before discounting them.
- Review discount practices in Central and in the loss-making states.
- Plan stock and marketing for the September to December peak.

## What the notebook covers
- Data loading, quality checks (missing values, duplicates) and date handling
- Feature engineering (year, month, shipping days)
- Regional, category and sub-category analysis with `groupby`, profit margin calculations and bar charts
- Discount analysis by level and by band
- Monthly trend, seasonality and year-over-year growth
- Customer, state and shipping analysis
- Conclusions, recommendations and limitations

## Limitations
The results show association, not proven cause. Product mix may also explain differences between regions (not tested). The data covers four years of a public sample dataset.

## How to run
1. Install the libraries: `pip install -r requirements.txt`
2. Put `Sample - Superstore.csv` in the same folder as the notebook.
3. Open `Superstore_Analysis_Final.ipynb` in Jupyter and choose **Kernel, then Restart & Run All**.

## Files
- `Superstore_Analysis_Final.ipynb`: the full analysis
- `requirements.txt`: Python libraries used
