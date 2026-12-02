"""Reconcile local result files with the archive inventory."""

import csv
import re
import subprocess
from pypdf import PdfReader

FIELDS = [
    "year",
    "race_date",
    "distance_km",
    "status",
    "source_format",
    "local_file",
    "result_rows",
    "numeric_ranks",
    "source_url",
    "notes",
]


def write_manifest(root, inventory, archive_url):
    records = []
    for event in inventory:
        date, url = event["date"], event["url"]
        combined = event["km"] == "combined"
        for km in ["5", "10"] if combined else [event["km"]]:
            (path,) = (root / date).glob(km + "km.*")
            note = ""
            source_url = url
            if path.suffix == ".csv":
                with path.open(encoding="utf-8", newline="") as stream:
                    rows = list(csv.DictReader(stream))
                assert all(
                    row["race_date"] == date and row["distance_km"] == km
                    for row in rows
                )
                count = len(rows)
                ranked = sum(row["rank"].strip().isdigit() for row in rows)
                if combined:
                    source = "combined XLS"
                    note = f"{km} Km sheet; unranked statuses retained."
                else:
                    source = "web ranking"
                    source_url = url.replace(
                        "ResultsHistoryDetail.aspx", "ResultsHistoryDetail_List.aspx"
                    )
                    assert len({row["result_url"] for row in rows}) == count
                    assert all(row["time_as_published"] for row in rows)
                    unnamed = sum(not (r["surname"] or r["given_name"]) for r in rows)
                    if unnamed:
                        note = f"{unnamed} ranked rows with blank names retained."
            elif path.suffix == ".pdf":
                source = "PDF"
                last = PdfReader(path).pages[-1].extract_text()
                count = ranked = int(re.search(r"sélection\s*:\s*(\d+)", last)[1])
                assert re.search(rf"{count}\s+\d", last)
            elif path.suffix == ".xls":
                source = "XLS"
                check = (
                    'x <- readxl::read_excel(commandArgs(TRUE)[1],col_types="text");'
                    "stopifnot(all(as.integer(x[[1]]) == seq_len(nrow(x))));cat(nrow(x))"
                )
                count = ranked = int(
                    subprocess.check_output(["Rscript", "-e", check, str(path)])
                )
            else:
                raise ValueError(f"Unexpected result file {path}")
            records.append(
                [
                    date[:4],
                    date,
                    km,
                    "downloaded",
                    source,
                    str(path.relative_to(root)),
                    count,
                    ranked,
                    source_url,
                    note,
                ]
            )
    found = {(r[0], r[2]) for r in records}
    notes = {
        2008: "Short race listed as 4.9 km.",
        2010: "Short race listed as 7 km following a routing error.",
        2015: "Deferred edition took place on 2016-02-14; indexed by actual race date.",
        2020: "No edition listed for 2020.",
    }
    for year in range(2001, 2026):
        for km in ("5", "10"):
            if (str(year), km) not in found:
                records.append(
                    [
                        str(year),
                        "",
                        km,
                        "not listed",
                        "",
                        "",
                        "",
                        "",
                        archive_url,
                        notes.get(year, f"No {km} km ranking listed for this year."),
                    ]
                )
    with (root / "manifest.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        writer.writerows(sorted(records, key=lambda r: (r[0], r[1], int(r[2]))))
