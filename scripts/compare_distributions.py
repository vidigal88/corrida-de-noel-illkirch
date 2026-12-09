"""Compare finish-time distributions across editions for all three distances."""

import csv
import math
import statistics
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
    ("21", "2017-12-10", "2024-12-08"),
    ("21", "2017-12-10", "2025-12-07"),
]


def midrank_percent(times, seconds):
    return Decimal(50) * (bisect_left(times, seconds) + bisect_right(times, seconds)) / len(times)


def main():
    races = defaultdict(list)
    times_by_sex = defaultdict(list)
    with INPUT.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["rank"].isdigit() and row["time_seconds"]:
                race = row["distance_km"], row["race_date"]
                time = Decimal(row["time_seconds"])
                races[race].append(time)
                if row["sex"] in ("F", "M"):
                    times_by_sex[(*race, row["sex"])].append(time)
    for times in races.values():
        times.sort()

    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / "fastest_five_by_sex.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "race_date", "sex", "valid_times", "cutoff_position", "time_seconds"])
        for group, times in sorted(times_by_sex.items()):
            position = math.ceil(len(times) / 20)
            writer.writerow([*group, len(times), position, sorted(times)[position - 1]])

    with (OUTPUT / "distribution_quantiles.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "race_date", "valid_times", "percentile", "time_seconds"])
        for (distance, date), times in sorted(races.items()):
            for p in (1, 5, 10, 25, 50, 75, 90):
                # Nearest-rank percentile gives an actual published time.
                writer.writerow([distance, date, len(times), p, times[math.ceil(len(times) * p / 100) - 1]])

    with (OUTPUT / "distribution_shape.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "race_date", "valid_times", "moment_skewness", "quartile_skewness"])
        for (distance, date), times in sorted(races.items()):
            # These are descriptive population moments of the observed field.
            mean = statistics.mean(times)
            sd = statistics.pstdev(times)
            moment = statistics.mean(((t - mean) / sd) ** 3 for t in times) if sd else None
            q1, q2, q3 = (times[math.ceil(len(times) * p / 100) - 1] for p in (25, 50, 75))
            quartile = (q3 - 2 * q2 + q1) / (q3 - q1) if q3 > q1 else None
            writer.writerow([distance, date, len(times),
                             f"{moment:.6f}" if moment is not None else "",
                             f"{quartile:.6f}" if quartile is not None else ""])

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
