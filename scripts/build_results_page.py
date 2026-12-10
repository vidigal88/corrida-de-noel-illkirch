"""Build the offline race simulator and its social preview from prepared results."""
import base64
import csv
import json
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://vidigal88.github.io/corrida-de-noel-illkirch/'


def main():
    groups = defaultdict(Counter)
    with (ROOT / 'data/processed/results.csv').open() as stream:
        for row in csv.DictReader(stream):
            if row['rank'].isdigit() and row['time_seconds']:
                seconds = Decimal(row['time_seconds'])
                cents = seconds * 100
                if cents != int(cents) or cents <= 0:
                    raise ValueError('Expected positive times with centisecond precision')
                key = (row['distance_km'], row['race_date'], row['sex'], row['age_category'])
                groups[key][int(cents)] += 1
    records = [[*key, sorted(counts.items())] for key, counts in sorted(groups.items())]
    template = (ROOT / 'scripts/web/simulator.html').read_text()
    font = base64.b64encode((ROOT / 'scripts/web/BarlowCondensed-Bold.ttf').read_bytes()).decode()
    template = template.replace('__FONT__', font).replace('__FONT_LICENSE__', (ROOT / 'scripts/web/OFL.txt').read_text())
    output = ROOT / 'site'
    output.mkdir(exist_ok=True)
    (output / 'index.html').write_text(template.replace('__DATA__', json.dumps(records, separators=(',', ':'))).replace('__URL__', URL))
    preview(output, groups)
    print(f'Built {output}/index.html with {sum(sum(c.values()) for c in groups.values()):,} timed finishes')


def preview(output, groups):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    times = [t / 6000 for key, counts in groups.items() if key[:2] == ('10', '2025-12-07') for t, n in counts.items() for _ in range(n)]
    fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor='#f4f2eb')
    fig.text(.055, .90, 'CORRIDA DE NOËL D’ILLKIRCH', fontsize=15, color='#243fdf', weight='bold')
    from matplotlib.font_manager import FontProperties
    heading_font = FontProperties(fname=ROOT / 'scripts/web/BarlowCondensed-Bold.ttf')
    fig.text(.055, .64, 'Where would you\nhave finished?', fontsize=43, color='#172238', fontproperties=heading_font, linespacing=1.1)
    fig.text(.055, .44, 'Your pace. 24 race dates. Find your place.', fontsize=17, color='#526072')
    ax = fig.add_axes([.55, .15, .41, .40], facecolor='#f4f2eb')
    ax.hist(times, bins=range(25, 131, 3), color='#243fdf', rwidth=.82)
    ax.axvline(50, color='#b84017', linewidth=3)
    ax.set_xlim(25, 110)
    ax.set_yticks([])
    ax.set_xlabel('Finish time · minutes', color='#526072')
    ax.spines[['left', 'right', 'top']].set_visible(False)
    fig.text(.055, .27, '50:00 → 608th–609th', fontsize=23, color='#b84017', weight='bold')
    fig.text(.055, .20, '10 km · 2025 · 1,752 timed finishers', fontsize=14, color='#526072')
    fig.text(.055, .075, 'Explore the interactive race simulator', fontsize=14, color='#243fdf', weight='bold')
    fig.savefig(output / 'preview.png', facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == '__main__':
    main()
