"""Compare the sex and age-category composition of ranked fields on shared race dates."""

import csv
from collections import Counter, defaultdict
from datetime import date
from itertools import combinations
from math import comb
from pathlib import Path
from statistics import mean, median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

from chart_axes import plot_editions, year_ticks
from race_distances import RACE_NAMES

DATA = Path("data/processed")


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def womens_chart(shares):
    fig, ax = plt.subplots(figsize=(10.5, 5))
    fig.subplots_adjust(left=.085, right=.78, top=.88, bottom=.16)
    ax.set_title("Women among ranked finishers of all ages, 2001–2025", loc="left", weight="bold", fontsize=17)
    ax.axhline(50, color="#c62228", linestyle=(0, (6, 3)), linewidth=2.2, zorder=1.8)
    ax.text(.015, 52, "50% · equal numbers of women and men", color="#a51b21", weight="bold",
            transform=ax.get_yaxis_transform(), fontsize=9)
    for km, color in zip(RACE_NAMES, ("#00796e", "#985024", "#6554a4")):
        points = sorted((date.fromisoformat(d), s["women"]) for (d, dist), s in shares.items() if dist == km)
        plot_editions(ax, points, marker="o", markersize=4, color=color)
        day, value = points[-1]
        ax.annotate(f"{RACE_NAMES[km]} · {day.year} · {value:.1f}%", (day, value),
                    xytext=(8, 0), textcoords="offset points", va="center", color=color, weight="bold")
    year_ticks(ax, [date.fromisoformat(d) for d, _ in shares])
    ax.set(ylim=(0, 65), xlabel="Race date", ylabel="Women (% of finishers)")
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=.18)
    fig.text(.085, .015, "Each percentage is women divided by women and men combined. All ages are included.", fontsize=9)
    fig.savefig(DATA / "demography_by_edition.png", dpi=180)
    plt.close(fig)


def main():
    categories = Counter()
    with (DATA / "results.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["rank"].isdigit():
                categories[row["race_date"], row["distance_km"], row["sex"], row["age_category"]] += 1
    published = {(r["race_date"], r["distance_km"], r["sex"], r["age_category"]): int(r["finishers"])
                 for r in read("race_categories.csv")}
    if categories != published:
        raise ValueError("Category counts differ from the ranked results")

    counts = defaultdict(Counter)
    for (day, km, sex, category), n in categories.items():
        group = counts[day, km]
        group["finishers"] += n
        group["known_sex"] += n * (sex in {"F", "M"})
        group["women"] += n * (sex == "F")
        group["known_category"] += n * bool(category)
        group["junior_or_younger"] += n * (category in {"MI", "CA", "CADET", "CADETTE", "JU", "JUNIOR"})
        group["espoirs"] += n * (category in {"ES", "ESPOIR"})
        group["seniors"] += n * (category in {"SE", "SENIOR"})
        group["modern_masters"] += n * (category.startswith("M") and category[1:].isdigit())
    for row in read("race_comparison.csv"):
        c = counts[row["race_date"], row["distance_km"]]
        if (c["women"], c["known_sex"] - c["women"], c["finishers"]) != tuple(
                int(row[k]) for k in ("women", "men", "finishers")):
            raise ValueError("Sex counts differ from the race summary")

    shares = {}
    extra = ["junior_or_younger", "seniors", "modern_masters"]
    with (DATA / "demography_by_edition.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["race_date", "distance_km", "finishers", "women", "known_sex",
                         "women_pct", "espoirs", "known_category", "espoirs_pct", *extra])
        for key, c in sorted(counts.items()):
            w, e = 100 * c["women"] / c["known_sex"], 100 * c["espoirs"] / c["known_category"]
            shares[key] = {"women": w, "espoirs": e}
            writer.writerow([*key, c["finishers"], c["women"], c["known_sex"], round(w, 4),
                             c["espoirs"], c["known_category"], round(e, 4), *(c[k] for k in extra)])
    womens_chart(shares)

    # A date supplies one paired difference per measure, irrespective of field size.
    for a, b in combinations(RACE_NAMES, 2):
        dates = sorted(day for day, km in counts if km == a and (day, b) in counts)
        for metric in ("women", "espoirs"):
            gaps = [shares[d, a][metric] - shares[d, b][metric] for d in dates]
            pos, neg = sum(g > 0 for g in gaps), sum(g < 0 for g in gaps)
            n = pos + neg
            p = min(1, 2 * sum(comb(n, k) for k in range(min(pos, neg) + 1)) / 2**n)
            print(f"{RACE_NAMES[a]} minus {RACE_NAMES[b]}, {metric}: positive {pos}/{len(gaps)}, "
                  f"mean {mean(gaps):.2f} pp, median {median(gaps):.2f} pp, "
                  f"sign-test p={p:.7f}, adjusted p={min(1, 6*p):.7f}")


if __name__ == "__main__":
    main()
