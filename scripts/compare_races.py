"""Summarize race demographics and time distributions without athlete identifiers."""

import csv
import statistics
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from adult_cohort import confirmed_adult

INPUT  = Path("data/processed/results.csv")
OUTPUT = Path("data/processed/race_comparison.csv")

def main():
    groups = defaultdict(list)
    with INPUT.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if confirmed_adult(row) and row["rank"].isdigit():
                groups[(row["race_date"], row["distance_km"])].append(row)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as stream:
        columns = ["race_date", "distance_km", "finishers", "women", "men",
                   "unknown_sex", "women_pct_known_sex", "valid_times",
                   "median_time_seconds", "target_seconds", "faster_target",
                   "tied_target", "top_percentile"]
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for (date, distance), rows in sorted(groups.items()):
            sexes = Counter(row["sex"] for row in rows)
            times = [Decimal(row["time_seconds"]) for row in rows if row["time_seconds"]]
            targets = {
                        "5": Decimal("1500"),
                        "10": Decimal("3000"),
                        "21": Decimal("6329.25"),
                    }
            target = targets[distance]
            faster = sum(time < target for time in times)
            tied = sum(time == target for time in times)
            known = sexes["F"] + sexes["M"]
            writer.writerow(dict(
                race_date=date, distance_km=distance, finishers=len(rows),
                women=sexes["F"], men=sexes["M"], unknown_sex=len(rows) - known,
                women_pct_known_sex=f"{100 * sexes['F'] / known:.2f}" if known else "",
                valid_times=len(times),
                median_time_seconds=statistics.median(times) if times else "",
                target_seconds=target, faster_target=faster, tied_target=tied,
                top_percentile=f"{100 * (Decimal(faster) + Decimal(tied) / 2) / len(times):.2f}" if times else "",
            ))
    category_path = OUTPUT.parent / "race_categories.csv"
    with category_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["race_date", "distance_km", "sex", "age_category", "finishers"])
        for (date, distance), rows in sorted(groups.items()):
            categories = Counter((row["sex"], row["age_category"]) for row in rows)
            for (sex, category), count in sorted(categories.items()):
                writer.writerow([date, distance, sex, category, count])
    print(f"Wrote {len(groups)} race summaries to {OUTPUT}")
    print(f"Wrote sex and age-category counts to {category_path}")


if __name__ == "__main__":
    main()
