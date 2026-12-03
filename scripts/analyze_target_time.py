"""Estimate positions for a chosen distance and finishing time."""

import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from adult_cohort import confirmed_adult


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/processed/results.csv"))
    parser.add_argument("--distance", type=int, choices=(5, 10, 21), default=10)
    parser.add_argument("--minutes", type=int, help="Target time in minutes (default: 25 for 5 km, 50 for 10 km)")
    parser.add_argument("--output", type=Path, help="Output CSV path")
    parser.add_argument("--seconds", type=Decimal, help="Target time in seconds")
    args = parser.parse_args()
    if args.minutes is not None and args.seconds is not None:
        parser.error("Choose either --minutes or --seconds")
    if args.seconds is not None:
        target_seconds = args.seconds
        target_label = f"{target_seconds}sec"
    elif args.minutes is not None:
        target_seconds = Decimal(args.minutes * 60)
        target_label = f"{args.minutes}min"
    elif args.distance == 21:
        target_seconds = Decimal("6329.25")
        target_label = "6329.25sec"
    else:
        minutes = args.distance * 5
        target_seconds = Decimal(minutes * 60)
        target_label = f"{minutes}min"
    if not target_seconds.is_finite() or target_seconds <= 0:
        parser.error("The target time must be a positive, finite number")
    output = args.output or Path(f"data/processed/{target_label}_{args.distance}km.csv")
    groups = defaultdict(list)
    with args.input.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if not confirmed_adult(row) or row["distance_km"] != str(args.distance) or not row["rank"].isdigit():
                continue
            date = row["race_date"]
            groups[(date, "overall", "", "")].append(row)
            if row["sex"]:
                groups[(date, "sex", row["sex"], "")].append(row)
            if row["sex"] and row["age_category"]:
                groups[(date, "age_category_and_sex", row["sex"], row["age_category"])].append(row)

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["race_date", "group", "sex", "age_category", "ranked_finishers",
                         "finishers_with_valid_time", f"faster_than_{target_label}", f"exactly_{target_label}",
                         "estimated_position_first", "estimated_position_last",
                         "top_percentile"])
        for (date, group, sex, category), rows in sorted(groups.items()):
            times = [Decimal(r["time_seconds"]) for r in rows if r["time_seconds"]]
            faster = sum(t < target_seconds for t in times)
            tied = sum(t == target_seconds for t in times)
            # A lower percentile means a better performance. Ties count as half.
            percentile = (f"{100 * (Decimal(faster) + Decimal(tied) / 2) / len(times):.2f}"
                          if times else "")
            writer.writerow([date, group, sex, category, len(rows), len(times), faster, tied,
                             faster + 1 if times else "", faster + tied + 1 if times else "",
                             percentile])


if __name__ == "__main__":
    main()
