# Unemployment rates by educational background

## Methods
We used annual average data from the U.S. Bureau of Labor Statistics (BLS) Current Population Survey (CPS) Table 7: Employment status of civilian noninstitutional population 25 years and over by educational attainment. These tables provide annual unemployment rates by education level for workers aged 25 and older. We collected data from 2011 to 2024 using the B:S annual HTML tables.

In Python, we used the requests library to retrieve each year's HTML table and pandas.read_html() to extract the required data. Because the BLS table format has changed over time, we used separate conditions for extracting data for older and newer tables while maintaining four educational background categories: less than high school, high school graduates with no college, some college or associate degree, and bachelor's degree and higher. We combined the annual results into a single DataFrame and converted the unemployment rates into numeric values. Using Seaborn and Matplotlib, we then created a line graph to compare annual unemployment rates across the four categories and a bar chart to compare their average rates over the entire range of study.

## Results
Unemployment rates were consistently higher for workers with lower levels of educational background throughout the 2011 to 2024 period. In 2011, the unemployment rate was 14.1% for people with less than a high school diploma, compared to 4.3% for those with a bachelor's degree or higher. By 2019, the unemployment rates decreased to 5.4% and 2.1% respectively.

There was a spike in unemployment rates across all four categories in 2020, coinciding with the COVID-19 outbreak. The unemployment rate rose to 11.7% for those with less than a high school education and 4.8% for those with a bachelor's degree and higher. Following years saw a decrease in unemployment rate, though they began to increase again between 2022 and 2024. Throughout the 14 year period, the differences between educational backgrounds was clear, where higher educational attainment generally had lower unemployment rates.

## Figure Captions
- **[Figure 1](plots/unemployment_by_education.png).** Annual unemployment rates by educational attainment in the United States, 2011–2024. Lines represent the annual average unemployment rate for each of four education categories. Source: U.S. Bureau of Labor Statistics, Current Population Survey, Table 7.
- **[Figure 2](plots/average_unemployment_by_education.png).** Average annual unemployment rates by educational attainment in the United States, 2011–2024. Bars represent the average of the annual unemployment rates for each education category across the study period. Source: U.S. Bureau of Labor Statistics, Current Population Survey, Table 7.
