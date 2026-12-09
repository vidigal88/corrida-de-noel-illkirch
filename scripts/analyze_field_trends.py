"""Estimate calendar-time trends in four measures within each race distance and sex."""

import csv
from collections import defaultdict
from datetime import date
from itertools import combinations
from pathlib import Path
from statistics import median

from race_distances import RACE_NAMES

DATA = Path(__file__).resolve().parents[1] / "data/processed"
TARGET_FILES = {"5": "25min_5km.csv", "10": "50min_10km.csv", "21": "6329.25sec_21km.csv"}


def read(name):
    with (DATA / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def annual_slope(points):
    return median((y2 - y1) * 365.2425 / (d2 - d1).days
                  for (d1, y1), (d2, y2) in combinations(points, 2))


def main():
    series = defaultdict(dict)
    for name, measure, column in (
        ("podiums.csv", "third_seconds", "time_seconds"),
        ("fastest_five_by_sex.csv", "top_five_seconds", "time_seconds"),
        ("median_times_by_sex.csv", "median_seconds", "median_seconds"),
    ):
        for row in read(name):
            if measure == "third_seconds" and row["sex_position"] != "3":
                continue
            key = row["distance_km"], row["sex"], measure
            series[key][date.fromisoformat(row["race_date"])] = float(row[column])
    for km, name in TARGET_FILES.items():
        for row in read(name):
            if row["group"] == "sex" and row["sex"] in ("F", "M"):
                fast = int(row["estimated_position_first"]) - 1
                ties = int(row["estimated_position_last"]) - 1 - fast
                percent = 100 * (fast + ties / 2) / int(row["finishers_with_valid_time"])
                series[km, row["sex"], "placement_pp"][date.fromisoformat(row["race_date"])] = percent

    with (DATA / "field_trends.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "sex", "measure", "first_date", "last_date", "editions",
                         "slope_per_year", "omit_one_min", "omit_one_max"])
        for km in RACE_NAMES:
            dates = {date.fromisoformat(r["race_date"]) for r in read("race_comparison.csv")
                     if r["distance_km"] == km}
            for sex in ("F", "M"):
                for measure in ("third_seconds", "top_five_seconds", "median_seconds", "placement_pp"):
                    values = series[km, sex, measure]
                    if values.keys() != dates:
                        raise ValueError(f"Incomplete edition coverage for {km}, {sex}, {measure}")
                    points = sorted(values.items())
                    omitted = [annual_slope(points[:i] + points[i + 1:]) for i in range(len(points))]
                    slopes = annual_slope(points), min(omitted), max(omitted)
                    writer.writerow([km, sex, measure, min(dates), max(dates), len(points),
                                     *(f"{v:.6f}" for v in slopes)])


if __name__ == "__main__":
    main()
