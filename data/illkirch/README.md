# Illkirch Corrida de Noël results, 2001–2025

The [manifest](manifest.csv) identifies each race by date and distance, gives the source URL and local filename, and records the result count. The December 2026 download contains 47 result files across 24 race dates. There are 46,428 rows, including 12 unranked 2025 results.

## Reproduce the download

From the project root, create a Python 3.12 or newer virtual environment and install the pinned packages. The collector needs internet access and a new or empty output directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/collect.py data/illkirch-rebuild/fresh
```

[collect.py](../../scripts/collect.py) fetches the [Le-Sportif archive index](https://www.le-sportif.com/ResultsDetail/ResultsHistory.aspx?EventResultsID=5) in French. It selects the entries labeled 5 km, 10 km or Semi-Marathon and the combined workbook for 2025. It uses the full race date so that February and December 2016 have separate folders.

| Source | Local file | Collection and checks |
| --- | --- | --- |
| Paginated ranking | UTF-8 CSV | Follow the site's *Suivant* link using the current form fields and a cookie jar for that race. Keep the published rank, time, name fields, club, bib, category, sex and result URL. Check result IDs for duplicates and compare the extracted row count with the site's finisher count. |
| Distance-specific PDF or XLS | Original PDF or XLS | Save the download in its original format. For the manifest, check the last ranked entry against the PDF's printed total or check the sequence of ranks in the XLS. |
| Combined 2025 XLS | One UTF-8 CSV per distance | [workbooks.py](../../scripts/workbooks.py) reads the 5 Km, 10 Km and Semi-marathon sheets. It converts the Excel time and gun-time values to hours, minutes and seconds and preserves text statuses such as *Abandon*. |

[build_manifest.py](../../scripts/build_manifest.py) writes the manifest after collection. A blank result count for a missing event means no qualifying ranking was listed. The 4.9 km course in 2008 and the 7 km course in 2010 fall outside the selected distances. The 2015 edition appears under its actual race date of 14 February 2016, and the archive lists no edition for 2020.

## Original collection code

The [scripts from the first collection on 2 December 2026](https://github.com/vidigal88/corrida-de-noel-illkirch/tree/cbeb7391dfe58f2689eda5c64c06706f35b8cbc6/data/illkirch/scripts/original_run) are preserved in Git history.

## Prepare and analyze the results

After downloading the source files, run these commands from the project root using the same Python environment:

```sh
.venv/bin/python scripts/prepare_results.py --input data/illkirch-rebuild/fresh
.venv/bin/python scripts/analyze_target_time.py
.venv/bin/python scripts/analyze_target_time.py --distance 5
.venv/bin/python scripts/analyze_target_time.py --distance 21
.venv/bin/python scripts/compare_races.py
.venv/bin/python scripts/compare_distributions.py
.venv/bin/python scripts/analyze_demographics.py
.venv/bin/python scripts/analyze_podiums.py
.venv/bin/python scripts/plot_podiums.py
.venv/bin/python scripts/plot_winning_times.py
.venv/bin/python scripts/plot_finish_distributions.py
.venv/bin/python scripts/check_cohort.py --archive data/illkirch-rebuild/fresh
.venv/bin/python scripts/plot_target_categories.py
```

The hashes identify the source files used for this study. Web rankings can change on subsequent downloads. To compare a local download with this snapshot, run `shasum -a 256 -c /absolute/path/to/snapshot.sha256` from the directory containing the dated race folders, substituting the path to the [published checksum file](snapshot.sha256).

The first command reads the manifest and each downloaded CSV, XLS and PDF. It writes one row per result to `data/processed/results.csv`. The output is ignored by Git because it contains published names. Use `--input` and `--output` to choose different paths.

The preparation steps are:

1. Read web and 2025 CSV files, the first sheet of each distance-specific XLS, and the text layout of each PDF. PDF columns are extracted from their printed positions. The published PDF name is kept as a single field, and PDF clubs are left empty because that field has not been reliably extracted.
2. Keep the published race date, distance, rank, time, sex, category, name, club where extracted, bib, source file and source URL. Convert times to seconds including fractional seconds. Zero times have no valid seconds value. Withdrawal text remains in the original time field.
3. Map M/Homme to M and F/Femme to F. Remove a final H or F from category codes only when it matches the recorded sex. Other published labels remain as they appear, apart from uppercasing. Labels such as V1, VET 1 and M1 are not assumed to describe identical age ranges.
4. Check the row and numeric rank totals against each manifest entry and reject duplicate numeric ranks. Report unparsed or zero times and missing or unrecognized sex values.

The current data has 46,428 rows across 47 races, including 12 unranked results, six zero times, nine rows with missing sex, and 13 with missing category. Both distances ran in February and December 2016. Grouping by race date keeps the two editions distinct. Archive coverage and excluded distances are described above. The source files and manifest remain the reference for fields that the pipeline does not extract.

## 5 km, 10 km and half-marathon comparisons

All summaries and figures regenerated by the scripts use the adult categories defined in [the study](../../STUDY.md#race-coverage). The standardized input retains the whole archive. Historical juniors and unknown categories cannot reliably establish age 18 on race day.

The analysis commands produce a half-marathon table at `data/processed/6329.25sec_21km.csv`, together with `data/processed/50min_10km.csv` and `data/processed/25min_5km.csv`. The 25-minute 5 km target uses the same pace as the 50-minute 10 km target. Use `--minutes` for a whole-minute target or `--seconds` for a target in seconds and `--output` to choose its output path. Each race has an overall row, rows by recorded sex, and rows for each recorded sex and age-category combination. A hypothetical runner at the target time is placed after all runners with a valid published time strictly below the target time. The two position columns show the first and last possible positions when recorded times equal the target time. Ranked finishers with missing or zero times count in the field size but not in the estimated position. Unranked withdrawals and disqualifications are excluded.

`top_percentile` expresses the proportion of existing finishers with valid times who were faster than the target time, plus half the proportion who finished in exactly the target time. It is calculated as `100 × (faster + 0.5 × tied) / valid times` and rounded to two decimal places. A lower value indicates a better relative performance. The hypothetical runner is excluded from the denominator. The percentile and positions are blank when a group has no valid times. The age filter excludes missing categories from every group.

The calculation uses the published time available in each source. Timing conventions can differ by edition, and a time-based position can differ from an official rank when chip and gun times are treated differently. Positions are hypothetical and are not an official ranking. Age-category labels and rules may change between editions, so comparisons should retain the published label and year.

For example, the 2024 10 km had 1,259 retained adult finishers. A 50-minute time would be placed 483rd before any runners with an equal published time, with a top percentile of 38.28. The output also gives the range for ties and positions within each age-category and sex group. Field sizes allow positions to be interpreted in context.

[Distribution shape](../processed/distribution_shape.csv) reports the standardized third central moment (population SD) and quartile skewness, `(Q3 − 2 × Q2 + Q1) / (Q3 − Q1)`, for each race. The quartiles use the same nearest-rank definition as the [quantile table](../processed/distribution_quantiles.csv). Its 50th percentile is an observed time. The median in the [race summaries](../processed/race_comparison.csv) averages the middle two times when the field has even size. The [podium summary](../processed/podium_period_medians.csv) records the exact years for both shared windows and the additional 2001–2005 baseline for the 10 km.

Read the [complete study](../../STUDY.md) for the findings, figures and underlying aggregate tables.
