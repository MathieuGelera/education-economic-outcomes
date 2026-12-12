# Educational Background and Economic Outcomes in the United States

UC Davis STA 141B, Fall 2026. The [integrated report](final_report_draft.md) asks how economic outcomes in the United States vary by educational attainment, geographic region, and field of study. The analyses compare separate survey populations without linking individual records.

## Questions and data

| Analysis | Question | Official source |
| --- | --- | --- |
| National unemployment | How did annual unemployment rates vary by attainment among civilian labor-force participants age 25 and older in 2011–2024? | BLS CPS annual averages, Table 7. [2011 format](https://www.bls.gov/cps/aa2011/cpsaat07.htm) · [2024 format](https://www.bls.gov/cps/data/aa2024/cpsaat07.htm) |
| Regional earnings | How did median earnings vary across four regions and five education groups among people age 25 and older with earnings in 2025? | [2025 ACS 1-year B20004 variables](https://api.census.gov/data/2025/acs/acs1/groups/B20004.html) · [Census Summary File](https://www.census.gov/programs-surveys/acs/data/summary-file.2025.html) |
| National and regional poverty | How did poverty rates vary by attainment among people age 25 and older with determined poverty status, 2011–2025 excluding 2020? | [ACS 1-year B17003 variables](https://api.census.gov/data/2025/acs/acs1/groups/B17003.html) · [2020 release explanation](https://www.census.gov/data/developers/data-sets/acs-1year/2020.html) |
| College-field wages | How did weighted median wage and salary income vary by field of study and science/engineering classification among adults age 25–64 with at least a bachelor’s degree and positive wages in 2024? | [2024 ACS 1-year PUMS documentation](https://www.census.gov/programs-surveys/acs/microdata/documentation/2024.html) · [U.S. person archive](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip) |

## Setup

Run these commands from the repository root using Python 3.11 and a POSIX shell. The requirements include the Jupyter execution tools, kernel, and HTML parser. The notebooks also use standard-library modules such as `os`, `io` (including `StringIO`), and `sqlite3`, which require no separate installation.

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

## Reproduce the analyses

The commands below overwrite their corresponding presentation outputs. Executed notebook copies are ignored by Git.

### BLS unemployment

Requires Internet access to BLS. It makes 14 small HTML requests and saves the validated `bls_unemployment_education.csv` and two figures in `plots/`. The saved CSV and figures can be inspected offline.

```sh
jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=600 --output=unemployment_executed.ipynb unemployment_analysis.ipynb
```

See the [standalone description](methods_and_results.md).

### ACS regional earnings

Runs offline after setup. The 1.8 MB original Summary File is tracked in `acs/raw/`. Outputs are `acs/regional_earnings_2025.csv` and `acs/regional_earnings_2025.png`. The script also prints the four earnings gaps.

```sh
python acs/regional_earnings.py
```

See the [source provenance and download instructions](acs/README.md) and [standalone analysis](acs/methods_results.md).

### ACS poverty

The snapshot command downloads roughly 2 MB and writes `poverty_national.png` and `poverty_by_region.png`. To run it offline, supply a previously downloaded official B17003 file. The default trend command validates the saved `poverty_over_time.csv` and produces `poverty_trend_national.png` and `poverty_trend_by_region.png` offline without credentials.

```sh
python poverty.py
python poverty_trend.py
```

```sh
# Optional offline snapshot, using a local official download
python poverty.py --source /path/to/acsdt1y2025-b17003.dat

# Optional online comparison against recent official table-based downloads
python poverty_trend.py --check-summary 2018 2019 2021 2022 2023 2024 2025
```

Refreshing the entire 2011–2025 trend (excluding 2020) requires a [Census API key](https://api.census.gov/data/key_signup.html). Configure it in your shell without putting it in a file tracked by Git. For example, in Bash:

```bash
read -rs -p 'Census API key: ' CENSUS_API_KEY
export CENSUS_API_KEY
python poverty_trend.py --refresh
unset CENSUS_API_KEY
```

The refresh needs Internet access and replaces the CSV only after validating all years and generating the plots. Run `python -m unittest discover -s tests -v` to check API geography handling and CSV preservation using mock responses without credentials. The Summary File comparison verifies 2018–2019 from Census prototype downloads and 2021–2025 from the regular table-based files. The full refresh uses the API.

### ACS PUMS college-field wages

The default bulk route needs Internet access on first use. Allow roughly 603 MB for the ZIP plus space for the selected-column cache and SQLite database, and several GB of available memory. Reruns can use the cached download without Internet access. The archive, caches, and database live under ignored `major_earnings_output/`. The notebook writes `cleaning_audit.csv`, `major_summary.csv`, `degree_group_summary.csv`, `major_wages.png`, and `degree_group_wages.png` to the repository root.

```sh
jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=600 --output=major_executed.ipynb STA141B_Project_Major_Earnings.ipynb
```

For an authenticated alternative, configure `CENSUS_API_KEY` as above and prefix the PUMS notebook command with `PUMS_SOURCE=api`. This route has a separate cache. The report and committed summaries use the bulk archive.

## Interpretation and external dependencies

BLS scraping depends on the published page structure. The online Census workflows depend on the availability of the named releases. Tracked CSVs and figures remain inspectable without those services. The estimates describe distinct populations and outcomes. Regional earnings are not adjusted for cost of living, published B20004 margins of error apply to individual medians, and the PUMS estimates use person weights without replicate-weight uncertainty. The comparisons are descriptive.
