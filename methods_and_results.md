# Unemployment rates by educational attainment

## Methods

We used U.S. Bureau of Labor Statistics (BLS) Current Population Survey Table 7 annual averages for 2011–2024. Within each education group, the unemployment rate is the percentage of civilian labor-force participants age 25 and older who were unemployed. We retained four published totals: less than a high school diploma, high school graduates with no college, some college or associate degree, and bachelor’s degree or higher. [BLS Table 7, 2011](https://www.bls.gov/cps/aa2011/cpsaat07.htm) · [BLS Table 7, 2024](https://www.bls.gov/cps/data/aa2024/cpsaat07.htm)

The Python notebook retrieves the annual HTML tables with Requests and parses them with pandas. The scraper accounts for changes in both the URL and multilevel column headers. It requires one matched source column per group, validates the complete 56-row grid and checks that each rate is between 0 and 100. We saved the rates as a CSV and used Seaborn and Matplotlib for the annual trend chart and a bar chart of the period averages. Each year has equal weight in the averages.

## Results

The rates were ordered from highest to lowest unemployment across the four attainment groups in every year. All four rates rose between 2019 and 2020 and fell below their 2020 values by 2024. The high-school and some-college groups dipped in 2023, then rose in 2024. All four rates were higher in 2024 than in 2022.

The gap between the lowest- and highest-attainment groups narrowed from 9.8 percentage points in 2011 to 3.3 in 2019, widened to 6.9 in 2020, and stood at 3.9 in 2024. The four period averages were 8.34%, 5.82%, 4.86%, and 2.94%, a difference of 5.40 percentage points between the lowest- and highest-attainment groups.

## Figures

- [Annual unemployment rates by educational attainment](plots/unemployment_by_education.png)
- [Equally weighted averages of the annual rates](plots/average_unemployment_by_education.png)
