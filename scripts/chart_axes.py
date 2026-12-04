"""Draw race editions on their actual dates and format elapsed times."""

from datetime import date
from math import nan


def plot_editions(ax, points, **style):
    dates, values = [], []
    for day, value in sorted(points):
        # The February 2016 race was the deferred 2015 edition.
        if dates and day.year > dates[-1].year + 1 and day != date(2016, 2, 14):
            dates.append(day)
            values.append(nan)
        dates.append(day)
        values.append(value)
    ax.plot(dates, values, **style)


def year_ticks(ax, dates):
    first, last = min(dates).year, max(dates).year
    step = 1 if last - first <= 8 else 4
    years = list(range(first, last + 1, step))
    if years[-1] != last:
        years.append(last)
    ax.set_xticks([date(year, 12, 1) for year in years], labels=years)
    ax.tick_params(axis="x", labelsize=9)


def clock(seconds, _position=None, *, force_hours=False):
    hundredths = round(float(seconds) * 100)
    hours, remainder = divmod(hundredths, 360000)
    minutes, remainder = divmod(remainder, 6000)
    whole, fraction = divmod(remainder, 100)
    suffix = f".{fraction:02d}".rstrip("0") if fraction else ""
    prefix = f"{hours}:{minutes:02d}" if hours or force_hours else str(minutes)
    return f"{prefix}:{whole:02d}{suffix}"
