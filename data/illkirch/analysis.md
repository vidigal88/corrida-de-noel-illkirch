# Who finishes the 5 km and 10 km?

The summaries use the downloaded 2001–2025 results, count ranked finishers rather than registrations, and treat each race result as an observation. A person who runs in multiple editions contributes multiple times. Sex and age categories are those recorded in the results. The 5 km appears in the selected archive for 15 race dates, and the 10 km for 24.

## Comparing race fields

In every edition from 2021 to 2025, the women's share was higher in the 5 km than in the 10 km. In 2025, 496 of 876 5 km finishers were women (56.6%), compared with 813 of 1,752 10 km finishers (46.4%). In 2024 the respective shares were 55.9% and 43.7%. Percentages use finishers with a recorded sex as the denominator.

The 5 km also included a higher share in the combined published MI, CA and JU categories in 2025: 82 of 876 finishers (9.4%), compared with 41 of 1,752 (2.3%) in the 10 km. These categories provide a comparison of the younger part of the fields, rather than a precise age distribution. For 2025, seniors (SE) accounted for 339 of 876 (38.7%) in the 5 km and 769 of 1,752 (43.9%) in the 10 km. Race distance may appeal to different groups, but results do not reveal participants' motivations or the demographics of people who registered but did not finish. Category definitions and course eligibility can change by year.

### Do the differences recur across editions?

On **all 15 race dates with both distances** (2009–2025), the 5 km had a higher share of women and a higher share of finishers in the minimes, cadets and juniors categories. The median within-date gap was **15.7 percentage points for women** and **10.7 points for the younger categories**. Each date has equal weight. These are two marginal comparisons. They do not establish that the age difference persists within every sex or that individuals preferred a particular race. Course eligibility can also affect the age mix.

Use a **two-sided exact paired sign test** for each comparison. Pair the races held on the same day, subtract the 10 km share from the 5 km share and count the positive and negative differences. Under the null, either sign is equally likely on a date with unequal shares. With 15 positive differences and no ties, the two-sided probability is 2 / 2¹⁵ = 0.000061 for each measure (0.000122 each after a Bonferroni adjustment for two comparisons). The test assumes independent signs across editions. Returning runners and persistent event rules can make successive editions similar, so the p-values are conditional on that assumption. The 15 observed gaps directly describe this archive. [NIST sign test methodology](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm)

### How did each field change?

Each entry below is the median of five edition-specific percentages. Both distances use exactly the same years. This gives a small race as much weight as a large one.

| Share of finishers | Distance | 2009, 2011, 2012, 2013, 2014 | 2021, 2022, 2023, 2024, 2025 |
| --- | --- | ---: | ---: |
| Women | 5 km | 44.2% | 49.5% |
| Women | 10 km | 22.9% | 38.3% |
| Minimes, cadets and juniors | 5 km | 11.2% | 12.1% |
| Minimes, cadets and juniors | 10 km | 2.1% | 2.2% |

Women's representation increased in both races, with the larger increase in the 10 km. Across all available dates the median of the slopes between pairs of editions was +6.2 percentage points per decade for the 5 km (2009–2025) and +10.6 for the 10 km (2001–2025). The younger share varied between editions, especially in the 5 km, but its five-edition median changed little in either race.

The recent adult categories show a different shift. Among finishers with a recorded category, the **senior** share rose from 24.5% in 2021 to 38.7% in 2025 for the 5 km, and from 27.0% to 43.9% for the 10 km. The **masters** share fell from 49.8% to 45.4% for the 5 km and from 68.6% to 48.5% for the 10 km. These comparisons use the recent M0–M10 labels. Historical veteran codes and modern masters codes can cover different age ranges.

![Women's and younger finishers' shares by distance and race date](../processed/demography_by_edition.png)

**Audit and reproduction.** The published demographic figures above for 2024–2025 agree with the prepared results. The demographic script reconciles each category count and the race-level sex totals against ranked rows. Across 40,186 ranked finishes, nine lack sex and 13 lack an age category. The denominator for each percentage includes finishers with a known value for that characteristic. The younger group includes MI, CA and JU and the earlier labels CADET, CADETTE and JUNIOR. Espoirs remain a separate category. Both 2016 dates count as distinct editions. Run `.venv/bin/python scripts/analyze_demographics.py` from the repository root to reproduce the tests, chart and [edition-level counts and denominators](../processed/demography_by_edition.csv).

