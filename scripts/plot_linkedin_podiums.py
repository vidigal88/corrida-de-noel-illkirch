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
from matplotlib.ticker import FuncFormatter, MultipleLocator, PercentFormatter

from chart_axes import clock, plot_editions, year_ticks
from analyze_field_trends import TARGET_FILES

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "linkedin/podiums"
DISTANCES = {"5": "5 km", "10": "10 km", "21": "Semi-marathon"}
SEXES = {"F": "Femmes", "M": "Hommes"}
STYLES = [("1ʳᵉ place", "#00786e", "o"), ("2ᵉ place", "#626782", "s"),
          ("3ᵉ place", "#b94923", "^")]
INK = "#182f3a"
PAPER = "#fffdf8"


def draw_panel(ax, groups, km, sex):
    for place, (_, color, marker) in enumerate(STYLES, 1):
        plot_editions(ax, groups[km, sex, place], color=color, marker=marker,
                      markersize=3, linewidth=1.5)
    thirds = sorted(groups[km, sex, 3])
    best = min(t for _, t in thirds)
    best_dates = [d for d, t in thirds if t == best]
    ax.scatter(best_dates, [best] * len(best_dates), s=105, facecolors="none",
               edgecolors=STYLES[2][1], linewidth=1.3, zorder=5)
    years = ", ".join(str(d.year) for d in best_dates)
    title = f"{DISTANCES[km]} femmes" if sex == "F" else f"{DISTANCES[km]} hommes"
    ax.set_title(f"{title}\n3ᵉ en {clock(best)} ({years})", loc="left",
                 fontsize=12, weight="bold", color=INK, pad=8)
    first, last = thirds[0][0].year, thirds[-1][0].year
    step = 8 if km == "10" else 4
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


def slide_header(title, subtitle, styles):
    fig = plt.figure(figsize=(9, 10), facecolor=PAPER)
    fig.text(.07, .947, "Corrida de Noël d’Illkirch", fontsize=15, color=INK)
    fig.text(.07, .905, title, va="top", fontsize=24, weight="bold", color=INK)
    fig.text(.07, .845, subtitle, fontsize=14, color=INK)
    handles = [Line2D([], [], color=c, marker=m, label=l) for l, c, m in styles]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(.064, .832),
               frameon=False, ncol=len(styles), fontsize=12, borderaxespad=0)
    fig.text(.07, .021, "Source : classements de la Corrida de Noël d’Illkirch, jusqu’en 2025.",
             fontsize=10, color=INK)
    return fig


def podium_slide(groups):
    fig = slide_header("Les podiums sur trois distances",
                       "5 km depuis 2009, 10 km depuis 2001, semi-marathon depuis 2017", STYLES)
    axes = fig.subplots(3, 2)
    fig.subplots_adjust(left=.095, right=.97, top=.735, bottom=.105, wspace=.34, hspace=.65)
    for row, km in zip(axes, DISTANCES):
        for ax, sex in zip(row, SEXES):
            draw_panel(ax, groups, km, sex)
    fig.text(.07, .045, "Le cercle repère le meilleur chrono à la troisième place dans chaque série.",
             fontsize=12, color=INK)
    return fig


def pace_slide():
    styles = [("Femmes", "#00786e", "o"), ("Hommes", "#626782", "s")]
    fig = slide_header("Où se situe-t-on à 5 min/km ?",
                       "Plus le pourcentage est bas, plus on se rapproche de la tête du classement.", styles)
    axes = fig.subplots(3, 1, sharey=True)
    fig.subplots_adjust(left=.12, right=.83, top=.744, bottom=.13, hspace=.70)
    for km, ax, target in zip(DISTANCES, axes, ("25 min", "50 min", "1 h 45 min 29,25 s")):
        series = defaultdict(list)
        with (ROOT / "data/processed" / TARGET_FILES[km]).open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                if row["group"] == "sex" and row["sex"] in SEXES:
                    series[row["sex"]].append((date.fromisoformat(row["race_date"]), float(row["top_percentile"])))
        for sex, (label, color, marker) in zip(SEXES, styles):
            points = sorted(series[sex])
            plot_editions(ax, points, color=color, marker=marker, markersize=4, linewidth=1.6)
            day, value = points[-1]
            ax.annotate(f"{value:.0f} %", (day, value), xytext=(8, 0), textcoords="offset points",
                        fontsize=12, va="center", color=color, weight="bold")
        year_ticks(ax, [d for points in series.values() for d, _ in points])
        ax.set_title(f"{DISTANCES[km]} en {target}", loc="left", fontsize=15, weight="bold", color=INK)
        ax.set_ylim(0, 90)
        ax.set_yticks([0, 25, 50, 75])
        ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
        ax.set_facecolor(PAPER)
        ax.grid(axis="y", alpha=.17)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#aebbb8")
        ax.tick_params(length=0, pad=4, labelsize=10, colors=INK)
    fig.text(.07, .065, "Part des arrivants du même sexe devant le chrono de référence. Les ex æquo comptent pour moitié.",
             fontsize=10, color=INK)
    fig.text(.07, .045, "Chronos calculés sur les distances standard (21,0975 km pour le semi-marathon).",
             fontsize=10, color=INK)
    return fig


def main():
    groups = defaultdict(list)
    with (ROOT / "data/processed/podiums.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = row["distance_km"], row["sex"], int(row["sex_position"])
            groups[key].append((date.fromisoformat(row["race_date"]), float(row["time_seconds"])))
    OUT.mkdir(parents=True, exist_ok=True)
    metadata = {"Title": "Podiums et classement à 5 min/km à Illkirch", "CreationDate": None}
    with PdfPages(OUT / "podiums-illkirch.fr.pdf", metadata=metadata) as pdf:
        for fig, filename in [(podium_slide(groups), "01-podiums-trois-distances.png"),
                              (pace_slide(), "02-classement-5min-km.png")]:
            fig.savefig(OUT / filename, dpi=180)
            pdf.savefig(fig)
            plt.close(fig)


if __name__ == "__main__":
    main()
