"""Generate two French chart slides and their LinkedIn document from the podium results."""

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, MultipleLocator

from chart_axes import clock, plot_editions

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "linkedin/podiums"
DISTANCES = {"5": "5 km", "10": "10 km", "21": "Semi-marathon"}
SEXES = {"F": "Femmes", "M": "Hommes"}
STYLES = [("1ʳᵉ place", "#00786e", "o"), ("2ᵉ place", "#626782", "s"),
          ("3ᵉ place", "#b94923", "^")]
INK = "#182f3a"
PAPER = "#fffdf8"


def draw_panel(ax, groups, km, sex, compact):
    for place, (_, color, marker) in enumerate(STYLES, 1):
        plot_editions(ax, groups[km, sex, place], color=color, marker=marker,
                      markersize=3 if compact else 4, linewidth=1.5)
    thirds = sorted(groups[km, sex, 3])
    best = min(t for _, t in thirds)
    best_dates = [d for d, t in thirds if t == best]
    ax.scatter(best_dates, [best] * len(best_dates), s=105, facecolors="none",
               edgecolors=STYLES[2][1], linewidth=1.3, zorder=5)
    years = ", ".join(str(d.year) for d in best_dates)
    title = f"{DISTANCES[km]} femmes" if sex == "F" else f"{DISTANCES[km]} hommes"
    separator = "\n" if compact else "   "
    ax.set_title(f"{title}{separator}3ᵉ en {clock(best)} ({years})", loc="left",
                 fontsize=12 if compact else 15, weight="bold", color=INK, pad=8)
    first, last = thirds[0][0].year, thirds[-1][0].year
    step = 8 if compact and km == "10" else 4
    ticks = sorted({*range(first, last + 1, step), last})
    ax.set_xticks([date(y, 12, 1) for y in ticks], labels=ticks)
    ax.yaxis.set_major_formatter(FuncFormatter(clock))
    # Whole-minute tick marks for short races, five-minute marks for the half.
    ax.yaxis.set_major_locator(MultipleLocator(300 if km == "21" else 120 if km == "10" else 60))
    ax.set_facecolor(PAPER)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#aebbb8")
    ax.grid(axis="y", alpha=.17)
    ax.tick_params(length=0, pad=4, labelsize=10, colors=INK)
    ax.margins(x=.04, y=.15)


def slide(groups, overview):
    fig = plt.figure(figsize=(9, 10), facecolor=PAPER)
    fig.text(.07, .947, "Corrida de Noël d’Illkirch", fontsize=15, color=INK)
    title = "Les podiums sur trois distances" if overview else "En 2001, 30 min sur 10 km\nne suffisaient pas pour le podium masculin"
    fig.text(.07, .905, title, va="top", fontsize=24, weight="bold", color=INK)
    subtitle = ("5 km depuis 2009, 10 km depuis 2001, semi-marathon depuis 2017"
                if overview else "24 éditions du 10 km entre 2001 et 2025")
    fig.text(.07, .845 if overview else .797, subtitle, fontsize=14, color=INK)
    handles = [Line2D([], [], color=c, marker=m, label=l) for l, c, m in STYLES]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(.064, .832 if overview else .782),
               frameon=False, ncol=3, fontsize=12, borderaxespad=0)
    if overview:
        axes = fig.subplots(3, 2)
        fig.subplots_adjust(left=.095, right=.97, top=.735, bottom=.105, wspace=.34, hspace=.65)
        for row, km in zip(axes, DISTANCES):
            for ax, sex in zip(row, SEXES):
                draw_panel(ax, groups, km, sex, True)
    else:
        axes = fig.subplots(2, 1)
        fig.subplots_adjust(left=.105, right=.956, top=.69, bottom=.11, hspace=.58)
        for sex, ax in zip(("M", "F"), axes):
            draw_panel(ax, groups, "10", sex, False)
    fig.text(.07, .045, "Le cercle repère le meilleur chrono à la troisième place dans chaque série.",
             fontsize=12, color=INK)
    fig.text(.07, .021, "Source : classements de la Corrida de Noël d’Illkirch, jusqu’en 2025.",
             fontsize=10, color=INK)
    return fig


def main():
    groups = defaultdict(list)
    with (ROOT / "data/processed/podiums.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = row["distance_km"], row["sex"], int(row["sex_position"])
            groups[key].append((date.fromisoformat(row["race_date"]), float(row["time_seconds"])))
    OUT.mkdir(parents=True, exist_ok=True)
    metadata = {"Title": "Les podiums de la Corrida de Noël d’Illkirch", "CreationDate": None}
    with PdfPages(OUT / "podiums-illkirch.fr.pdf", metadata=metadata) as pdf:
        for overview, filename in [(False, "01-podiums-10-km.png"), (True, "02-podiums-trois-distances.png")]:
            fig = slide(groups, overview)
            fig.savefig(OUT / filename, dpi=180)
            pdf.savefig(fig)
            plt.close(fig)


if __name__ == "__main__":
    main()