## How did a 50-minute 10 km compare?

| Race date | Ranked finishers | Share faster than 50 minutes, with half of ties | Median published time |
| --- | ---: | ---: | ---: |
| 2001-12-09 | 1,672 | 72.16% | 45:44.5 |
| 2014-12-14 | 1,684 | 49.47% | 50:04.14 |
| 2024-12-08 | 1,280 | 38.52% | 53:16 |
| 2025-12-07 | 1,752 | 34.67% | 54:23.5 |

A 50-minute time occupied a better relative position in recent editions: about 72% of valid times were faster in 2001, compared with about 35% in 2025. The median time also rose. The 2025 median uses the mean of the two middle valid times. With ties, the displayed target statistic uses half of the times exactly at the target. Missing or zero times are excluded.

The change also appears within recorded sex groups. In 2001, 80.5% of men and 30.5% of women finished under 50 minutes. In 2025, the corresponding proportions were 52.3% and 14.3%. These figures use strict under-50 counts. Participants' ages, motivations, course conditions and timing practices may also differ across editions. The archive cannot establish whether changes in shoes, nutrition or sports medicine caused any trend, and overall finish-time distributions do not measure the performance of the same runners over time. Changes in who entered and finished may affect the distribution.

## How did a 25-minute 5 km compare?

| Race date | Ranked finishers | Share faster than 25 minutes, with half of ties | Median published time |
| --- | ---: | ---: | ---: |
| 2009-12-13 | 218 | 47.25% | 25:28 |
| 2014-12-14 | 518 | 32.82% | 28:13.10 |
| 2024-12-08 | 501 | 31.94% | 29:20 |
| 2025-12-07 | 876 | 30.82% | 28:52.5 |

The 25-minute example uses the same pace as the 50-minute 10 km. Missing or zero times are excluded, and the same half-tie rule applies.

## Audit of the 2024 chart

The chart counts finishers in 50:00 or less, divided by all ranked finishers in each group. The raw 2024 10 km CSV contains 1,280 valid ranked times and no exact 50:00 times. Recounting its sex and category rows reproduces the chart's overall value of 493/1,280, both sex totals, and every displayed category count. The displayed percentages match those fractions rounded to one decimal place. The Masters 8 women's group has no finishers, so the dash is appropriate. Several groups are small, including three women in Masters 6, so their percentages are sensitive to a single result.

## Reproduce

From the repository root, run the preparation and target-time commands in [README.md](README.md), followed by:

```sh
.venv/bin/python scripts/compare_races.py
```

[compare_races.py](../../scripts/compare_races.py) writes [race summaries](../processed/race_comparison.csv), including counts, median times and target percentiles, and [category counts](../processed/race_categories.csv) by race, distance, sex and published category. The per-sex under-50 values can also be reproduced from [the target-time output](../processed/50min_10km.csv) using the `sex` rows and `faster_than_50min / finishers_with_valid_time`. Chart counts can be reproduced from the 2024 race's overall, sex and age-category rows in that output. The chart and target-percentile convention give the same numbers for this race because there are no 50:00 ties.

## Do the fastest finishers show a different pattern?

The comparison above describes the middle of the whole 10 km field. To examine the user's hypothesis about the front of the race, the following analysis takes the time of the finisher at the 5th percentile, meaning the cutoff for the fastest approximately 5% of valid times. It uses the nearest-rank method: sort the times and take position `ceil(0.05 × number of valid times)`. The 2009 race is the earliest available 5 km and is also used as a common baseline for both distances. The 2001 race adds the earliest available 10 km baseline.

