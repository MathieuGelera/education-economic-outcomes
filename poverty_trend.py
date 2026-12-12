"""Plot the saved ACS poverty series or refresh it from the Census API."""

import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd
import requests

from poverty import (
    AREAS, COLORS, COUNT_LINES, EDUCATION, ROOT, plt, rates_from_counts,
    read_summary, summary_url, validate_rates,
)


YEARS = [year for year in range(2011, 2026) if year != 2020]
CSV = ROOT / "poverty_over_time.csv"
API_COLUMNS = {f"B17003_{line:03d}E": line for line in COUNT_LINES}


def parse_api_counts(data, geography):
    """Validate Census geography codes and normalize them to Summary File IDs."""
    field = "us" if geography == "us:1" else "region"
    if not isinstance(data, list) or not data or not all(
        isinstance(row, list) for row in data
    ):
        raise ValueError("Expected a Census API table")
    header, *rows = data
    expected_columns = {*API_COLUMNS, "NAME", field}
    if len(header) != len(expected_columns) or set(header) != expected_columns:
        raise ValueError("Unexpected Census API columns")
    if any(len(row) != len(header) for row in rows):
        raise ValueError("Malformed Census API row")
    part = pd.DataFrame(rows, columns=header)
    if field == "us":
        if part[field].tolist() != ["1"] or part["NAME"].tolist() != ["United States"]:
            raise ValueError("Expected one United States row with us code 1")
        part["GEO_ID"] = "0100000US"
    else:
        expected = {code[-1]: name for code, name in AREAS.items() if code.startswith("020")}
        if len(part) != len(expected) or set(part[field]) != set(expected):
            raise ValueError("Expected one row for each Census region code 1 through 4")
        for code, name in part[[field, "NAME"]].itertuples(index=False, name=None):
            if name not in (expected[code], f"{expected[code]} Region"):
                raise ValueError(f"Unexpected Census region name for code {code}")
        part["GEO_ID"] = "0200000US" + part[field]
    return part.set_index("GEO_ID").rename(columns=API_COLUMNS)


def refresh_from_api(key):
    """Fetch and validate every year before replacing the processed CSV."""
    frames = []
    with requests.Session() as session:
        for year in YEARS:
            parts = []
            for geography in ("us:1", "region:*"):
                try:
                    response = session.get(
                        f"https://api.census.gov/data/{year}/acs/acs1",
                        params={"get": ",".join(["NAME", *API_COLUMNS]), "for": geography, "key": key},
                        timeout=(10, 60),
                    )
                    response.raise_for_status()
                    data = response.json()
                    parts.append(parse_api_counts(data, geography))
                except (requests.RequestException, ValueError, TypeError):
                    # Request exceptions can contain the credential in the URL.
                    raise ValueError(f"Census API request failed for {year}, {geography}") from None
            frames.append(rates_from_counts(pd.concat(parts), year))
    return pd.concat(frames, ignore_index=True)


def plot_trends(trend):
    def draw(axis, area):
        subset = trend.loc[trend["area"] == area]
        rates = subset.pivot(index="year", columns="education", values="poverty_rate")
        # Reindex with 2020 to break each line at its missing observation.
        rates = rates.reindex(range(2011, 2026))
        for education, color in zip(EDUCATION, COLORS):
            axis.plot(rates.index, rates[education], marker="o", markersize=3,
                      color=color, label=education)
        axis.set_xticks([2011, 2014, 2017, 2020, 2023, 2025])
        axis.set_ylim(0, trend["poverty_rate"].max() * 1.1)

    note = "Standard 2020 ACS 1-year estimates were not released."
    fig, axis = plt.subplots(figsize=(9, 4.5), layout="constrained")
    draw(axis, "United States")
    axis.set_title(f"U.S. poverty rates by education, 2011–2025\n{note}")
    axis.set_ylabel("Poverty rate (%)")
    axis.legend(loc="upper right", fontsize=9)
    fig.savefig(ROOT / "poverty_trend_national.png", dpi=250)
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(10, 6.5), sharex=True, sharey=True,
                             layout="constrained")
    for axis, area in zip(axes.flat, list(AREAS.values())[1:]):
        draw(axis, area)
        axis.set_title(area)
    axes[0, 0].legend(loc="center left", fontsize=8)
    fig.supylabel("Poverty rate (%)")
    fig.suptitle(f"Poverty rates by education and Census region, 2011–2025\n{note}")
    fig.savefig(ROOT / "poverty_trend_by_region.png", dpi=250)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--refresh", action="store_true", help="Reacquire the full API series")
    mode.add_argument("--check-summary", nargs="+", type=int, choices=[2018, 2019, 2021, 2022, 2023, 2024, 2025],
                      help="Compare recent table-based downloads with the saved series")
    args = parser.parse_args()
    if args.refresh:
        key = os.environ.get("CENSUS_API_KEY", "").strip()
        if not key:
            parser.error("--refresh requires CENSUS_API_KEY")
        trend = refresh_from_api(key)
        validate_rates(trend, YEARS)
    else:
        trend = pd.read_csv(CSV)
        validate_rates(trend, YEARS)

    if args.check_summary:
        keys = ["year", "area", "education"]
        for year in args.check_summary:
            actual = read_summary(summary_url(year), year).set_index(keys).sort_index()
            saved = trend.loc[trend["year"] == year].set_index(keys).sort_index()
            pd.testing.assert_frame_equal(actual, saved, rtol=1e-12)
            print(f"{year}: all 20 saved rates match the Census Summary File")
        return

    plot_trends(trend)
    if args.refresh:
        with TemporaryDirectory(dir=CSV.parent) as directory:
            candidate = Path(directory) / CSV.name
            trend.to_csv(candidate, index=False)
            candidate.replace(CSV)
    print(f"Validated {len(trend)} observations and rebuilt both trend figures")


if __name__ == "__main__":
    main()
