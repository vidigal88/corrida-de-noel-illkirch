"""Refresh the numerical tables in STUDY.md from the published analysis outputs."""

import argparse
import csv
import re
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from chart_axes import clock
from race_distances import RACE_NAMES

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"
REPORT = ROOT / "STUDY.md"


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def table(headers, rows):
    def line(cells):
        return "| " + " | ".join(map(str, cells)) + " |"
    return "\n".join([line(headers), line(["---"] * len(headers)), *map(line, rows)])


def tables():
    races = read("race_comparison.csv")
    demography = read("demography_by_edition.csv")
    cutoffs = read("fastest_five_by_sex.csv")
    podiums = read("podiums.csv")
    shape = read("distribution_shape.csv")
    rows = defaultdict(list)
    for km, name in RACE_NAMES.items():
        editions = sorted((r for r in races if r["distance_km"] == km), key=lambda r: r["race_date"])
        first, last = editions[0], editions[-1]
        first_year, last_year = first["race_date"][:4], last["race_date"][:4]
        rows["coverage"].append([name, f"{first_year}–{last_year}", len(editions),
                                 f"{sum(int(r['finishers']) for r in editions):,}",
                                 f"{sum(int(r['valid_times']) for r in editions):,}"])
        rows["women"].append([name, f"{float(first['women_pct_known_sex']):.1f}% ({first_year})",
                              f"{int(last['women']):,} of {int(last['women']) + int(last['men']):,}",
                              f"{float(last['women_pct_known_sex']):.1f}%"])
        recent = {r["race_date"][:4]: r for r in demography if r["distance_km"] == km}
        age_row = [name]
        for group in ("junior_or_younger", "espoirs", "seniors", "modern_masters"):
            shares = [100 * int(recent[y][group]) / int(recent[y]["known_category"]) for y in ("2021", "2025")]
            age_row.append(" → ".join(f"{p:.1f}%" for p in shares))
        rows["ages"].append(age_row)
        pace = Decimal(last["median_pace_seconds_per_km"]).quantize(Decimal(1), rounding=ROUND_HALF_UP)
        first_median = Decimal(first["median_time_seconds"])
        last_median = Decimal(last["median_time_seconds"])
        change = last_median - first_median
        change_label = "Same" if not change else f"{clock(abs(change))} {'longer' if change > 0 else 'shorter'}"
        rows["typical"].append([name, f"{clock(first_median)} ({first_year})", clock(last_median),
                                change_label, f"{int(last['valid_times']):,}", f"{clock(pace)}/km"])
        rows["placement"].append([name, clock(last["target_seconds"]), f"top {float(first['top_percentile']):.0f}% ({first_year})",
                                  f"top {float(last['top_percentile']):.0f}%"])
        for sex, label in (("F", "Women"), ("M", "Men")):
            field = sorted((r for r in cutoffs if r["distance_km"] == km and r["sex"] == sex),
                           key=lambda r: r["race_date"])
            first_time, last_time = (Decimal(r["time_seconds"]) for r in (field[0], field[-1]))
            delta = last_time - first_time
            change = "Same" if not delta else f"{clock(abs(delta))} {'slower' if delta > 0 else 'faster'}"
            fastest = min(Decimal(r["time_seconds"]) for r in field)
            dates = ", ".join(r["race_date"] for r in field if Decimal(r["time_seconds"]) == fastest)
            rows["cutoffs"].append([name, label, f"{clock(first_time)} ({field[0]['race_date'][:4]})",
                                    clock(last_time), change, f"{clock(fastest)} ({dates})"])
        podium_row = [name]
        for sex in ("F", "M"):
            thirds = [r for r in podiums if r["distance_km"] == km and r["sex"] == sex and r["sex_position"] == "3"]
            best = min(Decimal(r["time_seconds"]) for r in thirds)
            years = ", ".join(r["race_date"][:4] for r in thirds if Decimal(r["time_seconds"]) == best)
            podium_row.append(f"{clock(best)} ({years})")
        rows["podiums"].append(podium_row)
        field = [r for r in shape if r["distance_km"] == km]
        rows["skew"].append([name, *(f"{sum(Decimal(r[col]) > 0 for r in field)} of {len(field)}"
                                     for col in ("moment_skewness", "quartile_skewness"))])
    trends = read("field_trends.csv")
    for km, name in RACE_NAMES.items():
        for sex, label in (("F", "Women"), ("M", "Men")):
            group = {r["measure"]: r for r in trends if r["distance_km"] == km and r["sex"] == sex}
            edition = group["third_seconds"]
            period = f"{edition['first_date'][:4]}–{edition['last_date'][:4]} ({edition['editions']})"
            values = []
            for measure in ("third_seconds", "top_five_seconds", "median_seconds", "placement_pp"):
                row = group[measure]
                sensitive = float(row["omit_one_min"]) <= 0 <= float(row["omit_one_max"])
                values.append(f"{float(row['slope_per_year']):+.2f}" + ("†" if sensitive else ""))
            rows["trends"].append([name, label, period, *values])
    headers = {
        "trends": ["Distance", "Field", "Years (editions)", "Third place (s/yr)", "Fastest 5% (s/yr)",
                   "Median (s/yr)", "5:00/km placement (pp/yr)"],
        "coverage": ["Distance", "First–latest ranking", "Editions", "Ranked finishes", "Valid times"],
        "women": ["Distance", "Women in first available edition", "Women / known-sex finishers in 2025", "Women in 2025"],
        "ages": ["Distance", "Junior or younger", "Espoirs", "Seniors", "Masters"],
        "typical": ["Distance", "First available median (year)", "2025 median", "Change in median", "Timed finishers in 2025", "2025 median pace"],
        "placement": ["Distance", "Finish at 5:00/km", "Place in first available edition", "Place in 2025"],
        "cutoffs": ["Distance", "Field", "First edition", "2025", "Change in cutoff time", "Fastest cutoff (race date)"],
        "podiums": ["Distance", "Fastest women’s third place", "Fastest men’s third place"],
        "skew": ["Distance", "Longer slow tail (moment skewness > 0)", "Middle half stretches farther toward slow times (quartile skewness > 0)"],
    }
    return {key: table(headers[key], values) for key, values in rows.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report stale tables without updating the study.")
    args = parser.parse_args()
    original = REPORT.read_text(encoding="utf-8")
    updated = original
    for name, body in tables().items():
        marker = f"<!-- table: {name} -->"
        pattern = re.escape(marker) + r".*?<!-- end table -->"
        updated, count = re.subn(pattern, f"{marker}\n\n{body}\n\n<!-- end table -->", updated, flags=re.DOTALL)
        if count != 1:
            raise ValueError(f"Expected exactly one table marker for {name}, found {count}")
    if args.check and original != updated:
        raise SystemExit("Study tables differ from the analysis outputs. Run scripts/update_study_tables.py.")
    if original != updated:
        REPORT.write_text(updated, encoding="utf-8")
    print("Study tables match the analysis outputs.")


if __name__ == "__main__":
    main()