| Distance | Edition | Valid times | Fastest 5% cutoff | 50% cutoff, nearest rank |
| --- | --- | ---: | ---: | ---: |
| 5 km | 2009 | 218 | 18:25 | 25:28 |
| 5 km | 2024 | 501 | 18:12 | 29:20 |
| 5 km | 2025 | 876 | 18:14 | 28:52 |
| 10 km | 2001 | 1,672 | 36:42 | 45:44 |
| 10 km | 2009 | 1,586 | 38:24 | 48:47 |
| 10 km | 2024 | 1,280 | 37:18 | 53:16 |
| 10 km | 2025 | 1,752 | 39:00 | 54:23 |

The fastest 5% cutoff improved by 11 seconds in the 5 km from 2009 to 2025, while its midpoint became slower. In the 10 km the fastest 5% cutoff improved by 1:06 from 2009 to 2024, but was 36 seconds slower in 2025 than in 2009. The 2001 cutoff was faster than both. The nearest-rank midpoint may differ by half a second from the median elsewhere in this document, which averages the middle two times when there is an even number of finishers.

The equivalent of the 50-minute 10 km example is 25 minutes for 5 km, at the same pace. In 2009 the top-percentile measure was 47.25%, and in 2025 it was 30.82%. Within recorded sex groups, the proportion finishing strictly under 25 minutes fell from 26.4% to 15.5% among women and from 62.2% to 50.8% among men. For comparison, the same under-50 measures for the 10 km are reported above.

## Where does the relative position reverse?

We compare each whole-second time within the overlapping range of two editions. For each time, the top percentile is the percentage of valid finishers faster than the target plus half the percentage tied at the target. A larger value for the later edition means the same time would have a better relative placement in the earlier edition. A smaller value means it would have a better relative placement in the later edition. This compares relative standing, which accounts for field size. Official absolute rank and time-based relative position can differ.

For 5 km in **2009 versus 2025**, an 18:20 runner would be at the top 4.36% in 2009 and 5.59% in 2025. At 18:42 the values are 6.65% and 6.85%, while at 18:43 they are 7.11% and 6.85%. Thus **18:42–18:43 is the last whole-second reversal** in the overlapping observed range. Earlier reversals also occur, and 18:02–18:42 is the final continuous interval where the 2009 relative position is better. The 2009 field contained just 218 valid times, so a single finisher changes its percentage by about 0.46 percentage points. The crossover is a descriptive result for these two races, not a stable boundary.

For 10 km in **2001 versus 2025**, there is no whole-second time in the overlapping observed range where the earlier edition offers a better relative position. For **2009 versus 2025**, the only such whole second is 38:02, with a difference of about 0.002 percentage points. This isolated result is too small to treat as a meaningful threshold.

The outcome depends on the editions selected. For 10 km in **2009 versus 2024**, the final reversal is 40:28–40:29. At 40:00, the top percentiles are 9.71% in 2009 and 10.70% in 2024. The 2024 comparison is consistent with the hypothesis that some faster runners faced a more competitive field in that edition, while the 2025 comparison illustrates year-to-year variation.

For 5 km in **2009 versus 2024**, the final reversal is 18:41–18:42. All these boundaries are empirical one-second grid results, including the half-tie convention. They are sensitive to field size, ties and the chosen editions. They do not identify a causal effect of equipment, nutrition or medicine.

## Participation and interpretation

A broader mix of recreational runners is a plausible explanation for the slower midpoint, alongside a stronger front of the field in some editions. The archive offers some evidence compatible with increased participation: from 2009 to 2025, ranked finishers rose from 218 to 876 in the 5 km and from 1,586 to 1,752 in the 10 km. The proportion of women also increased in both races. However, the data represent one event, and a change in its number of finishers does not establish a general increase in running participation. Registrations, non-finishers, participant motivations and external changes to the event are not measured here.

To reproduce the percentile cutoffs and one-second comparisons, run:

```sh
.venv/bin/python scripts/compare_distributions.py
```

The [distribution script](../../scripts/compare_distributions.py) reads the prepared ranked results, excludes missing and zero times, preserves fractional seconds and writes [quantiles by race](../processed/distribution_quantiles.csv) and [time-by-time comparisons](../processed/distribution_comparisons.csv). It compares the earliest available 5 km, the earliest available 10 km and the shared 2009 baseline against both 2024 and 2025. These tables also allow readers to inspect the full distribution rather than selecting a single cutoff.
