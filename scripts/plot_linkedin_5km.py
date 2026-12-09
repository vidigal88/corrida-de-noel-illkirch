"""Draw the French LinkedIn figure from the men's 5 km results."""

import csv
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from chart_axes import clock, plot_editions

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"


def main():
    with (DATA / "podiums.csv").open(encoding="utf-8", newline="") as stream:
        podium = {date.fromisoformat(r["race_date"]): float(r["time_seconds"])
                  for r in csv.DictReader(stream)
                  if r["distance_km"] == "5" and r["sex"] == "M" and r["sex_position"] == "3"}
    with (DATA / "25min_5km.csv").open(encoding="utf-8", newline="") as stream:
        faster = {date.fromisoformat(r["race_date"]): 100 * int(r["faster_than_25min"]) / int(r["finishers_with_valid_time"])
                  for r in csv.DictReader(stream) if r["group"] == "sex" and r["sex"] == "M"}
    if podium.keys() != faster.keys():
        raise ValueError("The two series cover different race dates.")

    fig, axes = plt.subplots(2, 1, figsize=(7.8, 7.5), sharex=True)
    fig.subplots_adjust(left=.14, right=.95, top=.79, bottom=.14, hspace=.55)
    fig.text(.07, .94, "Le 5 km masculin à Illkirch", fontsize=24, weight="bold")
    fig.text(.07, .885, f"Corrida de Noël  ·  {len(podium)} éditions de {min(podium).year} à {max(podium).year}", fontsize=14)
    for ax, series, title, color, fmt in (
        (axes[0], podium, "Temps du troisième homme", "#00675e", clock),
        (axes[1], faster, "Part des hommes en moins de 25 minutes", "#8c4423",
         lambda y: f"{y:.0f} %"),
    ):
        plot_editions(ax, series.items(), color=color, marker="o", markersize=5, linewidth=1.8)
        ax.set_title(title, fontsize=15, loc="left", pad=10, weight="bold")
        ax.yaxis.set_major_formatter(FuncFormatter(lambda y, pos, f=fmt: f(y)))
        ax.grid(axis="y", alpha=.2)
        ax.spines[["right", "top"]].set_visible(False)
        ax.margins(x=.06, y=.28)
        for day in (min(series), max(series)):
            ax.annotate(fmt(series[day]), (day, series[day]), xytext=(0, 9),
                        textcoords="offset points", ha="center", color=color, weight="bold")
    years = (2009, 2013, 2017, 2021, 2025)
    axes[1].set_xticks([date(y, 12, 1) for y in years], labels=years)
    fig.text(.07, .045, "Source : classements de la Corrida de Noël d’Illkirch.", fontsize=11)
    fig.savefig(ROOT / "illkirch-5km-hommes-linkedin.png", dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
