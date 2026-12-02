# Illkirch Corrida de Noël results, 2001–2025

The [manifest](manifest.csv) identifies each race by date and distance, gives the source URL and local filename, and records the result count. The December 2026 download contains 39 result files across 24 race dates. There are 40,189 rows, including three unranked withdrawals in the 2025 10 km.

## Reproduce the download

From the project root, create a Python 3.12 or newer virtual environment and install the pinned packages. The collector needs internet access and a new or empty output directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python data/illkirch/scripts/collect.py data/illkirch-rebuild
```

[collect.py](scripts/collect.py) fetches the [Le-Sportif archive index](https://www.le-sportif.com/ResultsDetail/ResultsHistory.aspx?EventResultsID=5) in French. It selects the entries labeled 5 km or 10 km and the combined workbook for 2025. It uses the full race date so that February and December 2016 have separate folders.

| Source | Local file | Collection and checks |
| --- | --- | --- |
| Paginated ranking | UTF-8 CSV | Follow the site's *Suivant* link using the current form fields and a cookie jar for that race. Keep the published rank, time, name fields, club, bib, category, sex and result URL. Check result IDs for duplicates and compare the extracted row count with the site's finisher count. |
| Distance-specific PDF or XLS | Original PDF or XLS | Save the download in its original format. For the manifest, check the last ranked entry against the PDF's printed total or check the sequence of ranks in the XLS. |
| Combined 2025 XLS | One UTF-8 CSV per distance | [workbooks.py](scripts/workbooks.py) reads the 5 Km and 10 Km sheets. It converts the Excel time and gun-time values to hours, minutes and seconds and preserves text statuses such as *Abandon*. |

[build_manifest.py](scripts/build_manifest.py) writes the manifest after collection. A blank result count for a missing event means no qualifying ranking was listed. The 4.9 km course in 2008 and the 7 km course in 2010 fall outside the selected distances. The 2015 edition appears under its actual race date of 14 February 2016, and the archive lists no edition for 2020.

## Original collection code

The [scripts from the first collection on 2 December 2026](https://github.com/vidigal88/corrida-de-noel-illkirch/tree/cbeb7391dfe58f2689eda5c64c06706f35b8cbc6/data/illkirch/scripts/original_run) are preserved in Git history.
