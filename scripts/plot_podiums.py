"""Chart changes in median podium times across the selected editions."""

import csv
from decimal import Decimal
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

INPUT = Path("data/processed/podium_period_medians.csv")
OUTPUT = Path("podium-times-comparison.png")


def clock(seconds):
    seconds = Decimal(seconds)
    hours = int(seconds // 3600)
    minutes = int((seconds - hours * 3600) // 60)
    remainder = seconds - hours * 3600 - minutes * 60
    second_text = f"{int(remainder):02}" if remainder == int(remainder) else f"{remainder:05.2f}"
    return f"{hours}:{minutes:02}:{second_text}" if hours else f"{minutes}:{second_text}"


def main():
    with INPUT.open(encoding="utf-8", newline="") as stream:
        values = {(r["distance_km"], r["sex"], int(r["sex_position"]), r["period"]):
                  Decimal(r["median_seconds"]) for r in csv.DictReader(stream)}

    fig = plt.figure(figsize=(14, 14.5), facecolor="#f7f6f2")
    ax = fig.add_axes([0.06, 0.13, 0.90, 0.65])
    ax.set_facecolor("#f7f6f2")
    ax.set_xlim(-415, 105)
    ax.set_ylim(-7.4, 15.1)
    ax.axis("off")
    fig.text(0.06, 0.96, "CORRIDA DE NOËL · ILLKIRCH", fontsize=12, weight="bold", color="#006e69")
    fig.text(0.06, 0.912, "Are the podiums getting faster?", fontsize=25, weight="bold", color="#142d34")
    fig.text(0.06, 0.878, "Median adult-category time at each place, by distance and recorded sex",
             fontsize=13, color="#324c54")
    fig.text(0.06, 0.842, "Earlier  2017, 2018, 2019     |     Recent  2023, 2024, 2025",
             fontsize=11, color="#324c54")
    ax.text(-405, 14.65, "DISTANCE / GROUP", weight="bold", fontsize=10, color="#425a61")
    ax.text(-205, 14.65, "EARLIER", ha="center", weight="bold", fontsize=10, color="#425a61")
    ax.text(-125, 14.65, "RECENT", ha="center", weight="bold", fontsize=10, color="#425a61")
    ax.text(35, 14.65, "CHANGE IN TIME", ha="center", weight="bold", fontsize=10, color="#425a61")
    ax.axvline(0, ymin=0.01, ymax=0.91, color="#9eaaa9", lw=1)
    groups = [
        ("5", "F", "5 km · Women"),
        ("5", "M", "5 km · Men"),
        ("10", "F", "10 km · Women"),
        ("10", "M", "10 km · Men"),
        ("21", "F", "Half marathon · Women"),
        ("21", "M", "Half marathon · Men"),
    ]
    for index, (distance, sex, title) in enumerate(groups):
        top = 13.65 - index * 3.5
        ax.text(-405, top, title, fontsize=13, weight="bold", color="#142d34", va="center")
        for place in range(1, 4):
            y = top - 0.65 - (place - 1) * 0.76
            earlier = values[(distance, sex, place, "shared_early")]
            recent = values[(distance, sex, place, "shared_recent")]
            change = recent - earlier
            color = "#00796e" if change < 0 else "#bd5b35" if change > 0 else "#6c7d80"
            ax.text(-395, y, f"{place}{'st' if place == 1 else 'nd' if place == 2 else 'rd'}", fontsize=11, color="#324c54", va="center")
            ax.text(-205, y, clock(earlier), ha="center", va="center", fontsize=11, color="#142d34")
            ax.text(-125, y, clock(recent), ha="center", va="center", fontsize=11, weight="bold", color="#142d34")
            # Move the visual change scale to the right of the values.
            width = float(change) * 0.27
            ax.barh(y, width, left=0, height=0.31, color=color)
            ax.text(width + 4 if change >= 0 else width - 4, y, f"{float(change):+.2f} s".replace(".00", ""),
                    ha="left" if change >= 0 else "right", va="center", fontsize=10, color=color, weight="bold")
    fig.text(0.06, 0.076, "Negative change means a faster recent median. Each median uses three race editions.",
             fontsize=10.5, color="#324c54")
    fig.text(0.06, 0.048, "Source: Le-Sportif results · Ranked finishers · Published times · See STUDY.md for methods",
             fontsize=10, color="#587078")
    fig.savefig(OUTPUT, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
