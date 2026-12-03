"""List the first three ranked finishers in each recorded sex group and race."""

import csv
import statistics
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from adult_cohort import confirmed_adult

INPUT = Path("data/processed/results.csv")
OUTPUT = Path("data/processed/podiums.csv")
EARLIER = {"2009", "2011", "2012", "2013", "2014"}
RECENT = {"2021", "2022", "2023", "2024", "2025"}
SHARED_EARLY = {"2017", "2018", "2019"}
SHARED_RECENT = {"2023", "2024", "2025"}

def main():
    groups = defaultdict(list)
    with INPUT.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if confirmed_adult(row) and row["rank"].isdigit() and row["sex"] in ("F", "M"):
                groups[(row["race_date"], row["distance_km"], row["sex"])].append(row)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as stream:
        fields = ["race_date", "distance_km", "sex", "sex_position", "overall_rank",
                  "time_as_published", "time_seconds", "source_file"]
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for (date, distance, sex), rows in sorted(groups.items()):
            # Official overall rank determines within-sex placement.
            rows.sort(key=lambda row: int(row["rank"]))
            for position, row in enumerate(rows[:3], start=1):
                writer.writerow(dict(race_date=date, distance_km=distance, sex=sex,
                                     sex_position=position, overall_rank=row["rank"],
                                     time_as_published=row["time_as_published"],
                                     time_seconds=row["time_seconds"],
                                     source_file=row["source_file"]))
    summary = OUTPUT.parent / "podium_period_medians.csv"
    with summary.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_km", "sex", "sex_position", "period", "editions", "median_seconds", "years"])
        for distance in ("5", "10", "21"):
            windows = [
                ("shared_early", SHARED_EARLY),
                ("shared_recent", SHARED_RECENT),
            ]

            if distance in ("5", "10"):
                windows.extend([
                    ("earlier", EARLIER),
                    ("recent", RECENT),
                ])

            if distance == "10":
                windows.append(
                    ("earliest_10km", set(map(str, range(2001, 2006))))
                )

            for sex in ("F", "M"):
                for position in range(3):
                    for label, years in windows:
                        times = []

                        for (date, km, recorded_sex), rows in groups.items():
                            if (
                                date[:4] in years
                                and km == distance
                                and recorded_sex == sex
                            ):
                                if len(rows) <= position or not rows[position]["time_seconds"]:
                                    raise ValueError(
                                        f"Missing podium time: {date}, {km} km, {sex}"
                                    )
                                times.append(Decimal(rows[position]["time_seconds"]))

                        if len(times) != len(years):
                            raise ValueError(
                                f"Missing edition for {distance} km, {sex}, {label}"
                            )

                        writer.writerow([
                            distance,
                            sex,
                            position + 1,
                            label,
                            len(times),
                            statistics.median(times),
                            ", ".join(sorted(years)),
                        ])
    print(f"Wrote {OUTPUT}")
    print(f"Wrote {summary}")


if __name__ == "__main__":
    main()
