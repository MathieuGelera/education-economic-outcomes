"""Plot the saved ACS poverty series or refresh it from the Census API."""

import argparse
import os

import pandas as pd
import requests

from poverty import (
    AREAS, COLORS, COUNT_LINES, EDUCATION, ROOT, plt, rates_from_counts,
    read_summary, summary_url, validate_rates,
)


YEARS = [year for year in range(2011, 2026) if year != 2020]
CSV = ROOT / "poverty_over_time.csv"
API_COLUMNS = {f"B17003_{line:03d}E": line for line in COUNT_LINES}


def refresh_from_api(key):
    """Fetch and validate every year before replacing the processed CSV."""
    frames = []
    with requests.Session() as session:
        for year in YEARS:
            parts = []
            for geography, field, prefix in [
                ("us:1", "us", "0100000US"),
                ("region:*", "region", "0200000US"),
            ]:
                try:
                    response = session.get(
                        f"https://api.census.gov/data/{year}/acs/acs1",
                        params={"get": ",".join(API_COLUMNS), "for": geography, "key": key},
                        timeout=(10, 60),
                    )
                    response.raise_for_status()
                    data = response.json()
                    part = pd.DataFrame(data[1:], columns=data[0])
                    part["GEO_ID"] = prefix + part[field]
                    parts.append(part.set_index("GEO_ID").rename(columns=API_COLUMNS))
                except (requests.RequestException, ValueError, KeyError, IndexError):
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
        trend.to_csv(CSV, index=False)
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
    print(f"Validated {len(trend)} observations and rebuilt both trend figures")


if __name__ == "__main__":
    main()
