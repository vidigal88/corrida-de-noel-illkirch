"""Summarize and chart finishing times by age category, sex and race."""

import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from chart_axes import clock
from race_distances import RACE_NAMES

DATA = Path("data/processed")
CATEGORIES = ["MI", "CA", "JU", "ES", "SE"] + [f"M{i}" for i in range(11)]
YEARS = range(2021, 2026)


def main():
    groups = defaultdict(list)
    excluded = defaultdict(int)
    with (DATA / "results.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if not row["rank"].isdigit() or int(row["race_date"][:4]) not in YEARS:
                continue
            key = row["race_date"], row["distance_km"], row["sex"], row["age_category"]
            if row["sex"] in {"F", "M"} and row["age_category"] in CATEGORIES and row["time_seconds"]:
                groups[key].append(Decimal(row["time_seconds"]))
            else:
                excluded[row["race_date"], row["distance_km"]] += 1

    with (DATA / "age_time_by_edition.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["race_date", "distance_km", "sex", "age_category", "valid_times",
                         "median_seconds", "min_seconds", "max_seconds"])
        for key, times in sorted(groups.items()):
            writer.writerow([*key, len(times), median(times), min(times), max(times)])

    fig, axes = plt.subplots(3, 2, figsize=(15, 15), layout="constrained")
    fig.suptitle("Finishing times by age category · 2025", fontsize=20, weight="bold")
    for row_axes, km in zip(axes, RACE_NAMES):
        for ax, sex in zip(row_axes, ("F", "M")):
            present = [(cat, groups["2025-12-07", km, sex, cat]) for cat in CATEGORIES
                       if groups.get(("2025-12-07", km, sex, cat))]
            data = [[float(v) for v in values] for _, values in present]
            boxes = ax.boxplot(data, orientation="horizontal", patch_artist=True, showfliers=True,
                               medianprops={"color": "#a82424", "linewidth": 2},
                               flierprops={"markersize": 2, "alpha": .35})
            for box in boxes["boxes"]:
                box.set(facecolor="#b6dcd5" if sex == "F" else "#eac7a9", edgecolor="#50615e")
            ax.set_yticks(range(1, len(present) + 1),
                          labels=[f"{cat}  n={len(values)}  median {clock(median(values))}" for cat, values in present])
            ax.invert_yaxis()
            ax.set_title(f"{RACE_NAMES[km]} · {'Women' if sex == 'F' else 'Men'}", loc="left", weight="bold")
            ax.xaxis.set_major_formatter(FuncFormatter(clock))
            ax.grid(axis="x", alpha=.2)
            ax.set_xlabel("Finishing time")
            ax.spines[["top", "right"]].set_visible(False)
    fig.savefig("age-time-distributions-2025.png", dpi=170)
    plt.close(fig)

    print("Excluded ranked records with missing sex, category or valid time:", dict(excluded))
    print("Wrote age_time_by_edition.csv and age-time-distributions-2025.png.")


if __name__ == "__main__":
    main()
