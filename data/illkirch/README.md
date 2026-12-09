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
.venv/bin/python scripts/analyze_age_times.py
.venv/bin/python scripts/analyze_podiums.py
.venv/bin/python scripts/analyze_field_trends.py
.venv/bin/python scripts/plot_podiums.py
.venv/bin/python scripts/plot_winning_times.py
.venv/bin/python scripts/plot_finish_distributions.py
.venv/bin/python scripts/plot_edition_benchmarks.py
.venv/bin/python scripts/check_cohort.py --archive data/illkirch-rebuild/fresh
.venv/bin/python scripts/plot_target_categories.py
.venv/bin/python scripts/update_study_tables.py
.venv/bin/python scripts/update_study_tables.py --check
```

The hashes identify the source files used for this study. Web rankings can change on subsequent downloads. To compare a local download with this snapshot, run `shasum -a 256 -c /absolute/path/to/snapshot.sha256` from the directory containing the dated race folders, substituting the path to the [published checksum file](snapshot.sha256).

The first command reads the manifest and each downloaded CSV, XLS and PDF. It writes one row per result to `data/processed/results.csv`. The output is ignored by Git because it contains published names. Use `--input` and `--output` to choose different paths.

The preparation steps are:

1. Read web and 2025 CSV files, the first sheet of each distance-specific XLS, and the text layout of each PDF. PDF columns are extracted from their printed positions. The published PDF name is kept as a single field, and PDF clubs are left empty because that field has not been reliably extracted.
2. Keep the published race date, distance, rank, time, sex, category, name, club where extracted, bib, source file and source URL. Convert times to seconds including fractional seconds. Zero times have no valid seconds value. Withdrawal text remains in the original time field.
3. Map M/Homme to M and F/Femme to F. Remove a final H or F from category codes only when it matches the recorded sex. Other published labels remain as they appear, apart from uppercasing. Labels such as V1, VET 1 and M1 are not assumed to describe identical age ranges.
4. Check the row and numeric rank totals against each manifest entry and reject duplicate numeric ranks. Report unparsed or zero times and missing or unrecognized sex values.

The current data has 46,428 rows across 47 races, including 12 unranked results, six zero times, nine rows with missing sex, and 13 with missing category. The 5 km and 10 km ran in February and December 2016. Grouping by race date keeps the two editions distinct. Archive coverage and excluded distances are described above. The source files and manifest remain the reference for fields that the pipeline does not extract.

## 5 km, 10 km and half-marathon comparisons

Each overall summary includes every ranked finisher, including all ages and missing categories. Six zero times have no valid duration. Across 47 rankings there are 46,416 ranked finishes and 46,410 valid times. Each distance is analysed on its own available dates. When comparing two distances on the same day, the pair contributes one observation regardless of field size.

| Script | Outputs and interpretation |
| --- | --- |
| `compare_races.py` | [Field and pace summaries](../processed/race_comparison.csv), [median times by sex](../processed/median_times_by_sex.csv) and [category counts](../processed/race_categories.csv). A median finish averages the middle two positive times for an even field. Median pace divides by the nominal distance, 5, 10 or 21.0975 km. The archived half-marathon distance code is 21. |
| `analyze_demographics.py` | Checks sex and age counts against the prepared results, saves the [edition counts](../processed/demography_by_edition.csv) and [women’s-share chart](../processed/demography_by_edition.png), and prints the mean and median paired gaps and two-sided sign tests. Women’s shares use known sex. Age shares use known category. The `modern_masters` column counts M0–M10. Earlier veteran codes remain in the detailed categories. |
| `analyze_target_time.py` | Overall, sex and sex-by-category tables for the [5 km](../processed/25min_5km.csv), [10 km](../processed/50min_10km.csv) and [half marathon](../processed/6329.25sec_21km.csv). The default targets are 25:00, 50:00 and 1:45:29.25. Use `--minutes` or `--seconds` to choose another target and `--output` to choose the path. Only the subgroup that needs a missing field omits that row. |
| `compare_distributions.py` | Writes [observed quantiles](../processed/distribution_quantiles.csv), [distribution shape](../processed/distribution_shape.csv) and [second-by-second comparisons](../processed/distribution_comparisons.csv). The [fastest-5% cutoffs for women and men](../processed/fastest_five_by_sex.csv) use each recorded sex group’s sorted position `ceil(0.05 × valid times)`. The shape table contains the standardized third central moment and quartile skewness, `(Q3 − 2 × Q2 + Q1) / (Q3 − Q1)`, using nearest-rank quartiles. |
| `analyze_age_times.py` | Produces the [2021–2025 category medians](../processed/age_time_by_edition.csv) and the [2025 finishing-time distributions by age category](../../age-time-distributions-2025.png). Ranked finishes require known sex and category and positive time. Categories are compared within the modern-label period and small groups retain their counts. |
| `analyze_field_trends.py` | Estimates annual Theil–Sen slopes by distance and sex for third place, the fastest 5%, the median and 5:00/km placement. The [trend table](../processed/field_trends.csv) includes the range after omitting each edition in turn. |
| `analyze_podiums.py` | Uses published overall rank to identify [first, second and third](../processed/podiums.csv) within each recorded sex group on every date. Also refreshes [period medians](../processed/podium_period_medians.csv) for the supplementary historical comparisons. |
| `plot_edition_benchmarks.py`, `plot_finish_distributions.py`, `plot_podiums.py`, `plot_winning_times.py`, `plot_target_categories.py` | Rebuild the full-series benchmark, median and cutoff charts, 2025 histograms, all-edition podium and winner charts, and three 2024 category figures. The charts use one observation per race date, including the two 2016 dates. |
| `check_cohort.py` | Reconciles every ranked 2025 performance time to the workbook exports and prints the impact of switching to gun time for all three races. Pass the same downloaded archive used for preparation. |
| `update_study_tables.py` | Refreshes the marked numerical tables in the [study](../../STUDY.md) from the analysis CSVs. Use `--check` to detect stale tables. Review the written conclusions and the clock audit against the regenerated figures whenever inputs or definitions change. |

For a fixed pace, `top_percentile` is `100 × (faster + 0.5 × tied) / valid times`. Lower values are closer to the front. Hypothetical positions range from `faster + 1` to `faster + tied + 1`. The denominator counts existing timed finishers. In the 2024 10 km, 493 of 1,280 runners finished under 50:00 and none finished in exactly 50:00, giving 494th place and a top percentile of 38.52%. Category charts answer a related question using everyone who reached the target or ran faster.

Read the [complete study](../../STUDY.md) for the findings, figures and underlying aggregate tables.
