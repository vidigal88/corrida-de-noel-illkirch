"""Plot the 2024 benchmark counts by category and sex for each distance."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def figure(km):
    target_label = "6329.25sec" if km == 21 else f"{km * 5}min"
    title = "Semi-marathon en 1 h 45 min 29,25 s" if km == 21 else f"{km} km en {km * 5} minutes"
    with Path(f"data/processed/{target_label}_{km}km.csv").open(newline="", encoding="utf-8") as stream:
        groups = {(r["group"], r["sex"], r["age_category"]): r for r in csv.DictReader(stream)
                  if r["race_date"] == "2024-12-08"}

    def rate(row):
        count = int(row[f"faster_than_{target_label}"]) + int(row[f"exactly_{target_label}"])
        total = int(row["finishers_with_valid_time"])
        return f"{100 * count / total:.1f} %".replace(".", ","), f"{count} / {total}"

    masters = sorted({int(category[1:]) for _, _, category in groups if category.startswith("M") and category[1:].isdigit()})
    labels = [("MI", "Minimes"), ("CA", "Cadets"), ("JU", "Juniors"),
              ("ES", "Espoirs"), ("SE", "Seniors")]
    present = {category for _, _, category in groups}
    categories = [("", "Ensemble")] + [(code, label) for code, label in labels if code in present]
    categories.extend((f"M{i}", f"Masters {i}") for i in masters)
    percent, counts = rate(groups["overall", "", ""])
    fig, ax = plt.subplots(figsize=(8, 9))
    fig.subplots_adjust(left=.07, right=.95, top=.75, bottom=.11)
    fig.text(.07, .95, "CORRIDA DE NOËL   /   ILLKIRCH-GRAFFENSTADEN   /   8 DÉCEMBRE 2024",
             fontsize=10, color="#006e69", weight="bold")
    fig.text(.07, .89, f"{title} ou moins", fontsize=18 if km == 21 else 24, weight="bold")
    fig.text(.07, .83, f"{percent} des arrivants chronométrés   ·   {counts}", fontsize=16)
    ax.set(xlim=(0, 1), ylim=(-.6, len(categories) + .7))
    ax.axis("off")
    for x, label in ((0, "Catégorie"), (.32, "Femmes"), (.67, "Hommes")):
        ax.text(x, len(categories), label, fontsize=12, weight="bold")
    for index, (category, label) in enumerate(categories):
        y = len(categories) - index - 1
        ax.axhline(y - .27, color="#dbe4e2", linewidth=.7)
        ax.text(0, y, label, fontsize=11, weight="normal" if category else "bold")
        for sex, x, color in (("F", .32, "#006e69"), ("M", .67, "#a4461b")):
            row = groups.get(("age_category_and_sex" if category else "sex", sex, category))
            if row:
                pct, fraction = rate(row)
                ax.text(x, y, pct, fontsize=11, weight="bold", color=color)
                ax.text(x + .14, y, fraction, fontsize=10, color="#465958")
            else:
                ax.text(x, y, "—", fontsize=11, color="#465958")
    fig.text(.07, .064, "Chaque fraction indique le nombre au seuil ou en dessous, sur les temps valides du groupe.", fontsize=9)
    fig.text(.07, .038, "Source : Le-Sportif. Tous âges. Un tiret indique un groupe vide.", fontsize=9)
    fig.savefig(f"illkirch-{km}km-2024-{target_label}-categories.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    for distance in (5, 10, 21):
        figure(distance)
