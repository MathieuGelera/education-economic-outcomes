## Unemployment Rates by Education in the United States

# Overview
This project examines the relationship between educational background and unemployment rates in the United States. We explore how unemployment rates differ across various education levels and how these differences have changed over time.

The analysis focuses on annual unemployment rates from 2011 to 2024 using public data from the U.S. Bureau of Labor Statistics (BLS).

# Research Question
How does education relate to unemployment rates in the United States, and how has this relationship changed over time?

# Data Source
The data comes from the U.S. Bureau of Labor Statistic's Current Population Survey (CPS) Table 7, which provides data on the employment status of eligible workers aged 25 years and older by education level.
- [BLS Table 7 (2024 Annual Average)](https://www.bls.gov/cps/data/aa2024/cpsaat07.htm)

The analysis uses annual average unemployment rates for four different educational categories:
- Less than high school
- High school graduates, no college
- Some college or associate degree
- Bachelor's degree and higher

## Repository Contents
- `unemployment_analysis.ipynb` — Jupyter Notebook containing the data collection, processing, and visualization code.
- `bls_unemployment_education.csv` — Processed dataset containing annual unemployment rates by educational attainment.
- `plots/` — Directory containing the generated visualizations.

## Requirements
The notebook uses the following Python libraries:
- `pandas`
- `requests`
- `seaborn`
- `matplotlib`
- `os`
- `io.StringIO`
Note: os and io are included in Python's standard library and do not need to be installed separately.

## Running the Project
1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install pandas requests seaborn matplotlib
```


## Supporting Census analysis

The [2025 regional earnings analysis](acs/methods_results.md) uses published
American Community Survey estimates for the Northeast, Midwest, South, and
West. See the [Census workflow instructions](acs/README.md) to reproduce the
CSV and figure from the bundled source.
