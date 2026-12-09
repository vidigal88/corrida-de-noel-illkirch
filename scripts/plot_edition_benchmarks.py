"""Show placement at 5:00/km, median times and the fastest-5% cutoff at every recorded edition."""

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator, PercentFormatter

from chart_axes import clock, plot_editions, year_ticks
from race_distances import RACE_NAMES

DATA = Path("data/processed")
COLORS = ("#00796e", "#985024", "#6554a4")


def main():
    placements = defaultdict(list)
    with (DATA / "race_comparison.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            placements[row["distance_km"]].append(
                (date.fromisoformat(row["race_date"]), float(row["top_percentile"])))
    times = defaultdict(list)
    for metric, filename, column in (
        ("cutoff", "fastest_five_by_sex.csv", "time_seconds"),
        ("median", "median_times_by_sex.csv", "median_seconds"),
    ):
        with (DATA / filename).open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                times[metric, row["distance_km"], row["sex"]].append(
                    (date.fromisoformat(row["race_date"]), float(row[column])))

    for metric, title, caption, output in (
        ("median", "Median finishing times by race edition",
         "Each point is the middle finishing time for women or men in that race. Lower times are faster.",
         "median-finishing-times-by-edition.png"),
        ("placement", "Where did 5:00/km place a runner?", "Lower percentages mean a place closer to the front.",
         "pace-placement-by-edition.png"),
        ("cutoff", "What time qualified for the fastest 5%?",
         "Each line uses the timed finishers of one sex. A lower cutoff required a faster run.",
         "fastest-five-percent-by-edition.png"),
    ):
        fig, axes = plt.subplots(3, 1, figsize=(9.5, 7.8))
        fig.subplots_adjust(left=.13, right=.965, top=.84, bottom=.08, hspace=.7)
        fig.text(.13, .952, title, weight="bold", fontsize=18)
        fig.text(.13, .91, caption, fontsize=11)
        for ax, (km, label), color in zip(axes, RACE_NAMES.items(), COLORS):
            if metric == "placement":
                points = sorted(placements[km])
                dates = [d for d, _ in points]
                plot_editions(ax, points, color=color, marker="o", markersize=4, linewidth=1.5)
                ax.set_ylim(0, 80)
                ax.set_yticks([0, 20, 40, 60, 80])
                ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
                start, end = [f"top {v:.1f}%" for _, v in (points[0], points[-1])]
                panel_title = f"{label}    ·    {dates[0].year}: {start}    →    {dates[-1].year}: {end}"
            else:
                dates = []
                for sex, name, line_color, marker in (
                    ("F", "Women", "#00796e", "o"), ("M", "Men", "#985024", "^")
                ):
                    points = times[metric, km, sex]
                    plot_editions(ax, points, color=line_color, marker=marker, markersize=4, label=name)
                    dates.extend(day for day, _ in points)
                if ax is axes[0]:
                    ax.legend(loc="lower right", bbox_to_anchor=(1, 1), ncol=2, frameon=False)
                ax.yaxis.set_major_formatter(FuncFormatter(clock))
                ax.yaxis.set_major_locator(MaxNLocator(nbins=4, steps=[1, 2, 3, 5, 6, 10]))
                panel_title = f"{label}    ·    {min(dates).year}–{max(dates).year}"
            year_ticks(ax, dates)
            ax.set_title(panel_title, fontsize=11, loc="left", weight="bold")
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="y", alpha=.2)
        fig.text(.13, .02, "Points show actual race dates, including February and December 2016. Gaps indicate missing editions.", fontsize=9)
        fig.savefig(output, dpi=180)
        plt.close(fig)


if __name__ == "__main__":
    main()
