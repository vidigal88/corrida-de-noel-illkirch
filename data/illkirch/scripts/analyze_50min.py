"""Estimate a 50-minute 10 km position for each race and published category."""

import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/processed/results.csv"))
    parser.add_argument("--output", type=Path, default=Path("data/processed/50min_10km.csv"))
    args = parser.parse_args()
    groups = defaultdict(list)
    with args.input.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["distance_km"] != "10" or not row["rank"].isdigit():
                continue
            date = row["race_date"]
            groups[(date, "overall", "", "")].append(row)
            if row["sex"]:
                groups[(date, "sex", row["sex"], "")].append(row)
            if row["sex"] and row["age_category"]:
                groups[(date, "age_category_and_sex", row["sex"], row["age_category"])].append(row)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["race_date", "group", "sex", "age_category", "ranked_finishers",
                         "finishers_with_valid_time", "faster_than_50min", "exactly_50min",
                         "estimated_position_first", "estimated_position_last",
                         "top_percentile"])
        for (date, group, sex, category), rows in sorted(groups.items()):
            times = [Decimal(r["time_seconds"]) for r in rows if r["time_seconds"]]
            faster = sum(t < 3000 for t in times)
            tied = sum(t == 3000 for t in times)
            # A lower percentile means a better performance. Ties count as half.
            percentile = (f"{100 * (Decimal(faster) + Decimal(tied) / 2) / len(times):.2f}"
                          if times else "")
            writer.writerow([date, group, sex, category, len(rows), len(times), faster, tied,
                             faster + 1 if times else "", faster + tied + 1 if times else "",
                             percentile])


if __name__ == "__main__":
    main()
