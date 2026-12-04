"""Show first-, second- and third-place times at every edition, by distance and sex."""

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

from chart_axes import clock, plot_editions, year_ticks
from race_distances import RACE_NAMES

INPUT = Path("data/processed/podiums.csv")
OUTPUT = Path("podium-times-comparison.png")


def main():
    groups = defaultdict(list)
    with INPUT.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            groups[row["distance_km"], row["sex"], int(row["sex_position"])].append(
                (date.fromisoformat(row["race_date"]), float(row["time_seconds"])))
    fig, axes = plt.subplots(3, 2, figsize=(13, 9.5))
    fig.subplots_adjust(left=.085, right=.985, bottom=.08, top=.86, hspace=.66, wspace=.23)
    fig.text(.085, .957, "What time earned a podium place?", weight="bold", fontsize=20)
    fig.text(.085, .92, "Each point is a published time. The ring marks the fastest third-place finish in each panel.", fontsize=11)
    styles = [("1st", "#087f78", "o"), ("2nd", "#565d80", "s"), ("3rd", "#b05224", "^")]
    for pair, km in zip(axes, RACE_NAMES):
        for ax, (sex, label) in zip(pair, (("F", "Women"), ("M", "Men"))):
            for place, (name, color, marker) in enumerate(styles, start=1):
                points = groups[km, sex, place]
                plot_editions(ax, points, label=name, color=color, marker=marker, markersize=3.5,
                              linewidth=1.4 if place == 3 else 1)
            thirds = groups[km, sex, 3]
            best = min(t for _, t in thirds)
            days = [d for d, t in thirds if t == best]
            ax.scatter(days, [best] * len(days), s=120, facecolor="none", edgecolor="#a44419", zorder=5)
            years = ", ".join(str(d.year) for d in sorted(days))
            ax.set_title(f"{RACE_NAMES[km]} · {label}\nFastest third place: {clock(best)} ({years})",
                         loc="left", fontsize=11, linespacing=1.5)
            year_ticks(ax, [d for d, _ in thirds])
            ax.yaxis.set_major_locator(MaxNLocator(nbins=4, steps=[1, 2, 3, 5, 6, 10]))
            ax.yaxis.set_major_formatter(FuncFormatter(clock))
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="y", alpha=.2)
            ax.margins(y=.16)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", bbox_to_anchor=(.982, .975), ncol=3, frameon=False)
    fig.text(.085, .025, "Each panel uses its own time scale. Lower is faster. Dates distinguish the two editions held in 2016.", fontsize=10)
    fig.savefig(OUTPUT, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
