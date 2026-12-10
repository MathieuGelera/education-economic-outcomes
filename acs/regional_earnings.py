"""Rebuild the regional B20004 CSV and figure from the bundled Census file."""

from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
import pandas as pd


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "raw" / "acsdt1y2025-b20004.dat"
YEAR = 2025
REGIONS = {"1": "Northeast", "2": "Midwest", "3": "South", "4": "West"}
EDUCATION = {
    "002": "Less than high school graduate",
    "003": "High school graduate (includes equivalency)",
    "004": "Some college or associate's degree",
    "005": "Bachelor's degree",
    "006": "Graduate or professional degree",
}
PLOT_LABELS = [
    "Less than high school",
    "High school graduate",
    "Some college or\nassociate's degree",
    "Bachelor's degree",
    "Graduate or\nprofessional degree",
]


def read_earnings(source):
    """Select full Census regions and validate all five estimate/MOE pairs."""
    table = pd.read_csv(source, sep="|", dtype=str, keep_default_na=False)
    # Summary level 020, all components 00, and no geographic variant.
    prefix = "0200000US"
    regions = table.loc[table["GEO_ID"].str.startswith(prefix)].set_index("GEO_ID")
    expected_ids = {prefix + code for code in REGIONS}
    if not regions.index.is_unique or set(regions.index) != expected_ids:
        raise ValueError("Expected exactly one full-region row for each Census region")

    records = []
    for code, name in REGIONS.items():
        row = regions.loc[prefix + code]
        for line, label in EDUCATION.items():
            estimate = row[f"B20004_E{line}"]
            moe = row[f"B20004_M{line}"]
            # The Summary File encodes annotations as numeric jam values.
            # Reject blanks, symbolic annotations and negative sentinel values.
            if not (estimate.isdecimal() and moe.isdecimal()):
                raise ValueError(
                    f"{name}, B20004 line {line}: unusable estimate/MOE "
                    f"({estimate!r}, {moe!r})"
                )
            records.append({
                "year": YEAR,
                "region_code": code,
                "region_name": name,
                "education": label,
                "median_earnings": int(estimate),
                "margin_of_error": int(moe),
            })

    earnings = pd.DataFrame(records)
    expected = pd.MultiIndex.from_product([REGIONS, EDUCATION.values()])
    actual = pd.MultiIndex.from_frame(earnings[["region_code", "education"]])
    if len(earnings) != 20 or not actual.is_unique or set(actual) != set(expected):
        raise ValueError("Expected 20 unique region and education combinations")
    if earnings.isna().any().any():
        raise ValueError("Missing values in the tidy regional data")
    return earnings


def plot_earnings(earnings, destination):
    """Plot published medians with their 90% margins of error."""
    fig, axes = plt.subplots(2, 2, figsize=(10, 6.8), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.24, right=0.96, bottom=0.17, top=0.81,
                        wspace=0.13, hspace=0.32)
    categories = range(len(EDUCATION))
    for axis, (code, name) in zip(axes.flat, REGIONS.items()):
        region = earnings.loc[earnings["region_code"] == code]
        axis.errorbar(
            region["median_earnings"], categories, xerr=region["margin_of_error"],
            fmt="o", color="#14576b", markersize=3, markeredgewidth=0,
            ecolor="#496470", capsize=3, capthick=0.8, elinewidth=1.1,
        )
        axis.set_title(name, loc="left", fontweight="bold")
        axis.set_yticks(categories, PLOT_LABELS, fontsize=9)
        axis.xaxis.set_major_locator(MultipleLocator(20_000))
        axis.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"${value / 1000:g}k"))
        axis.grid(axis="x", color="#d9e2e7")
        axis.set_axisbelow(True)
        axis.tick_params(axis="both", length=0)
        axis.tick_params(axis="x", labelbottom=True, labelsize=9)
        for spine in axis.spines.values():
            spine.set_visible(False)

    # Shared axes apply these limits and category order to every panel.
    lower = (earnings["median_earnings"] - earnings["margin_of_error"]).min()
    upper = (earnings["median_earnings"] + earnings["margin_of_error"]).max()
    axes[0, 0].set_xlim(lower - 4_000, upper + 4_000)
    axes[0, 0].set_ylim(len(EDUCATION) - 0.5, -0.5)
    fig.text(0.06, 0.94, "Median earnings by education and Census region",
             fontsize=19, fontweight="bold")
    fig.text(0.06, 0.895, "Past 12 months among people age 25 and older with earnings",
             fontsize=11, color="#354750")
    fig.text(0.60, 0.108, "Median earnings (2025 inflation-adjusted dollars)",
             ha="center", fontsize=10)
    fig.text(0.06, 0.052,
             "U.S. Census Bureau, 2025 ACS 1-year estimates, B20004. Bars show 90% margins of error.",
             fontsize=9, color="#354750")
    fig.savefig(destination, dpi=300, facecolor="white")
    plt.close(fig)


def main():
    """Validate the source, regenerate both outputs, and print the four gaps."""
    earnings = read_earnings(SOURCE)
    csv_name = "regional_earnings_2025.csv"
    figure_name = "regional_earnings_2025.png"
    with TemporaryDirectory(dir=HERE) as staging:
        csv = Path(staging) / csv_name
        figure = Path(staging) / figure_name
        earnings.to_csv(csv, index=False)
        plot_earnings(earnings, figure)
        csv.replace(HERE / csv_name)
        figure.replace(HERE / figure_name)

    print("Validated 20 estimates and 20 margins of error.")
    medians = earnings.pivot(index="region_code", columns="education", values="median_earnings")
    gaps = medians[EDUCATION["005"]] - medians[EDUCATION["003"]]
    print("Bachelor's degree minus high school graduate median earnings")
    for code, name in REGIONS.items():
        print(f"{name}: ${gaps[code]:,}")


if __name__ == "__main__":
    main()
