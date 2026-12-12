"""Reproduce the ACS B17003 poverty snapshot for 2025."""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parent
AREAS = {
    "0100000US": "United States",
    "0200000US1": "Northeast",
    "0200000US2": "Midwest",
    "0200000US3": "South",
    "0200000US4": "West",
}
EDUCATION = ["Less than HS", "HS grad", "Some college/associate's", "Bachelor's or higher"]
COLORS = ["#1f3a93", "#1e6b3a", "#5b2c83", "#8b1a1a"]
# Starting lines for men below, women below, men at/above, women at/above.
COUNT_STARTS = (4, 9, 15, 20)
COUNT_LINES = [start + offset for start in COUNT_STARTS for offset in range(4)]


def summary_url(year):
    """Return the table-based or prototype Summary File URL."""
    directory = "prototype" if year in (2018, 2019) else "table-based-SF/data"
    return (
        f"https://www2.census.gov/programs-surveys/acs/summary_file/{year}/"
        f"{directory}/1YRData/acsdt1y{year}-b17003.dat"
    )


def read_summary(source, year):
    """Read a local Census download or its official URL."""
    frame = pd.read_csv(source, sep="|", dtype=str, keep_default_na=False)
    frame = frame.rename(columns={"#GEO_ID": "GEO_ID"})
    ids = frame["GEO_ID"]
    selected = frame.loc[ids.eq("0100000US") | ids.str.startswith("0200000US")]
    # The 2018 prototype puts E after the line number.
    columns = {f"B17003_E{line:03d}": line for line in COUNT_LINES}
    if year == 2018:
        columns = {f"B17003_{line:03d}E": line for line in COUNT_LINES}
    return rates_from_counts(selected.set_index("GEO_ID").rename(columns=columns), year)


def rates_from_counts(counts, year):
    """Calculate rates for people age 25+ with determined poverty status."""
    if not counts.index.is_unique or set(counts.index) != set(AREAS):
        raise ValueError(f"{year}: expected exactly the U.S. and four full Census regions")
    rows = []
    for geo_id, area in AREAS.items():
        for offset, education in enumerate(EDUCATION):
            values = [counts.at[geo_id, start + offset] for start in COUNT_STARTS]
            if not all(isinstance(value, str) and value.isdecimal() for value in values):
                raise ValueError(f"{year}, {area}, {education}: invalid Census counts {values!r}")
            below_men, below_women, above_men, above_women = map(int, values)
            below = below_men + below_women
            denominator = below + above_men + above_women
            if denominator <= 0:
                raise ValueError(f"{year}, {area}, {education}: nonpositive denominator")
            rows.append((year, area, education, 100 * below / denominator))
    result = pd.DataFrame(rows, columns=["year", "area", "education", "poverty_rate"])
    validate_rates(result, [year])
    return result


def validate_rates(frame, years):
    """Require one valid percentage for every expected year, area and group."""
    expected = pd.MultiIndex.from_product([years, AREAS.values(), EDUCATION])
    observed = pd.MultiIndex.from_frame(frame[["year", "area", "education"]])
    if not observed.is_unique or set(observed) != set(expected):
        raise ValueError("Poverty data have duplicate, missing or unexpected combinations")
    rates = pd.to_numeric(frame["poverty_rate"], errors="coerce")
    if not rates.between(0, 100).all():
        raise ValueError("Poverty rates must be present and between 0 and 100")


def plot_snapshot(snapshot):
    rates = snapshot.pivot(index="area", columns="education", values="poverty_rate")
    upper = rates.to_numpy().max() * 1.18

    def draw(axis, area):
        bars = axis.bar(EDUCATION, rates.loc[area, EDUCATION], color=COLORS)
        axis.bar_label(bars, fmt="%.1f%%", fontsize=9)
        axis.set_ylim(0, upper)
        axis.tick_params(axis="x", rotation=14, labelsize=9)

    fig, axis = plt.subplots(figsize=(8, 4.5), layout="constrained")
    draw(axis, "United States")
    axis.set_ylabel("Poverty rate (%)")
    axis.set_title("U.S. poverty rates by educational attainment, 2025")
    fig.savefig(ROOT / "poverty_national.png", dpi=250)
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(10, 6.5), sharey=True, layout="constrained")
    for axis, area in zip(axes.flat, list(AREAS.values())[1:]):
        draw(axis, area)
        axis.set_title(area)
    fig.supylabel("Poverty rate (%)")
    fig.suptitle("Poverty rates by education and Census region, 2025")
    fig.savefig(ROOT / "poverty_by_region.png", dpi=250)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=summary_url(2025), help="Local B17003 file or URL")
    args = parser.parse_args()
    snapshot = read_summary(args.source, 2025)
    print(snapshot.pivot(index="area", columns="education", values="poverty_rate")
          .loc[list(AREAS.values()), EDUCATION].round(1).to_string())
    plot_snapshot(snapshot)


if __name__ == "__main__":
    main()
