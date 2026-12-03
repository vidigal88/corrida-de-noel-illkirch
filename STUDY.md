# Who runs the Corrida de Noël, and how fast?

In Illkirch-Graffenstaden, running at five minutes per kilometre earned a better relative position in 2025 than in 2009 over both 5 km and 10 km. At the front, the picture differs by distance and sex. Understanding both findings starts with who was in the field.

[Race coverage](#race-coverage) · [Participation](#who-finishes-each-distance) · [Rank at a fixed pace](#where-does-five-minutes-per-kilometre-place-a-runner) · [Fastest 5% and crossovers](#did-it-get-harder-to-finish-in-the-fastest-5) · [Podiums](#did-podium-finishers-get-faster) · [Winning times](#how-did-winning-times-vary-by-edition) · [Interpretation](#what-can-explain-the-changes)

## Race coverage

| Distance | First and last available editions | Published rankings | Ranked finishes |
| --- | --- | ---: | ---: |
| 5 km | 2009–2025 | 15 | 6,531 |
| 10 km | 2001–2025 | 24 | 33,655 |
| Total | 24 distinct race dates | 39 | 40,186 |

The unit is one ranked finish. A returning runner can appear several times. Three additional rows record withdrawals in the 2025 10 km. Counting registrations requires a separate entry list. The archive labels the 2008 short course as 4.9 km and the 2010 course as 7 km. The postponed 2015 edition took place in February 2016, followed by another edition in December. The archive has no edition for 2020. [Race inventory](data/illkirch/manifest.csv)

## Who finishes each distance?

From 2009 to 2025 the 5 km grew from **218 to 876** ranked finishers and the 10 km from **1,586 to 1,752**. On **every one of the 15 dates** with both distances, the 5 km field included a higher share of women and a higher share of runners in the minimes, cadets and juniors categories. The median same-day gaps were **15.7** and **10.7 percentage points**, respectively.

| Share of finishers | Distance | Median across 2009, 2011, 2012, 2013, 2014 | Median across 2021, 2022, 2023, 2024, 2025 |
| --- | --- | ---: | ---: |
| Women | 5 km | 44.2% | 49.5% |
| Women | 10 km | 22.9% | 38.3% |
| Minimes, cadets and juniors | 5 km | 11.2% | 12.1% |
| Minimes, cadets and juniors | 10 km | 2.1% | 2.2% |

Each edition has equal weight. Women’s representation grew more in the 10 km. Across the full records, the median slope between pairs of editions was +6.2 percentage points per decade for the 5 km and +10.6 for the 10 km. The younger groups’ shares varied by edition but changed little between the two five-edition periods.

![Women’s and younger finishers’ shares by distance and edition](data/processed/demography_by_edition.png)

The adult field also changed. Between 2021 and 2025 the senior share rose from 24.5% to 38.7% in the 5 km and from 27.0% to 43.9% in the 10 km. The masters share fell from 49.8% to 45.4% and from 68.6% to 48.5%, respectively. This comparison uses the recent masters codes because historical veteran categories can cover different ages. [Category counts](data/processed/race_categories.csv)

**How consistent is the difference?** A two-sided exact sign test pairs the distances on each date. Under the null, a positive or negative difference is equally likely. Fifteen positive differences and no ties give p = 0.000061 for each measure, or 0.000122 each with a Bonferroni adjustment for two comparisons. This inference assumes independent signs across editions. Returning runners and persistent eligibility rules can make editions similar. The comparisons describe the sex and younger-category shares separately. [Test methodology](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm)

Each share uses finishes with a recorded value for the relevant characteristic. Nine ranked finishes lack sex and 13 lack an age category. The younger group combines MI, CA and JU, including older spellings of cadet and junior. Espoirs remain separate. [Edition counts and denominators](data/processed/demography_by_edition.csv)

## Where does five minutes per kilometre place a runner?

A 25-minute 5 km and a 50-minute 10 km represent the same pace. In the 2024 edition, the same performance could place quite differently depending on the comparison group.

| 2024 target | Overall position | Women’s senior category | Men’s senior category | Overall top percentile |
| --- | ---: | ---: | ---: | ---: |
| 25:00 over 5 km | 161st (501 finishers) | 28th (114) | 40th (67) | 31.94% |
| 50:00 over 10 km | 494th (1,280 finishers) | 44th (260) | 158th (261) | 38.52% |

**Top percentile** is the percentage of existing valid times faster than the target, counting half of any ties. Lower means closer to the front. Hypothetical positions start immediately after the faster finishers. The result tables also give the last possible position among ties. Six recorded zero times and three withdrawals are excluded from time comparisons. [5 km rankings by group](data/processed/25min_5km.csv) · [10 km rankings by group](data/processed/50min_10km.csv)

![2024 10 km finishers at or under 50 minutes by age category and sex](illkirch-10km-2024-50min-categories.png)

The chart uses “50 minutes or less.” The source shows 493 of 1,280 finishers under 50 minutes and none exactly at 50:00, so its overall percentage agrees with the percentile calculation. The published counts and rounded percentages were checked for each displayed group. The dash for Masters 8 women denotes an empty group. For Masters 6 women, one of three finishers met the target, illustrating how much one runner can affect a small category.

**How did the same pace compare over time?** In each column pair, the first number is the target’s top percentile and the second is the median finish time.

| Edition | 5 km in 25:00 | 5 km median | 10 km in 50:00 | 10 km median |
| --- | ---: | ---: | ---: | ---: |
| 2001 | — | — | 72.16% | 45:44.5 |
| 2009 | 47.25% | 25:28 | 56.94% | 48:47 |
| 2014 | 32.82% | 28:13.10 | 49.47% | 50:04.14 |
| 2024 | 31.94% | 29:20 | 38.52% | 53:16 |
| 2025 | 30.82% | 28:52.5 | 34.67% | 54:23.5 |

From 2009 to 2025, the median time became slower and the benchmark pace placed better in both races. The change also appears within each recorded sex. Between 2009 and 2025, the share finishing strictly under 25 minutes in the 5 km fell from 26.4% to 15.5% for women and from 62.2% to 50.8% for men. Over the longer 2001–2025 10 km record, the under-50 shares fell from 30.5% to 14.3% for women and from 80.5% to 52.3% for men. [Edition summaries](data/processed/race_comparison.csv)

## Did it get harder to finish in the fastest 5%?

| Edition | 5 km cutoff | 10 km cutoff |
| --- | ---: | ---: |
| 2001 | — | 36:42 |
| 2009 | 18:25 | 38:24 |
| 2024 | 18:12 | 37:18 |
| 2025 | 18:14 | 39:00 |

The cutoff is the published time at position `ceil(0.05 × valid finishers)` in ascending time order. The 5 km cutoff was 11 seconds faster in 2025 than in 2009, even as the median became slower. The 10 km cutoff was faster in 2024 than in 2009, then slower in 2025. [Edition quantiles](data/processed/distribution_quantiles.csv)

**Where does the advantage switch?** Compare the same hypothetical time in two editions, checking every whole second within their overlapping observed ranges. The last reversal is the final point where the runner switches from a better relative position in the earlier race to a better one in the later race.

| Editions | 5 km | 10 km |
| --- | --- | --- |
| 2009 vs 2024 | Last reversal between 18:41 and 18:42 | Last reversal between 40:28 and 40:29 |
| 2009 vs 2025 | Last reversal between 18:42 and 18:43 | Only 38:02 favoured 2009, by about 0.002 percentage points |

At 18:42, a 5 km runner would be in the top 6.65% in 2009 and 6.85% in 2025. One second later the respective values were 7.11% and 6.85%. Earlier crossings also occur. The last continuous interval favouring 2009 was 18:02–18:42. In the small 2009 field, one finisher moved the percentage by about 0.46 points. For the 10 km, comparing 2001 with 2025 yielded no earlier advantage anywhere on the whole-second grid. These are edition-specific boundaries. [Time-by-time comparisons](data/processed/distribution_comparisons.csv)

## Did podium finishers get faster?

This analysis compares the first three women and first three men in the 5 km and 10 km. Within each race and recorded sex group, we order finishers by their published overall rank and retain their published times. We exclude unranked withdrawals. The data cover finishers, not registrations.

To reduce the influence of one exceptional edition, we compare the **median time at each podium position** across two sets of five editions. For **both distances**, the earlier set is **2009, 2011, 2012, 2013 and 2014** and the recent set is **2021, 2022, 2023, 2024 and 2025**. The archive lists the short course as 7 km in 2010. The earliest listed 5 km is 2009, while the 10 km archive starts in 2001. The 2001–2008 10 km editions are outside the paired-period table and are represented below by the 2001 example.

Each cell shows the median for **2009, 2011–2014 → 2021–2025**. A decrease indicates a faster recent time. The same years apply to every row of the table.

| Race and group | First place, earlier → recent | Second place, earlier → recent | Third place, earlier → recent |
| --- | --- | --- | --- |
| 5 km women | 19:12 → 17:40 | 19:27 → 18:15 | 20:19 → 18:30 |
| 5 km men | 15:30 → 14:56 | 16:03 → 15:01 | 16:07 → 15:20 |
| 10 km women | 37:24 → 34:39 | 37:55.36 → 35:46 | 39:13.04 → 37:47 |
| 10 km men | 31:31.39 → 30:56 | 31:31.84 → 31:41 | 31:39.71 → 32:06 |

![Median podium times in the selected earlier and recent editions](podium-times-comparison.png)

The recent five-edition median was faster at all three positions for 5 km women, 5 km men and 10 km women. Among 10 km men, the winner's median was faster recently, while the second- and third-place medians were slower. Each cell represents only five races and can change with the editions chosen.

For a concrete single-year comparison, here are all three podium times in 2009 and 2025, listed in finishing order:

| Race and group | 2009 | 2025 |
| --- | --- | --- |
| 5 km women | 20:19, 20:21, 20:38 | 17:40, 18:15, 18:19 |
| 5 km men | 15:59, 16:03, 16:07 | 14:09, 14:17, 14:53 |
| 10 km women | 36:47, 38:23, 40:09 | 34:30, 36:01, 37:47 |
| 10 km men | 31:58, 32:52, 33:57 | 32:43, 32:52, 34:32 |

The longer 10 km archive matters. In 2001 the men's podium ran 29:45, 29:53 and 29:57, faster than the 2025 men's podium. The women's 2001 times were 35:42, 37:39 and 38:16, slower than the 2025 women's times. These examples show why the answer depends on the earlier editions chosen.

A faster podium and a slower median field time can occur in the same race. This is consistent with the idea that an event could attract both fast competitors and more recreational runners. These results do not identify why the finishers changed, or establish effects from equipment, nutrition or medicine. Race courses, conditions, timing methods and participants can differ. The first three finishers are also a small, selected sample.

## How did winning times vary by edition?

![Women's and men's winning times in the Illkirch 5 km and 10 km by race date](winning-times-by-edition.png)

Each dot gives the published time of the first finisher by overall rank within the recorded women's or men's group. The 5 km panel covers 15 races from 2009 to 2025, and the 10 km panel covers 24 from 2001 to 2025. Both use the actual race date, including February and December 2016. Gaps mark missing editions in the selected distance. The time axes differ between panels. [Source times and ranks](data/processed/podiums.csv)

| Race and group | First available win | Fastest win in the archive | 2025 win |
| --- | ---: | ---: | ---: |
| 5 km women | 20:19 (2009) | 17:07 (2018) | 17:40 |
| 5 km men | 15:59 (2009) | 14:09 (2025) | 14:09 |
| 10 km women | 35:42 (2001) | 34:23 (2024) | 34:30 |
| 10 km men | 29:45 (2001) | 29:29 (2004) | 32:43 |

**5 km.** Both 2025 winners finished faster than their 2009 counterparts. The women's 2025 time was 2 minutes 39 seconds faster than in 2009, although the fastest women's win came in 2018. The men recorded their two fastest wins in the last two editions, 14:16 in 2024 and 14:09 in 2025.

**10 km.** The women's three fastest wins came in 2023, 2024 and 2025. The men's series tells a different story. The 2004 winner ran 29:29, and the 2025 winner ran 32:43. Even so, the median men's winning time improved from 31:31.39 in 2009 and 2011–2014 to 30:56 in 2021–2025. Both observations are possible because that earlier five-edition period excludes 2004 and the recent median represents five winners.

**Conclusion.** Recent editions produced the fastest men's 5 km and women's 10 km wins in the archive. The women's 5 km also improved relative to 2009, with its best time in 2018. For the men's 10 km, the evidence for improvement depends on the baseline. Each point describes one winner on one day, so the series cannot isolate changes in training, equipment or race conditions.

## What can explain the changes?

A larger field with more recreational runners could have a slower median alongside faster podium times. The recorded growth in finishes and the change in field composition fit that explanation. Establishing why entrants chose a distance, or how training, shoes, nutrition and sports medicine affected their times, would require evidence beyond one event’s rankings. Whether the full time distribution is right-skewed also remains open. Answering that question requires examining the long tail of slower times in each distance and edition.

[Download and reproduce the analyses](data/illkirch/README.md) · [Python scripts](scripts/) · [Aggregate result tables](data/processed/)
