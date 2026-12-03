"""Common race-day adult cohort for historical results lacking full birth dates."""

import re


def confirmed_adult(row):
    category = row["age_category"]
    return category in {"ES", "ESPOIR", "SE", "SENIOR"} or bool(
        re.fullmatch(r"(?:VET |V|M)\d+", category)
    )
