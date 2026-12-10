# Regional earnings by educational attainment

## Methods

We downloaded detailed table B20004 from the U.S. Census Bureau's
official 2025 American Community Survey (ACS) 1-year Summary File. The
table measures median earnings in the past 12 months among people age
25 and older with earnings, in 2025 inflation-adjusted dollars.
[2025 ACS Summary File](https://www.census.gov/programs-surveys/acs/data/summary-file.2025.html)
· [2025 ACS table B20004](https://data.census.gov/table/ACSDT1Y2025.B20004)

In Python, we selected the published records for the Northeast, Midwest,
South, and West by their full-region Census geography IDs. We retained
the totals across sexes for five categories, from less than high school
through graduate or professional degree, and reshaped the published
estimates and 90% margins of error into one row per region and education
category. We checked that each expected region ID appeared once in the
source selection and that all 20 expected region-by-education combinations
appeared exactly once in the reshaped data. We also verified that each
estimate and margin of error was a nonnegative whole number, screening for
missing values, symbolic annotations, and negative Census sentinel codes.
For each region, we subtracted the median for high school graduates
(including equivalency) from the median for people with a bachelor's degree.
[2025 ACS accuracy documentation](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/ACS_Accuracy_of_Data_2025.pdf#page=22)

## Results

Published median earnings increased across all five attainment categories
in each region. The Northeast had the highest bachelor's median
($77,376), while the West had the highest high school ($43,489) and
graduate or professional degree ($101,495) medians. The bachelor's-minus-high-school
gap was largest in the Northeast and smallest in the South.
[Validated regional estimates](regional_earnings_2025.csv)

| Census region | High school median | Bachelor's median | Difference |
| --- | ---: | ---: | ---: |
| Northeast | $42,712 | $77,376 | $34,664 |
| Midwest | $41,585 | $69,867 | $28,282 |
| South | $40,210 | $67,333 | $27,123 |
| West | $43,489 | $76,851 | $33,362 |

These comparisons are descriptive. The dollar amounts are unadjusted
for regional cost-of-living differences, and the gaps do not identify a
causal effect of education. Error-bar overlap alone cannot establish
statistical significance. Each published margin of error applies to its
category median, and the gaps have separate uncertainty that we did not
estimate.

The 2025 ACS comparison of regional earnings among people age 25 and older
with earnings complements Mathieu's national BLS Current Population Survey
analysis of annual unemployment rates among labor-force participants age
25 and older in 2011–2024. The ACS distinguishes bachelor's degrees from
graduate or professional degrees. The BLS analysis combines them in
“bachelor's degree and higher,” alongside less than high school, high
school with no college, and some college or associate degree.

## Figure caption

**Figure 1.** Median earnings in the past 12 months by educational
attainment and Census region among people age 25 and older with earnings.
All panels use the same scale in 2025 inflation-adjusted dollars. Points
are published medians and horizontal bars show their 90% margins of
error. “High school graduate” includes equivalency. Source is the U.S.
Census Bureau, 2025 ACS 1-year detailed table B20004.
[Figure PNG](regional_earnings_2025.png)
