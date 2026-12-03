"""Audit age exclusions and the alternative clocks using the saved race exports."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

from adult_cohort import confirmed_adult


def seconds(clock):
    hours, minutes, secs = map(int, clock.split(":"))
    return 3600 * hours + 60 * minutes + secs


def age_check(results):
    counts = defaultdict(Counter)
    with results.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if not row["rank"].isdigit():
                continue
            field = counts[row["race_date"], row["distance_km"]]
            if confirmed_adult(row):
                field["retained", row["sex"]] += 1
            elif row["age_category"] in {"JU", "JUNIOR", ""}:
                field["uncertain", row["sex"]] += 1
            elif row["age_category"] not in {"CA", "CADET", "CADETTE", "MI"}:
                raise ValueError(f"Unclassified age category: {row['age_category']!r}")

    def women_share_bounds(field):
        women = field["retained", "F"]
        men = field["retained", "M"]
        unknown = field["uncertain", ""] + field["retained", ""]
        possible_women = field["uncertain", "F"] + unknown
        possible_men = field["uncertain", "M"] + unknown
        return (100 * women / (women + men + possible_men),
                100 * (women + possible_women) / (women + men + possible_women))

    for first, second in (("5", "10"), ("5", "21"), ("10", "21")):
        gaps = []
        for day, km in sorted(counts):
            if km == first and (day, second) in counts:
                lower_first, _ = women_share_bounds(counts[day, first])
                _, upper_second = women_share_bounds(counts[day, second])
                gaps.append(lower_first - upper_second)
        if gaps:
            print(f"{first} km versus {second} km: smallest lower bound on women's share gap "
                  f"across {len(gaps)} dates: {min(gaps):.2f} pp")



def clock_check(archive, results):
    with results.open(newline="", encoding="utf-8") as stream:
        ranks = {(row["distance_km"], row["rank"]) for row in csv.DictReader(stream)
                 if row["race_date"] == "2025-12-07" and row["rank"].isdigit() and confirmed_adult(row)}
    for km in (5, 10, 21):
        clocks = []
        path = archive / "2025-12-07" / f"{km}km.csv"
        with path.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                if (str(km), row["rank"]) in ranks:
                    clocks.append((seconds(row["time"]), seconds(row["gun_time"])))
        if len(clocks) != sum(distance == str(km) for distance, _ in ranks):
            raise ValueError(f"2025 clock and standardized cohort sizes differ for {km} km")
        gap = 1200 if km == 21 else 1500
        print(km, "km, retained:", len(clocks), f"gap >= {gap // 60} min:",
              sum(gun - elapsed >= gap for elapsed, gun in clocks))
        target = 6329.25 if km == 21 else km * 300
        for label, times in zip(("Temps", "Temps pistolet"), zip(*clocks)):
            share = 100 * sum((t < target) + 0.5 * (t == target) for t in times) / len(times)
            print(label, "median seconds:", median(times), "top percentile:", round(share, 2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=Path("data/illkirch"))
    parser.add_argument("--results", type=Path, default=Path("data/processed/results.csv"))
    args = parser.parse_args()
    age_check(args.results)
    clock_check(args.archive, args.results)
