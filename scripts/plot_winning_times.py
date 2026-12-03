"""Plot the first ranked woman and man at each published 5 km and 10 km race."""

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

ROOT = Path(__file__).resolve().parents[1]
PODIUMS = ROOT / "data/processed/podiums.csv"
OUTPUT = ROOT / "winning-times-by-edition.png"


def clock(seconds, _=None):
    minutes, remainder = divmod(round(seconds), 60)
    return f"{minutes}:{remainder:02d}"


def main():
    winners = defaultdict(list)
    with PODIUMS.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["sex_position"] == "1":
                key = (row["distance_km"], row["sex"])
                winners[key].append((date.fromisoformat(row["race_date"]), float(row["time_seconds"])))

    fig, axes = plt.subplots(3, 1, figsize=(10, 10), sharex=True)
    fig.subplots_adjust(left=.10, right=.89, top=.82, bottom=.16, hspace=.45)
    fig.text(.10, .95, "Winning times at the Corrida de Noël", fontsize=23, weight="bold")
    fig.text(.10, .90, "Illkirch-Graffenstaden  ·  First ranked adult in each sex group. Lower times are faster.", fontsize=12)
    for ax, distance in zip(axes, ("5", "10", "21")):
        for sex, label, color, marker in (("F", "Women", "#006e68", "o"), ("M", "Men", "#a4461b", "s")):
            points = sorted(winners[distance, sex])
            dates, times = zip(*points)
            # Break the line across a missing calendar year, but retain the deferred 2015 edition.
            segments = []
            for i, (day, seconds) in enumerate(points):
                if i and day.year > dates[i-1].year + 1 and day != date(2016, 2, 14):
                    segments.append((day, float("nan")))
                segments.append((day, seconds))
            ax.plot(*zip(*segments), color=color, marker=marker, markersize=4, linewidth=1.6)
            ax.annotate(f"{label}\n{clock(times[-1])}", (dates[-1], times[-1]),
                        xytext=(8, 8 if sex == "F" else -8), textcoords="offset points", va="center", color=color, fontsize=10)
        ax.set_title(f"{'Half marathon' if distance == '21' else distance + ' km'}   ·   {len(dates)} editions   ·   {dates[0].year}–{dates[-1].year}",
                     loc="left", fontsize=13, weight="bold")
        ax.yaxis.set_major_locator(MultipleLocator(300 if distance == "21" else 120))
        ax.yaxis.set_major_formatter(FuncFormatter(clock))
        ax.set_ylabel("Time (min:sec)")
        ax.grid(axis="y", alpha=.22)
        ax.spines[["top", "right"]].set_visible(False)
        ax.margins(y=.16)
    years = range(2001, 2026, 3)
    axes[-1].set_xticks([date(y, 12, 1) for y in years], labels=list(years))
    axes[-1].set_xlim(date(2001, 6, 1), date(2026, 2, 1))
    fig.text(.10, .072, "The postponed 2015 edition ran in February 2016. The next edition ran in December 2016.", fontsize=10)
    fig.text(.10, .042, "Source: Le-Sportif published rankings. Each distance has its own time scale.", fontsize=10)
    fig.savefig(OUTPUT, dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
