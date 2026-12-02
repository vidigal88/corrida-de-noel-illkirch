"""Standardize the downloaded Illkirch results and check every race against its manifest."""

import argparse
import csv
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

import xlrd
from pypdf import PdfReader

FIELDS = ["race_date", "distance_km", "rank", "time_as_published", "time_seconds",
          "sex_as_published", "sex", "category_as_published", "age_category",
          "name_as_published", "club_as_published", "bib", "source_file", "source_url"]


def text(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value or "").strip()


def pdf_rows(path):
    # Layout extraction preserves columns that run together in ordinary PDF text.
    pattern = re.compile(
        r"^\s*(\d+)\s+(.+?)\s+(\d\d:\d\d:\d\d)\s+.*?\s+"
        r"(?:\d{4}\s+)?(?:[A-Z]{3}\s+)?(\S+)\s+([MF])\s+\d+\s+(\d+)(?:\s|$)"
    )
    for page in PdfReader(path).pages:
        for line in page.extract_text(extraction_mode="layout").splitlines():
            match = pattern.match(line)
            if match:
                rank, name, time, category, sex, bib = match.groups()
                yield dict(rank=rank, name_as_published=name, time_as_published=time,
                           category=category, sex=sex, bib=bib)


def source_rows(path):
    if path.suffix == ".pdf":
        yield from pdf_rows(path)
    elif path.suffix == ".xls":
        with xlrd.open_workbook(str(path), on_demand=True) as book:
            sheet = book.sheet_by_index(0)
            headers = sheet.row_values(0)
            for i in range(1, sheet.nrows):
                row = dict(zip(headers, map(text, sheet.row_values(i))))
                yield dict(rank=row["Rang"], name_as_published=f'{row["Nom"]} {row["Prenom"]}',
                           time_as_published=row["Temps"], category=row["Categorie"],
                           sex=row["Sexe"], bib=row["Dossard"], club_as_published=row["Club"])
    else:
        with path.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream):
                row["name_as_published"] = row.get("name_as_published") or " ".join(
                    filter(None, [row.get("surname"), row.get("given_name")]))
                row["time_as_published"] = row.get("time_as_published") or row.get("time", "")
                row["club_as_published"] = row.get("club_as_published") or row.get("team", "")
                yield row


def normalize(row, event):
    raw_time = text(row.get("time_as_published"))
    match = re.fullmatch(r"(\d+):(\d{2}):(\d{2}(?:\.\d+)?)", raw_time)
    seconds = ""
    if match:
        hours, minutes = map(int, match.groups()[:2])
        secs = Decimal(match.group(3))
        if minutes >= 60 or secs >= 60:
            raise ValueError(f"Invalid time {raw_time!r}")
        seconds = hours * 3600 + minutes * 60 + secs
        if seconds == 0:
            seconds = ""
    raw_sex = text(row.get("sex"))
    sex = {"M": "M", "F": "F", "Homme": "M", "Femme": "F"}.get(raw_sex, "")
    category = text(row.get("category"))
    age = category.upper()
    if sex and age.endswith("H" if sex == "M" else "F"):
        age = age[:-1]
    return dict(race_date=event["race_date"], distance_km=event["distance_km"],
                rank=text(row.get("rank")), time_as_published=raw_time, time_seconds=seconds,
                sex_as_published=raw_sex, sex=sex, category_as_published=category,
                age_category=age, name_as_published=text(row.get("name_as_published")),
                club_as_published=text(row.get("club_as_published")), bib=text(row.get("bib")),
                source_file=event["local_file"], source_url=event["source_url"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/illkirch"))
    parser.add_argument("--output", type=Path, default=Path("data/processed/results.csv"))
    args = parser.parse_args()
    with (args.input / "manifest.csv").open(encoding="utf-8", newline="") as f:
        events = [r for r in csv.DictReader(f) if r["status"] == "downloaded"]
    results = []
    for event in events:
        rows = [normalize(row, event) for row in source_rows(args.input / event["local_file"])]
        if len(rows) != int(event["result_rows"]):
            raise ValueError(f'{event["local_file"]}: extracted {len(rows)}, expected {event["result_rows"]}')
        ranks = [int(r["rank"]) for r in rows if r["rank"].isdigit()]
        if len(ranks) != int(event["numeric_ranks"]) or len(set(ranks)) != len(ranks):
            raise ValueError(f'{event["local_file"]}: invalid rank count or duplicate ranks')
        results.extend(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(results)
    print(f"Wrote {len(results)} rows from {len(events)} races to {args.output}")
    print("Unparsed times:", Counter(r["time_as_published"] for r in results if r["time_seconds"] == ""))
    print("Unknown sex:", Counter(r["sex_as_published"] for r in results if not r["sex"]))


if __name__ == "__main__":
    main()
