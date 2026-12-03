"""Read the legacy Excel result files published by Le-Sportif."""

import csv
from math import isclose

import xlrd

# The unlabeled third column holds the country code.
COLUMNS_2025 = {
    "Pl.": "rank",
    "Dos": "bib",
    "": "nationality",
    "Nom": "name_as_published",
    "Equipe": "team",
    "Sx": "sex",
    "Cat": "category",
    "Par cat.": "category_rank",
    "Temps": "time",
    "Ecart": "gap",
    "Temps pistolet": "gun_time",
    "Moy": "mean_speed",
}


def ranked_count(path):
    with xlrd.open_workbook(filename=str(path), on_demand=True) as book:
        sheet = book.sheet_by_index(0)
        ranks = sheet.col_values(0, start_rowx=1)
        for expected, rank in enumerate(ranks, start=1):
            if rank != expected and rank != str(expected):
                raise ValueError(f"{path}: expected rank {expected}, found {rank!r}")
        return len(ranks)


def csv_value(column, cell):
    if cell.ctype in (xlrd.XL_CELL_EMPTY, xlrd.XL_CELL_BLANK):
        return None
    if isinstance(cell.value, str):
        return cell.value  # Includes withdrawal statuses in the time column.
    if column in ("time", "gun_time"):
        raw_seconds = cell.value * 86400
        seconds = round(raw_seconds)
        if not isclose(raw_seconds, seconds, abs_tol=1e-6, rel_tol=0):
            raise ValueError(f"Unexpected fractional second in {column}: {raw_seconds}")
        return f"{seconds // 3600:02}:{seconds // 60 % 60:02}:{seconds % 60:02}"
    # Match the numeric precision in the original text exports.
    return format(cell.value, ".17g")


def split_2025(raw, folder, date):
    with xlrd.open_workbook(file_contents=raw, on_demand=True) as book:
        for km, sheet_name in (
            (5, "5 Km"),
            (10, "10 Km"),
            (21, "Semi-marathon"),
        ):
            sheet = book.sheet_by_name(sheet_name)
            headers = [header.strip() for header in sheet.row_values(0)]

            if headers != list(COLUMNS_2025):
                raise ValueError(
                    f"Unexpected columns in {sheet.name}: {headers}"
                )

            columns = list(COLUMNS_2025.values())
            path = folder / f"{km}km.csv"

            with path.with_suffix(".part").open(
                "w", encoding="utf-8", newline=""
            ) as stream:
                writer = csv.writer(
                    stream, quoting=csv.QUOTE_STRINGS, lineterminator="\n"
                )
                writer.writerow(["race_date", "distance_km", *columns])

                for index in range(1, sheet.nrows):
                    values = [
                        csv_value(col, cell)
                        for col, cell in zip(columns, sheet.row(index))
                    ]
                    writer.writerow([date, km, *values])

            path.with_suffix(".part").replace(path)