# Reproduce the 2025 ACS regional earnings analysis

From the repository root, set up a virtual environment using Python 3.11.
The two direct dependencies are pinned in [requirements.txt](requirements.txt).

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r acs/requirements.txt
.venv/bin/python acs/regional_earnings.py
```

The last command reads the bundled source and regenerates
[regional_earnings_2025.csv](regional_earnings_2025.csv) and
[regional_earnings_2025.png](regional_earnings_2025.png). It also prints the
four bachelor's-minus-high-school gaps. The analysis runs offline once
the dependencies are installed.

## Source and refresh

On December 9, 2026, a keyless request to the official Census API for
`NAME,B20004_002E,B20004_002M` and `for=region:*` returned a “Missing Key”
page. The analysis uses the official 2025 1-year Table-Based ACS Summary
File instead. The exact, unmodified download is bundled at
[raw/acsdt1y2025-b20004.dat](raw/acsdt1y2025-b20004.dat).
[Census API endpoint](https://api.census.gov/data/2025/acs/acs1?get=NAME,B20004_002E,B20004_002M&for=region:*)
· [2025 Summary File documentation](https://www.census.gov/programs-surveys/acs/data/summary-file.2025.html)

To refresh the source, download a fresh copy from the same Census URL
and check its checksum before replacing the bundled file. If Census
revises the file, rerun validation, check the results and record the new
retrieval date and checksum.

```sh
curl -fL 'https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b20004.dat' -o /tmp/acsdt1y2025-b20004.dat
shasum -a 256 /tmp/acsdt1y2025-b20004.dat
```

The bundled file has SHA-256
`b1eadf4cd64d7c1220ced7d14c34679b165dabf8c6e9821d2671d408023e3391`.
The Census geography file confirms summary level `020`, component `00`,
and IDs `0200000US1` through `0200000US4` in Northeast, Midwest, South,
West order. Only those full-region records enter the analysis.
[2025 Census geography file](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/Geos20251YR.txt)
· [2025 API geography metadata](https://api.census.gov/data/2025/acs/acs1/geography.html)

The Summary File uses the column names `B20004_E002`–`B20004_E006` and
`B20004_M002`–`B20004_M006` for API variables `B20004_002E`–`B20004_006E`
and their corresponding `M` variables. The CSV retains all five published
labels. For the figure, “Less than high school graduate” is shortened to
“Less than high school,” and “High school graduate (includes equivalency)”
is shortened to “High school graduate.” The Summary File has no separate
annotation columns. The workflow checks the selected fields for blanks,
symbolic annotations and negative jam values. The corresponding negative
MOE code would also flag an estimate in an open-ended median interval.
[B20004 variable metadata](https://api.census.gov/data/2025/acs/acs1/groups/B20004.html)
· [Census annotations and special values](https://www.census.gov/data/developers/data-sets/acs-1year/notes-on-acs-estimate-and-annotation-values.html)
