"""Audit the demographic summaries and compare editions of the Illkirch races."""

import csv
from collections import Counter, defaultdict
from datetime import date
from itertools import combinations
from math import comb
from pathlib import Path
from statistics import median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from adult_cohort import confirmed_adult

DATA = Path("data/processed")
RESULTS = Path("data/processed/results.csv")
ESPOIRS = {"ES", "ESPOIR"}
EARLY = {2009, 2011, 2012, 2013, 2014}
RECENT = set(range(2021, 2026))


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    categories = Counter()
    with RESULTS.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if confirmed_adult(row) and row["rank"].isdigit():
                key = (
                    row["race_date"],
                    int(row["distance_km"]),
                    row["sex"],
                    row["age_category"],
                )
                categories[key] += 1
    published = Counter()
    for row in read("race_categories.csv"):
        published[row["race_date"], int(row["distance_km"]), row["sex"], row["age_category"]] += int(row["finishers"])
    if published != categories:
        raise ValueError("Category counts differ from the ranked results")

    counts = defaultdict(Counter)
    for (day, km, sex, category), n in categories.items():
        group = counts[day, km]
        group["finishers"] += n
        group["known_sex"] += n * (sex in {"F", "M"})
        group["women"] += n * (sex == "F")
        group["known_category"] += n * bool(category)
        group["espoirs"] += n * (category in ESPOIRS)
        group["senior"] += n * (category in {"SE", "SENIOR"})
        group["modern_masters"] += n * (category.startswith("M") and category[1:].isdigit())

    metrics = {"women": "known_sex", "espoirs": "known_category"}
    for row in read("race_comparison.csv"):
        c = counts[row["race_date"], int(row["distance_km"])]
        if (c["women"], c["known_sex"] - c["women"], c["finishers"]) != tuple(
            int(row[k]) for k in ("women", "men", "finishers")
        ):
            raise ValueError("Sex counts differ from the race summary")

    shares = {}
    with (DATA / "demography_by_edition.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["race_date", "distance_km", "finishers", "women", "known_sex",
                         "women_pct", "espoirs", "known_category", "espoirs_pct"])
        for key, c in sorted(counts.items()):
            shares[key] = {m: 100 * c[m] / c[den] for m, den in metrics.items()}
            writer.writerow([*key, c["finishers"], c["women"], c["known_sex"],
                             round(shares[key]["women"], 4), c["espoirs"], c["known_category"],
                             round(shares[key]["espoirs"], 4)])

    fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True, layout="constrained")
    for ax, (metric, title) in zip(axes, (("women", "Women among finishers with recorded sex"),
                                         ("espoirs", "Espoirs among retained adults"))):
        for km, color in ((5, "#00796e"), (10, "#ad532d"), (21, "#6554a4")):
            series = sorted((date.fromisoformat(d), s[metric]) for (d, dist), s in shares.items() if dist == km)
            ax.plot(*zip(*series), marker="o", markersize=4, color=color, label=f"{km} km")
        ax.set(title=title, ylabel="Share (%)", ylim=(0, None))
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.25)
    axes[0].legend(frameon=False)
    axes[1].set_xlabel("Race date · Each dot represents one published ranking")
    fig.suptitle("Adult-category finishers at Illkirch", fontsize=17)
    fig.savefig(DATA / "demography_by_edition.png", dpi=180)
    plt.close(fig)

    for (day, km), c in sorted(counts.items()):
        if day[:4] in {"2021", "2025"}:
            print(f"{day} {km} km: seniors {100*c['senior']/c['known_category']:.1f}%; "
                  f"masters {100*c['modern_masters']/c['known_category']:.1f}%")

    dates = sorted(day for day, km in counts if km == 5 and (day, 10) in counts)
    for m in metrics:
        differences = [shares[d, 5][m] - shares[d, 10][m] for d in dates]
        pos = sum(gap > 0 for gap in differences)
        neg = sum(gap < 0 for gap in differences)
        n = pos + neg
        p = min(1, 2 * sum(comb(n, k) for k in range(min(pos, neg) + 1)) / 2**n)
        print(f"{m}: 5 km share higher on {pos}/{len(dates)} dates; "
              f"median gap {median(differences):.2f} pp; two-sided sign p={p:.7f}; "
              f"Bonferroni-adjusted p={min(1, p * 6):.7f}")
        for km in (5, 10):
            series = [(date.fromisoformat(d), s[m]) for (d, dist), s in sorted(shares.items()) if dist == km and d in dates]
            slopes = [(b - a) * 3652.425 / (db - da).days for (da, a), (db, b) in combinations(series, 2)]
            early, recent = [median(v for d, v in series if d.year in period) for period in (EARLY, RECENT)]
            print(f"  {km} km: period medians {early:.2f} -> {recent:.2f}%; "
                  f"shared-date median slope {median(slopes):+.2f} pp/decade")


    for first_km in (5, 10):
        second_km = 21

        shared_dates = sorted(
            day
            for day, km in counts
            if km == first_km and (day, second_km) in counts
        )

        print(f"\n{first_km} km versus half marathon")
        print(f"Shared dates: {', '.join(shared_dates)}")

        for metric in metrics:
            for km in (first_km, second_km):
                series = [(date.fromisoformat(day), shares[day, km][metric]) for day in shared_dates]
                slopes = [(b - a) * 3652.425 / (db - da).days
                          for (da, a), (db, b) in combinations(series, 2)]
                print(f"{metric}: {km} km shared-date median slope {median(slopes):+.2f} pp/decade")
            differences = [
                shares[day, first_km][metric]
                - shares[day, second_km][metric]
                for day in shared_dates
            ]

            positive = sum(gap > 0 for gap in differences)
            negative = sum(gap < 0 for gap in differences)
            non_ties = positive + negative

            p_value = min(
                1,
                2 * sum(
                    comb(non_ties, k)
                    for k in range(min(positive, negative) + 1)
                ) / 2**non_ties,
            )

            print(
                f"{metric}: {first_km} km share higher on "
                f"{positive}/{len(shared_dates)} dates; "
                f"median gap {median(differences):.2f} percentage points; "
                f"sign-test p={p_value:.7f}; "
                f"adjusted p={min(1, p_value * 6):.7f}"
            )
if __name__ == "__main__":
    main()
