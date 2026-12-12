"""Regression tests for the Census API refresh without live credentials."""

import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

import poverty_trend


# Published B17003 estimate lines in order: men below, women below,
# men at or above, women at or above, each with four education levels.
LINES = (4, 5, 6, 7, 9, 10, 11, 12, 15, 16, 17, 18, 20, 21, 22, 23)
AREAS = ("United States", "Northeast", "Midwest", "South", "West")
GROUPS = ("Less than HS", "HS grad", "Some college/associate's", "Bachelor's or higher")
YEARS = tuple(y for y in range(2011, 2026) if y != 2020)


def api_table(geography, year):
    national = geography == "us:1"
    header = ["NAME", *(f"B17003_{line:03d}E" for line in LINES), "us" if national else "region"]
    rows = []
    for area in (range(1) if national else range(1, 5)):
        # Below counts sum to 30 + twice the category index + year and area offsets.
        values = [10 + year - 2011 + i for i in range(4)]
        values += [20 + area + i for i in range(4)]
        values += [50 + 2 * i for i in range(4)]
        values += [100 + 3 * i for i in range(4)]
        label = AREAS[area] if national else f"{AREAS[area]} Region"
        rows.append([label, *map(str, values), str(area or 1)])
    return [header, *rows]


def mock_get(url, *, params, timeout):
    response = Mock()
    response.json.return_value = api_table(params["for"], int(url.split("/")[4]))
    return response


class PovertyRefreshTests(unittest.TestCase):
    def test_geography_ids(self):
        for selector, expected in (
            ("us:1", ["0100000US"]),
            ("region:*", ["0200000US1", "0200000US2", "0200000US3", "0200000US4"]),
        ):
            with self.subTest(selector=selector):
                counts = poverty_trend.parse_api_counts(api_table(selector, 2025), selector)
                self.assertEqual(counts.index.tolist(), expected)

    def test_all_years_and_independent_rates(self):
        with patch.object(poverty_trend.requests.Session, "get", side_effect=mock_get) as get:
            trend = poverty_trend.refresh_from_api("test-token")
        self.assertEqual(get.call_count, 28)
        self.assertTrue(all("NAME" in call.kwargs["params"]["get"].split(",")
                            for call in get.call_args_list))
        self.assertEqual(len(trend), 280)
        actual = trend.set_index(["year", "area", "education"])["poverty_rate"]
        self.assertTrue(actual.index.is_unique)
        self.assertEqual(set(actual.index), {(y, a, g) for y in YEARS for a in AREAS for g in GROUPS})
        for year in YEARS:
            for area_index, area in enumerate(AREAS):
                for i, group in enumerate(GROUPS):
                    below = 30 + 2 * i + area_index + year - 2011
                    self.assertAlmostEqual(actual[year, area, group],
                                           100 * below / (below + 150 + 5 * i))

    def test_malformed_geographies(self):
        us, regions = api_table("us:1", 2025), api_table("region:*", 2025)
        defects = [
            ("us:1", [us[0], [*us[1][:-1], "2"]]),
            ("us:1", [us[0], ["Puerto Rico", *us[1][1:]]]),
            ("us:1", [*us, us[1]]),
            ("region:*", regions[:-1]),
            ("region:*", [*regions[:-1], regions[1]]),
            ("region:*", [*regions[:-1], [*regions[-1][:-1], "5"]]),
            ("region:*", [*regions[:-1], ["South Region", *regions[-1][1:]]]),
            ("region:*", [*regions[:-1], regions[-1][:-1]]),
        ]
        for selector, response in defects:
            with self.subTest(selector=selector, response=response):
                with self.assertRaises(ValueError):
                    poverty_trend.parse_api_counts(response, selector)

    def test_failed_refresh_preserves_saved_csv(self):
        def fail_at_last_request(url, *, params, timeout):
            response = mock_get(url, params=params, timeout=timeout)
            if "/2025/" in url and params["for"] == "region:*":
                response.json.return_value = response.json.return_value[:-1]
            return response

        with TemporaryDirectory() as directory:
            saved = Path(directory) / "poverty_over_time.csv"
            original = poverty_trend.CSV.read_bytes()
            saved.write_bytes(original)
            with (
                patch.object(poverty_trend, "CSV", saved),
                patch.object(poverty_trend.requests.Session, "get", side_effect=fail_at_last_request),
                patch.object(sys, "argv", ["poverty_trend.py", "--refresh"]),
                patch.dict(os.environ, {"CENSUS_API_KEY": "test-token"}),
            ):
                with self.assertRaisesRegex(ValueError, "2025, region"):
                    poverty_trend.main()
            self.assertEqual(saved.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
