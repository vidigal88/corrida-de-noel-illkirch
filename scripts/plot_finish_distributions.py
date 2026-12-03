"""Plot 2025 finish-time distributions for the three adult-category fields."""

import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator, PercentFormatter

from adult_cohort import confirmed_adult

INPUT = Path("data/processed/results.csv")
OUTPUT = Path("finish-time-distributions-2025.png")
RACES = (
    ("5", "5 km", 1500, 300, "#00796e"),
    ("10", "10 km", 3000, 300, "#ad532d"),
    ("21", "Half marathon", Decimal("6329.25"), 600, "#6554a4"),
)


def clock(value, _position=None, force_hours=False):
    hours, remainder = divmod(value, 3600)
    minutes, seconds = divmod(remainder, 60)
    if seconds == int(seconds):
        second_text = f"{int(seconds):02}"
    else:
        second_text = f"{seconds:05.2f}".rstrip("0").rstrip(".")
    if hours or force_hours:
        return f"{int(hours)}:{int(minutes):02}:{second_text}"
    return f"{int(minutes)}:{second_text}"


def main():
    times = defaultdict(list)
    with INPUT.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if (row["race_date"] == "2025-12-07" and row["rank"].isdigit()
                    and row["time_seconds"] and confirmed_adult(row)):
                times[row["distance_km"]].append(float(row["time_seconds"]))

    fig, axes = plt.subplots(3, 1, figsize=(10, 9.5), layout="constrained")
    fig.suptitle("How long did finishers take in 2025?", fontsize=18, weight="bold")
    for ax, (km, label, target, width, color) in zip(axes, RACES):
        values = times[km]
        bins = list(range(0, (int(max(values)) // width + 2) * width, width))
        ax.hist(values, bins=bins, weights=[1 / len(values)] * len(values),
                color=color, edgecolor="white", alpha=0.88)
        ax.axvline(float(target), color="#1c2b33", linestyle="--", linewidth=1.5,
                   label=f"5 min/km · {clock(float(target), force_hours=km == '21')}")
        ax.axvline(median(values), color="#cc3e38", linewidth=1.5,
                   label=f"Median · {clock(median(values), force_hours=km == '21')}")
        ax.set_title(f"{label}  ·  {len(values):,} valid adult times", loc="left", weight="bold")
        ax.set_ylabel("Finishers")
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda value, pos, distance=km: clock(value, pos, force_hours=distance == "21")))
        ax.set_xlabel("Finishing time (h:mm:ss)" if km == "21" else "Finishing time (min:sec or h:mm:ss)")
        ax.xaxis.set_major_locator(MultipleLocator(1800 if km == "21" else 1200 if km == "10" else 600))
        ax.set_xlim(0, bins[-1])
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.2)
        ax.legend(frameon=False, fontsize=9)
    fig.savefig(OUTPUT, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
