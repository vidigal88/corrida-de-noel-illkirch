"""Reconcile 2025 ranked performance times and gun times against the local workbook exports."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path
from statistics import median

from race_distances import LENGTH_KM, RACE_NAMES


def seconds(clock):
    hours, minutes, secs = map(Decimal, clock.split(":"))
    return 3600 * hours + 60 * minutes + secs


def clock_check(archive, results):
    with results.open(newline="", encoding="utf-8") as stream:
        ranks = {(row["distance_km"], row["rank"]): Decimal(row["time_seconds"])
                 for row in csv.DictReader(stream)
                 if row["race_date"] == "2025-12-07" and row["rank"].isdigit()}
    for km in LENGTH_KM:
        clocks = {}
        path = archive / "2025-12-07" / f"{km}km.csv"
        with path.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                if row["rank"].isdigit():
                    if row["rank"] in clocks:
                        raise ValueError(f"Duplicate rank in {path}: {row['rank']}")
                    clocks[row["rank"]] = (seconds(row["time"]), seconds(row["gun_time"]))
        expected = {rank: t for (distance, rank), t in ranks.items() if distance == km}
        if not clocks or {rank: t for rank, (t, _) in clocks.items()} != expected:
            raise ValueError(f"Ranked performance times differ between {path} and {results}")
        print(RACE_NAMES[km], "ranked finishers:", len(clocks))
        if km in {"10", "21"}:
            interval = 25 if km == "10" else 20
            delayed = sum(gun - elapsed >= 60 * interval for elapsed, gun in clocks.values())
            print(f"  Gun and performance times at least {interval} min apart: {delayed}")
        target = 300 * LENGTH_KM[km]
        for label, times in zip(("Temps", "Temps pistolet"), zip(*clocks.values())):
            share = 50 * (sum(t < target for t in times) + sum(t <= target for t in times)) / len(times)
            print(f"  {label}: median {median(times)} s, benchmark top {share:.2f}%")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=Path("data/illkirch"))
    parser.add_argument("--results", type=Path, default=Path("data/processed/results.csv"))
    args = parser.parse_args()
    clock_check(args.archive, args.results)
