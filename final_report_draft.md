# Educational Background and Economic Outcomes in the United States

**STA 141B, Fall 2026 · Final Project Report**

**University of California, Davis**

## Group members and contributions

- **Mathieu Gelera** acquired and analyzed the national BLS unemployment data and developed the notebook and figures.
- **Kavish Kartha** acquired and analyzed the 2025 ACS regional earnings data, developed its workflow and figure, assembled the initial report, and coordinated project integration.
- **Shaffana Mustafa** acquired and analyzed national and regional ACS poverty data and created the snapshot and trend figures.
- **Yu Han** developed the ACS PUMS college-major wage analysis, including data acquisition, cleaning, SQLite processing, weighted medians, and figures.

We divided the empirical work by source and outcome. The integrated report brings together each member’s original analysis and documents the common verification and reproduction steps.

[Project repository](https://github.com/MathieuGelera/education-economic-outcomes)

<div style="break-after: page; page-break-after: always;"></div>

## Abstract

We examined how unemployment, earnings, poverty, and wage and salary income varied by education, region, and field of study in the United States. We scraped Bureau of Labor Statistics annual tables and processed Census American Community Survey detailed tables and public-use microdata in Python. Among civilian labor-force participants age 25 and older, the bachelor’s-or-higher group had the lowest unemployment rate in every year from 2011 through 2024. Among people age 25 and older with earnings in 2025, the bachelor’s-minus-high-school median earnings gap ranged from $27,123 in the South to $34,664 in the Northeast. Among people age 25 and older for whom poverty status was determined, the less-than-high-school group had the highest poverty rate in every observed year and geography. For adults ages 25–64 who met the 2024 microdata filters, including at least a bachelor’s degree and positive wage and salary income, the person-weighted median was $18,274.50 higher for the science and engineering group than for other degree holders. These are descriptive comparisons across distinct survey populations.

## Introduction

An unemployment rate describes how common unemployment is among people in the labor force. Earnings describe income from work among people with earnings. Poverty is measured against an income threshold for the population for whom poverty status can be determined. These measures describe different parts of economic life, so a comparison on any one outcome leaves questions the others can help answer.

Our overarching question is **how do economic outcomes in the United States vary by educational attainment, geographic region, and field of study?** We ask four questions.

1. How did annual U.S. unemployment rates vary by educational attainment among civilian labor-force participants age 25 and older from 2011 through 2024?
2. How did median earnings vary by educational attainment across the four Census regions in 2025 among people age 25 and older with earnings?
3. How did national and regional poverty rates vary by educational attainment from 2011 through 2025, excluding 2020, among people age 25 and older for whom poverty status was determined?
4. How did weighted median wage and salary income vary across college fields and science and engineering classifications in 2024 among adults age 25–64 with a bachelor’s degree or higher and positive wages?

A national earnings comparison can conceal regional variation in the dollar gap between bachelor’s-degree holders and high school graduates. Field of study adds a comparison within the college-educated population. Together, the four analyses describe outcomes at several levels of education, across places, and among people with different fields of study. Each analysis retains its own survey population and measurement. We compare results descriptively across sources without linking individual records.

## Methods

### National unemployment by educational attainment, 2011–2024

We retrieved annual HTML tables from the Bureau of Labor Statistics (BLS) Current Population Survey (CPS), Table 7 [1–2]. We used the national total unemployment rate in each attainment group. Its denominator is the civilian labor force age 25 and older within that group. The four categories are less than a high school diploma, high school graduates with no college, some college or associate degree, and bachelor’s degree or higher. The high school category includes equivalency.

The Python notebook requests each annual page with a timeout and parses the first HTML table with pandas. It switches to the updated URL structure in 2023 and uses separate column-header rules for years before 2015 and from 2015 onward. It requires exactly one matching source column per group and checks that all 56 expected year-by-category combinations occur exactly once and contain rates between 0 and 100. We saved the rates to CSV. The line chart plots the annual published rates, and the period means give each year equal weight. [BLS notebook](unemployment_analysis.ipynb)

### Regional median earnings by educational attainment, 2025

We downloaded detailed table B20004 from the official 2025 American Community Survey (ACS) 1-year Table-Based Summary File after a keyless API request returned a missing-key response [3–5]. The original download is bundled. B20004 reports median earnings in the past 12 months for people age 25 and older with earnings, in 2025 inflation-adjusted dollars.

We read the pipe-delimited file with pandas and selected the four full-region records, using Census IDs `0200000US1` through `0200000US4` for Northeast, Midwest, South, and West. We paired the published estimate and margin-of-error columns on lines 002–006 to obtain totals across sexes for five attainment groups: less than high school graduate, high school graduate (including equivalency), some college or associate’s degree, bachelor’s degree, and graduate or professional degree. We used the published region estimates directly.

The workflow reshaped the data to one row per region and category and checked that each full-region ID and each of the 20 expected combinations occurred once. It rejected missing values, symbolic annotations, and negative Census sentinel values. We saved the validated estimates and margins of error to CSV and plotted the medians on a shared dollar scale with their published 90% margins of error. For each region we subtracted the high-school median from the bachelor’s median. [ACS workflow and acquisition notes](acs/README.md)

### National and regional poverty by educational attainment, 2011–2025

We used ACS 1-year detailed table B17003, which reports poverty status in the past 12 months for people age 25 and older for whom poverty status was determined [6–7]. The snapshot comes from the 2025 Summary File. The historical workflow queries the Census API for national and full-region counts and saves the computed rates. We excluded 2020 because the Census Bureau did not release standard ACS 1-year estimates for that year. It released experimental estimates based on the data it collected.

Within each area and education group, we summed male and female counts below poverty and counts at or above poverty. We divided the below-poverty count by the sum of both counts and multiplied by 100. The four categories are less than high school graduate, high school graduate including equivalency, some college or associate degree, and bachelor’s degree or higher. The source readers check the expected geography IDs, integer count fields and positive denominators. The saved CSV is checked for 280 unique observations spanning 14 years, five areas, and four education groups, with rates between 0 and 100. We also compared the saved rates with original Summary File counts for 2018–2019 and 2021–2025. All 140 values matched. The 2025 regional bars use a shared scale, and the trend lines break at 2020. The plots show point estimates. [Snapshot workflow](poverty.py) · [Historical workflow](poverty_trend.py)

### Wage and salary income by college field, 2024

We used the official national 2024 ACS 1-year Public Use Microdata Sample (PUMS) person archive [8–9]. The notebook reads seven needed fields from the bulk ZIP and caches the selected columns. An authenticated state-level API route is also available. The bulk file contained 3,422,888 records. Restricting ages to 25–64 left 1,687,605. Requiring at least a bachelor’s degree left 668,788, and requiring positive wage and salary income left 570,081. Checks for usable degree codes, positive person weights and adjustment factors, and a usable science and engineering flag retained all 570,081.

We converted wage and salary income to 2024 dollars using `WAGP × ADJINC / 1,000,000`. This wage measure excludes self-employment income. We grouped the first reported field of degree (`FOD1P`) by code prefix for the major-field comparison. The separate two-group comparison uses the Census NSF science and engineering flag (`SCIENGP`). We stored the cleaned records in SQLite and used SQL to aggregate group counts and person weights. To calculate a weighted median, we sorted wages in each group and selected the first value where cumulative `PWGTP` reached at least half the group’s total weight. We checked that both summaries accounted for the full cleaned sample and saved them to CSV. Horizontal bars compare weighted medians, with 16 of the 17 field groups shown in the major chart because it excludes the residual “Other fields” group. [PUMS notebook](STA141B_Project_Major_Earnings.ipynb)

## Results

### National unemployment by educational attainment

Figure 1 shows the same ordering in every year: the highest unemployment rate was for the less-than-high-school group and the lowest was for the bachelor’s-or-higher group. All four rates rose from 2019 to 2020, with increases ranging from 2.7 to 6.3 percentage points, and all four were below their 2020 values by 2024. The high-school and some-college groups dipped in 2023, although all four rates were higher in 2024 than in 2022.

The unemployment-rate gap between adults without a high school diploma and those with a bachelor’s degree or higher narrowed from 9.8 percentage points in 2011 to 3.3 points in 2019. It widened to 6.9 points in 2020 and stood at 3.9 points in 2024. Giving each year equal weight, the four group means were 8.34%, 5.82%, 4.86%, and 2.94%, respectively, in order of increasing attainment. The difference between the first and last means was 5.40 percentage points.

![Annual unemployment rates by educational attainment](plots/unemployment_by_education.png)

**Figure 1. Annual U.S. unemployment rates by educational attainment, 2011–2024.** Percent of the civilian labor force age 25 and older within each education group. “High school” denotes graduates with no college. Source is BLS CPS annual averages, Table 7 [1].

### Regional median earnings by educational attainment

Median earnings increased across the five attainment groups in every Census region (Figure 2). The Northeast had the highest bachelor’s median ($77,376), while the West had the highest high-school median ($43,489) and graduate or professional degree median ($101,495). Table 1 shows that the bachelor’s-minus-high-school difference was largest in the Northeast and smallest in the South.

![Median earnings and published margins of error by region](acs/regional_earnings_2025.png)

**Figure 2. Median earnings by educational attainment and Census region, 2025.** Earnings refer to the past 12 months among people age 25 and older with earnings, in 2025 inflation-adjusted dollars. Points show published medians and horizontal bars show their 90% margins of error. Panels share a dollar scale. Source is ACS 1-year B20004 [3–5].

**Table 1. Bachelor’s and high-school median earnings by Census region, 2025.** Estimates cover people age 25 and older with earnings and are reported in 2025 inflation-adjusted dollars. High school includes equivalency. Source is ACS 1-year B20004 [3].

| Census region | High-school median | Bachelor’s median | Bachelor’s minus high school |
| --- | ---: | ---: | ---: |
| Northeast | $42,712 | $77,376 | $34,664 |
| Midwest | $41,585 | $69,867 | $28,282 |
| South | $40,210 | $67,333 | $27,123 |
| West | $43,489 | $76,851 | $33,362 |

The margins of error apply to individual medians. We did not estimate uncertainty for the differences, so Figure 2 does not establish which regional gaps differ statistically. A common dollar year accounts for inflation over time, while regional purchasing power remains outside the analysis.

### National and regional poverty by educational attainment

In 2025, poverty rates across the nation and four regions ranged from 19.7% to 25.8% for people with less than a high school education, 13.4% to 15.0% for high school graduates, 9.4% to 9.9% for people with some college or an associate degree, and 4.0% to 4.9% for people with a bachelor’s degree or higher. In Figure 3 the West’s less-than-high-school rate was 19.7%, compared with 23.9% to 25.8% in the other three regions. We did not test explanations for that difference.

![Regional poverty rates by education in 2025](poverty_by_region.png)

**Figure 3. Poverty rate by educational attainment and Census region, 2025.** Percent below poverty within each education group, among people age 25 and older for whom poverty status was determined. Source is ACS 1-year B17003 [6].

The national series (Figure 4) shows that attainment groups retained their ordering throughout the observed period. The same ordering held within each of the four regions in every observed year. The 2025 national rates were 23.4%, 14.2%, 9.7%, and 4.6% in order of increasing attainment.

![National poverty trends with a break at 2020](poverty_trend_national.png)

**Figure 4. U.S. poverty rate by educational attainment, 2011–2025.** Percent below poverty within each education group for people age 25 and older for whom poverty status was determined. The line breaks at 2020 because standard ACS 1-year estimates were unavailable. Source is ACS 1-year B17003 [6–7].

### Wage and salary income by college field

Among the fields displayed in Figure 5, engineering had the highest weighted median at $113,708.00, followed by computing and information at $106,601.25 and engineering technologies at $101,525.00. Mathematics and statistics had a median of $93,403.00. Education and fine arts had the lowest displayed medians, both $60,915.00. These comparisons show variation within the population that completed at least a bachelor’s degree.

![Weighted median wages by selected college fields](major_wages.png)

**Figure 5. Weighted median annual wage and salary income by selected first reported degree field, 2024.** Estimates are in 2024 dollars for adults age 25–64 with at least a bachelor’s degree and positive wages who passed the analysis filters. The residual “Other fields” group is omitted. Source is ACS 1-year PUMS [8–9].

Figure 6 shows a weighted median of $91,372.50 for the science and engineering group and $73,098.00 for other degrees. The difference was $18,274.50, or 25% of the comparison median. We did not estimate replicate-weight uncertainty or adjust for differences in hours, weeks worked, occupation, experience, or geography.

![Weighted median wages by NSF science and engineering flag](degree_group_wages.png)

**Figure 6. Weighted median annual wage and salary income by science and engineering status, 2024.** Estimates use the NSF field-of-degree flag and are in 2024 dollars for adults age 25–64 with at least a bachelor’s degree, positive wages, and valid analysis fields. Source is ACS 1-year PUMS [8–9].

## Summary

Higher educational attainment was consistently associated with lower unemployment and poverty, but the size of the differences varied over time and across places. The unemployment-rate gap between the lowest and highest attainment groups narrowed from 9.8 percentage points in 2011 to 3.3 in 2019 and stood at 3.9 in 2024. In 2025, the bachelor’s-minus-high-school median earnings gap ranged from $27,123 in the South to $34,664 in the Northeast. Median wage and salary income also varied by field of study within the college-educated population.

These comparisons describe different populations. CPS unemployment rates apply to civilian labor-force participants, ACS regional earnings to people with earnings, and ACS poverty rates to people for whom poverty status was determined. The PUMS estimates describe a narrower group of adults with positive wage and salary income, which excludes self-employment income. The CPS and poverty comparisons combine bachelor’s and advanced degrees, while the regional earnings analysis distinguishes between them. The regional earnings comparison does not account for differences in cost of living. Differences in work hours, weeks worked, occupation, and experience may contribute to the wage patterns. The analyses describe differences between groups and do not establish the effects of education, region, or field of study.

## References

1. U.S. Bureau of Labor Statistics. *Current Population Survey annual averages, Table 7: Employment status of the civilian noninstitutional population 25 years and over by educational attainment, sex, race, and Hispanic or Latino ethnicity*, 2011–2024. [2011 table](https://www.bls.gov/cps/aa2011/cpsaat07.htm) · [2024 table](https://www.bls.gov/cps/data/aa2024/cpsaat07.htm)
2. U.S. Bureau of Labor Statistics. [*Current Population Survey concepts and definitions*](https://www.bls.gov/cps/definitions.htm).
3. U.S. Census Bureau. *2025 ACS 1-year detailed table B20004*. [Table](https://data.census.gov/table/ACSDT1Y2025.B20004) · [Variable metadata](https://api.census.gov/data/2025/acs/acs1/groups/B20004.html)
4. U.S. Census Bureau. *2025 ACS 1-year Table-Based Summary File*. [Documentation](https://www.census.gov/programs-surveys/acs/data/summary-file.2025.html) · [Geography file](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/Geos20251YR.txt)
5. U.S. Census Bureau. [*American Community Survey Accuracy of the Data (2025)*](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/ACS_Accuracy_of_Data_2025.pdf#page=22).
6. U.S. Census Bureau. *ACS 1-year detailed table B17003: Poverty status in the past 12 months of individuals by sex by educational attainment*. [2025 variable metadata](https://api.census.gov/data/2025/acs/acs1/groups/B17003.html) · [2025 Summary File download](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b17003.dat)
7. U.S. Census Bureau. [*American Community Survey 1-Year Data, 2020*](https://www.census.gov/data/developers/data-sets/acs-1year/2020.html).
8. U.S. Census Bureau. *2024 ACS 1-year Public Use Microdata Sample*. [Documentation](https://www.census.gov/programs-surveys/acs/microdata/documentation/2024.html) · [U.S. person archive](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip)
9. U.S. Census Bureau. *2024 ACS PUMS data dictionary and variable definitions*. [Data dictionary](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/data_dict/PUMS_Data_Dictionary_2024.pdf) · [API variables](https://api.census.gov/data/2024/acs/acs1/pums/variables.html)

## List of Figures and Tables

- **Figure 1.** [Annual U.S. unemployment rates by educational attainment, 2011–2024](plots/unemployment_by_education.png)
- **Figure 2.** [Median earnings by educational attainment and Census region, 2025](acs/regional_earnings_2025.png)
- **Figure 3.** [Poverty rate by educational attainment and Census region, 2025](poverty_by_region.png)
- **Figure 4.** [U.S. poverty rate by educational attainment, 2011–2025](poverty_trend_national.png)
- **Figure 5.** [Weighted median annual wage and salary income by selected first reported degree field, 2024](major_wages.png)
- **Figure 6.** [Weighted median annual wage and salary income by science and engineering status, 2024](degree_group_wages.png)
- **Table 1.** Bachelor’s and high-school median earnings by Census region, 2025
