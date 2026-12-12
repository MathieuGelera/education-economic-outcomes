# Educational Background and Economic Outcomes in the United States

**UC Davis · STA 141B · Final Project Report**

**Review draft**

## Group members and contributions

- **Mathieu Gelera** led the national unemployment analysis. He built the BLS data acquisition and cleaning notebook and produced the trend and average-rate figures.
- **Kavish Kartha** led the 2025 ACS regional earnings analysis, prepared its Python workflow, cleaned data, figure, and write-up, and assembled the initial group report draft from the team's materials.
- **Shaffana Mustafa** conducted analyses using the ACS data for poverty rates based on educational attainment, comparing across national, and regional trends
- **Yu Han** analyzed the relationship between college majors and annual wages using the 2024 ACS PUMS data. He was responsible for data collection, cleaning, SQL database storage, weighted median calculations, visualizations, and interpretation of the results.

We divided the empirical work by source and outcome. Mathieu worked on national unemployment over time, and the ACS lead worked on regional earnings for 2025. [Confirm the final report editing and submission responsibilities.]

**Submission repository** · [MathieuGelera/education-economic-outcomes](https://github.com/MathieuGelera/education-economic-outcomes)

<div style="break-after: page; page-break-after: always;"></div>

## Abstract

We examined two economic outcomes by educational attainment in the United States. Our main analysis used Bureau of Labor Statistics (BLS) Current Population Survey (CPS) annual averages to compare unemployment rates among civilian labor-force participants age 25 and older from 2011 through 2024. The group with a bachelor's degree or higher had the lowest unemployment rate in all 14 years. Unemployment rates rose in all four education groups between 2019 and 2020. Our supporting analysis used the 2025 American Community Survey (ACS) 1-year estimates to compare median past-12-month earnings among people age 25 and older with earnings in the four Census regions. Median earnings increased across the five attainment categories in each region. The difference between the bachelor's-degree and high-school-graduate medians ranged from $27,123 in the South to $34,664 in the Northeast. The higher educational attainment groups also had lower poverty rates. These descriptive results show how unemployment and earnings varied by education across the populations and periods covered by each survey.

## Introduction

Unemployment rates and earnings describe different aspects of economic outcomes. The unemployment rate measures the share of the labor force that is unemployed. Median earnings describe the midpoint of the earnings distribution for a specified population. An education group can be compared on both measures, but the estimates answer different questions because the groups eligible to enter each calculation differ. The poverty rate shows the percentage of people whose income (or consumption) falls below a set poverty threshold. It looks at how many people in a group don't have enough money to cover basic needs

Our primary question is how annual U.S. unemployment rates varied by educational attainment from 2011 through 2024 among labor-force participants age 25 and older. The national series lets us compare the ordering of rates across education groups as unemployment changed over time. Our supporting question is how median earnings varied by educational attainment across the Northeast, Midwest, South, and West Census regions in 2025 among people age 25 and older with earnings. A national earnings comparison can conceal regional variation in the dollar gap between bachelor’s-degree holders and high school graduates.

## Methods

### National unemployment by educational attainment, 2011–2024

We used annual averages from the BLS Current Population Survey Table 7, which reports employment status for the civilian noninstitutional population age 25 and older. We used the published unemployment rate for each education group in the total population section of the table. The denominator for each rate is the civilian labor force in the given age and education group, consisting of employed and unemployed people. The four categories are less than a high school diploma, high school graduates with no college, some college or associate degree, and bachelor's degree and higher.

The Python notebook fetched the annual HTML tables using the requests library and used pandas to extract the unemployment-rate row. Because the BLS table structure and column headers changed over time, it used separate extraction conditions for earlier and later tables while retaining the same educational categories. It combined the extracted rows and converted the rates to numeric percentages. The saved CSV contains one rate for each of the 56 expected year-by-education combinations, with no missing rates. Seaborn and Matplotlib was used to create a line chart and a bar chart. The line chart connects the published annual rates within each category. The bar chart summarizes the period with an arithmetic mean of the 14 annual rates in each category, giving each year equal weight. [BLS CPS Table 7, 2011 annual averages](https://www.bls.gov/cps/aa2011/cpsaat07.htm) · [BLS CPS Table 7, 2024 annual averages](https://www.bls.gov/cps/data/aa2024/cpsaat07.htm) · [BLS notebook](unemployment_analysis.ipynb)

### Regional median earnings by educational attainment, 2025

We downloaded detailed table B20004 from the U.S. Census Bureau's official 2025 American Community Survey (ACS) 1-year Summary File. The table measures median earnings in the past 12 months among people age 25 and older with earnings, in 2025 inflation-adjusted dollars. [2025 ACS Summary File](https://www.census.gov/programs-surveys/acs/data/summary-file.2025.html) · [2025 ACS table B20004](https://data.census.gov/table/ACSDT1Y2025.B20004)

In Python, we selected the published records for the Northeast, Midwest, South, and West by their full-region Census geography IDs. We retained the totals across sexes for five categories: less than high school graduate, high school graduate (includes equivalency), some college or associate's degree, bachelor's degree, and graduate or professional degree. We reshaped the published estimates and 90% margins of error into one row per region and education category. We checked that each expected region ID appeared once in the source selection and that all 20 expected region-by-education combinations appeared exactly once in the reshaped data. We also verified that each estimate and margin of error was a nonnegative whole number, screening for missing values, symbolic annotations, and negative Census sentinel codes. For each region, we subtracted the median for high school graduates (including equivalency) from the median for people with a bachelor's degree. [2025 ACS accuracy documentation](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/ACS_Accuracy_of_Data_2025.pdf#page=22) · [ACS source and processing notes](acs/README.md)

### National and Regional Poverty Rates by educational attainment, 2025 and over time from 2011-2024
We used data from the US Census Bureau's ACS Survey, specifically the B17003 table, "Poverty Status in the Past 12 Months of Individuals by Sex by Educational Attainment." This information contained poverty rates for those over the ages of 25, nationally and region specific. The education groups are less than high school, atleast high school graduate, some college or associates, and bachelor's degrees or higher. 
To look at trends over time, we got the data through the census api. 2020 is not included due to the Covid-19 pandemic. The data gives counts by below or above poverty level, sex, and education.  To get the poverty rate percent, we divide the total people below the poverty rate for both women and men, by the total sum of the counts for women and men. The ACS updates poverty thresholds every year based on family size and inflation, so rates can be compared across years.

### Annual wages by college major, 2024

We used the 2024 American Community Survey (ACS) 1-year Public Use Microdata Sample (PUMS) from the U.S. Census Bureau to examine how annual wages vary across college majors.
The original dataset contained 3,422,888 observations. Using Python and pandas, we selected individuals aged 25–64 who held at least a bachelor's degree and reported positive wage income. We also checked for missing or invalid values. After cleaning, the final sample contained 570,081 observations.
We grouped the first reported bachelor's degree fields into broader academic categories and adjusted wages to 2024 dollars. The cleaned data were stored in a SQLite database, and SQL was used to summarize sample sizes and population weights.
We calculated weighted median annual wages using the ACS person-level survey weights. Two horizontal bar charts were created using Matplotlib to compare wages across selected college majors and between science and engineering degree holders and other degree holders.

## Results

### National unemployment by educational attainment, 2011–2024

Figure 1 shows the same ordering in each of the 14 years. The unemployment rate was highest for adults with less than a high school diploma, followed by high school graduates with no college, those with some college or an associate degree, and those with a bachelor's degree or higher. This relationship between educational attainment and unemployment was consistent throughout the study period. All four rates increased from 2019 to 2020. The rate for adults with less than a high school diploma rose from 5.4% to 11.7%, while the rate for adults with a bachelor's degree or higher rose from 2.1% to 4.8%. By 2024, the rates for these two groups were 6.2% and 2.3%, respectively. All four 2024 rates were below their 2020 values. The unemployment-rate gap between adults without a high school diploma and those with a bachelor’s degree or higher narrowed from 9.8 percentage points in 2011 to 3.3 points in 2019. It widened to 6.9 points in 2020 and stood at 3.9 points in 2024.

![Four lines showing annual U.S. unemployment rates by educational attainment from 2011 to 2024.](plots/unemployment_by_education.png)

**Figure 1. Annual U.S. unemployment rates by educational attainment, 2011–2024.** Rates are percentages of the civilian labor force age 25 and older within each education group. The legend's “High school” category refers to graduates with no college. Source is BLS CPS annual averages, Table 7.

Figure 2 puts the annual differences on a single scale. From lowest to highest educational attainment, the equally weighted means of the annual rates were 8.34%, 5.82%, 4.86%, and 2.94%. The difference between the averages for the lowest and highest attainment groups was 5.40 percentage points.

![Four bars showing the mean of the annual unemployment rates by educational attainment.](plots/average_unemployment_by_education.png)

**Figure 2. Mean annual U.S. unemployment rates by educational attainment, 2011–2024.** Each bar averages 14 annual rates for a civilian labor-force group age 25 and older, with equal weight per year. Source is BLS CPS annual averages, Table 7.

### Regional median earnings by educational attainment, 2025

Median earnings rose across the five education categories in each region (Figure 3). The Northeast had the highest bachelor's-degree median ($77,376). The West had the highest high-school-graduate median ($43,489) and the highest graduate or professional degree median ($101,495). The bachelor's-minus-high-school median difference exceeded $27,000 in every region and was largest in the Northeast and smallest in the South (Table 1).

![Four Census region panels showing median earnings and 90% margins of error across five education categories.](acs/regional_earnings_2025.png)

**Figure 3. Median earnings by educational attainment and Census region, 2025.** Estimates cover earnings in the past 12 months among people age 25 and older with earnings. All four panels share a scale in 2025 inflation-adjusted dollars. Points mark published medians and horizontal bars show their 90% margins of error. “High school graduate” includes equivalency. Source is the U.S. Census Bureau, 2025 ACS 1-year detailed table B20004.

**Table 1. Bachelor's-degree and high-school-graduate median earnings by Census region, 2025.** Differences equal the bachelor's median minus the high school median. Figures are in 2025 inflation-adjusted dollars for people age 25 and older with earnings. Source is the U.S. Census Bureau, 2025 ACS 1-year detailed table B20004.

| Census region | High school median | Bachelor's median | Difference |
| --- | ---: | ---: | ---: |
| Northeast | $42,712 | $77,376 | $34,664 |
| Midwest | $41,585 | $69,867 | $28,282 |
| South | $40,210 | $67,333 | $27,123 |
| West | $43,489 | $76,851 | $33,362 |

The ACS error bars apply to the individual medians. Table 1 reports differences between point estimates, whose uncertainty would require a separate calculation. Error-bar overlap alone cannot establish statistical significance. The published earnings figures use a common dollar year and lack a regional cost-of-living adjustment, so comparisons describe earnings in dollars rather than differences in purchasing power.

### National and Regional Poverty Rates by educational attainment, 2025 and over time from 2011-2024
Poverty rate trends across the four educational levels were consistent nationally, and when looking at region specific in 2025. People over the age of 25 with less than a high school degree had the highest poverty rates, from 19-25%. High School graduates had the second highest poverty rates, ranging from 13-14%, followed by those with some college education or associated degrees. The lowest poverty rates were for those with a bachelors degree or higher, hovering near 4%. All 4 regions did have similar trends, however the West did have lower poverty rates (19.7%) for those with less than high school, that compared to the other 3 regions and nationally which range from 23.4 to 25.8%. One possible explanation could be that because the west census region also has has higher baseline paychecks due to the higher number of metro hubs for jobs and economic opportunities. There's one poverty cut off used nationally across all regions, and because of the higher wages, many people in the west could be below this threshold even if daily expenses are hard to meet.

![ U.S. poverty rates by educational attainment in 2025.](poverty_national.png)


**Figure 4. U.S. poverty rate by educational attainment, 2025.** Rates are the share of people age 25 and older below the poverty level within each education group. Source is the U.S. Census Bureau, 2025 ACS 1-year detailed table B17003.

![Four Census region panels showing poverty rates by educational attainment in 2025.](poverty_by_region.png)


**Figure 5. Poverty rate by educational attainment and Census region, 2025.** All panels share the same scale. Source is the U.S. Census Bureau, 2025 ACS 1-year detailed table B17003.

 Additionally, we looked at these trends over time, from 2011-2024. The 2020 data was not conducted due to the pandemic. Looking at the trends over time, it corroborates our findings that the more education levels a person over the age of 25 attains, the lower the average poverty rate. 
 
 ![ U.S. poverty rates by educational attainment from 2011 to 2025.](poverty_trend_national.png)

**Figure 6. U.S. poverty rate by educational attainment, 2011–2025.** Rates are the share of people age 25 and older below the poverty level within each education group.Source is the U.S. Census Bureau, ACS 1-year detailed table B17003.

![ Regional poverty rate trends by educational attainment from 2011 to 2025.](poverty_trend_by_region.png)

**Figure 7. Poverty rate by educational attainment and Census region, 2011–2025.** All panels share the same scale. 2020 is excluded because standard ACS 1-year estimates were not released. Source is the U.S. Census Bureau, ACS 1-year detailed table B17003.

### Annual wages by college major, 2024

Engineering had the highest weighted median annual wages among the selected fields at $113,708, followed by computing and information at $106,601 and engineering technologies at $101,525. Mathematics and statistics also had relatively high median wages at $93,403. Education and fine arts had the lowest median wages, both at $60,915.<img width="1978" height="1653" alt="major_wages" src="https://github.com/user-attachments/assets/4b4633a5-f230-4b84-b7d9-cbdd7e030e32" />
The results suggest that economic outcomes vary not only by educational attainment but also by field of study.
Science and engineering degree holders had weighted median annual wages of approximately $91,372, compared with $73,098 for other degree holders. This represents a difference of approximately $18,274, or 25%.<img width="1972" height="577" alt="degree_group_wages" src="https://github.com/user-attachments/assets/645da8fa-7db5-4810-98db-1ce630306421" />
However, these differences do not necessarily reflect the direct effect of college major on wages. Other factors, such as work experience, occupation, location, and working hours, may also explain the differences. The analysis is limited to individuals with positive wage income.

## Summary

The BLS series shows that the national ordering of unemployment rates across four education groups persisted from 2011 through 2024, including when all four rates rose in 2020. The ACS analysis shows a second pattern: in 2025, median earnings among people with earnings increased with attainment in each of the four Census regions, while the size of the bachelor's-to-high-school median gap varied across regions. It also shows how poverty rates were lower across educational groups with high educational attainment. 

The analyses complement each other by examining national unemployment over time among civilian labor-force participants age 25 and older and regional earnings in a single year among people age 25 and older with earnings. The CPS groups bachelor's and advanced degrees together, while the ACS separates bachelor's degrees from graduate or professional degrees. The ACS high school category explicitly includes equivalency, and the BLS comparison uses high school graduates with no college. The comparisons describe published group estimates. They cannot isolate the causal effect of education on either outcome.

## References

- U.S. Bureau of Labor Statistics. *Current Population Survey, annual averages, Table 7. Employment status of the civilian noninstitutional population 25 years and over by educational attainment, sex, race, and Hispanic or Latino ethnicity*, 2011–2024. The notebook records the source URL for each year. [2011 table](https://www.bls.gov/cps/aa2011/cpsaat07.htm) · [2024 table](https://www.bls.gov/cps/data/aa2024/cpsaat07.htm) · [Notebook](unemployment_analysis.ipynb)
- U.S. Bureau of Labor Statistics. *Current Population Survey concepts and definitions*. [Definitions](https://www.bls.gov/cps/definitions.htm)
- U.S. Census Bureau. *2025 American Community Survey 1-year estimates, detailed table B20004*. [Table B20004](https://data.census.gov/table/ACSDT1Y2025.B20004) · [2025 variable metadata](https://api.census.gov/data/2025/acs/acs1/groups/B20004.html)
- U.S. Census Bureau. *2025 ACS 1-year Table-Based Summary File*. The B20004 data file was retrieved December 9, 2026. [Summary File documentation](https://www.census.gov/programs-surveys/acs/data/summary-file.2025.html) · [Original data download](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b20004.dat) · [Regional geography file](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/Geos20251YR.txt)
- U.S. Census Bureau. *American Community Survey Accuracy of the Data (2025).* [Margins of error, PDF page 22](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/ACS_Accuracy_of_Data_2025.pdf#page=22)
- U.S. Census Bureau. *2024 American Community Survey 1-year Public Use Microdata Sample (PUMS).* https://www.census.gov/programs-surveys/acs/microdata/documentation/2024.html
- U.S. Census Bureau. *2024 ACS PUMS Variable Definitions.* https://api.census.gov/data/2024/acs/acs1/pums/variables.html
- U.S. Census Bureau. *2024 ACS PUMS Person-Level Data.* https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip

## List of Figures and Tables

- **Figure 1.** [Annual U.S. unemployment rates by educational attainment, 2011–2024](plots/unemployment_by_education.png)
- **Figure 2.** [Mean annual U.S. unemployment rates by educational attainment, 2011–2024](plots/average_unemployment_by_education.png)
- **Figure 3.** [Median earnings by educational attainment and Census region, 2025](acs/regional_earnings_2025.png)
- **Figure 4** [ U.S. poverty rates by educational attainment in 2025.](poverty_national.png)
- **Figure 5** [Regional poverty rates by educational attainment in 2025.](poverty_by_region.png)
- **Figure 6** [ U.S. poverty rates by educational attainment from 2011 to 2025.](poverty_trend_national.png)
- **Figure 7**[ Regional poverty rate trends by educational attainment from 2011 to 2025.](poverty_trend_by_region.png)

- 
- 
- **Table 1.** Bachelor's-degree and high-school-graduate median earnings by Census region, 2025
