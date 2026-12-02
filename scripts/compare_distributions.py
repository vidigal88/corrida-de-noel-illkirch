"""Compare finish-time distributions across editions for both distances."""

import csv
import math
from bisect import bisect_left, bisect_right
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

INPUT = Path("data/processed/results.csv")
OUTPUT = Path("data/processed")
COMPARISONS = [
    ("5", "2009-12-13", "2025-12-07"),
    ("5", "2009-12-13", "2024-12-08"),
    ("10", "2001-12-09", "2025-12-07"),
    ("10", "2001-12-09", "2024-12-08"),
    ("10", "2009-12-13", "2025-12-07"),
    ("10", "2009-12-13", "2024-12-08"),
]


def midrank_percent(times, seconds):
    return Decimal(50) * (bisect_left(times, seconds) + bisect_right(times, seconds)) / len(times)


def main():
    races = defaultdict(list)
    with INPUT.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["rank"].isdigit() and row["time_seconds"]:
                races[(row["distance_km"], row["race_date"])].append(Decimal(row["time_seconds"]))
    for times in races.values():
        times.sort()

    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / "distribution_quantiles.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "race_date", "valid_times", "percentile", "time_seconds"])
        for (distance, date), times in sorted(races.items()):
            for p in (1, 5, 10, 25, 50, 75, 90):
                # Nearest-rank percentile gives an actual published time.
                writer.writerow([distance, date, len(times), p, times[math.ceil(len(times) * p / 100) - 1]])

    with (OUTPUT / "distribution_comparisons.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "earlier_date", "later_date", "time_seconds",
                         "earlier_valid_times", "later_valid_times", "earlier_top_percent",
                         "later_top_percent", "later_minus_earlier_percentage_points"])
        for distance, earlier, later in COMPARISONS:
            old, new = races[(distance, earlier)], races[(distance, later)]
            first = math.ceil(max(old[0], new[0]))
            last = math.floor(min(old[-1], new[-1]))
            for seconds in range(first, last + 1):
                old_pct = midrank_percent(old, seconds)
                new_pct = midrank_percent(new, seconds)
                writer.writerow([distance, earlier, later, seconds, len(old), len(new),
                                 f"{old_pct:.4f}", f"{new_pct:.4f}", f"{new_pct - old_pct:.4f}"])


if __name__ == "__main__":
    main()
