# Who runs the Corrida de Noël, and how fast?

Among finishers in identifiable adult categories, five minutes per kilometre placed closer to the front in 2025 than in 2009 at both distances. The 5 km included a higher share of women on every date with both races. Conclusions about the fastest men in the 10 km depend on which earlier editions are compared.

## Which conclusions can readers rely on?

| Priority | Issue | How to read the results |
| --- | --- | --- |
| 1 | Age eligibility and the clock | Both distances use confirmed adult categories. The 2025 comparisons use the performance time. Switching to gun time adds almost 21 minutes to the 10 km median. |
| 2 | Fair comparisons over time | Compare the two distances on their 15 shared race dates. For the 10 km alone, also check the 2001–2005 baseline. The men’s podium conclusion changes with the window. |
| 3 | Precision and source disagreements | Whole-second crossovers describe two particular fields. Differences between winning times from different years can be smaller than the precision of the published clocks. The final section identifies the conflicting source dates and counts. |

## Race coverage

We use the same conservative age rule for all 39 rankings. A ranked finisher qualifies if their published category establishes that they were at least 18 on race day: espoirs, seniors, veterans or masters. The archive lacks consistent dates of birth. French categories follow sporting seasons and birth years. On 7 December 2025 the junior category included people born in 2007 and 2008, so it contained both adults and minors. We exclude the entire junior category, younger categories and missing categories. This understates the number of adults, particularly at the youngest adult ages. The youngest retained group is the espoir category. An exact analysis of *everyone* aged 18 or older would require additional age information for juniors and unknowns. [Season category table](https://ainest.athle.fr/asp.net/espaces.html/html.aspx?id=23625) · [Selection code](scripts/adult_cohort.py)

| Distance | Coverage | All ranked finishes | Retained adults | Excluded |
| --- | --- | ---: | ---: | ---: |
| 5 km | 15 dates, 2009–2025 | 6,531 | 5,702 | 829 |
| 10 km | 24 dates, 2001–2025 | 33,655 | 32,946 | 709 |

Across both distances the exclusions comprise 608 juniors, 917 cadets or minimes and 13 unknown categories. Counts represent finishes. A returning runner contributes once per race. All 38,648 retained finishes have recorded sex. Five retained 10 km finishes have a zero time. They contribute to demographic counts, leaving 38,643 valid times for pace analyses. Three additional 2025 withdrawals have no rank. All analytical tables linked below use the retained adults. The download manifest describes the complete source archive. [Race inventory](data/illkirch/manifest.csv)

## Who finishes each distance?

Between the 2009 and 2025 editions, the retained 5 km field grew from 184 to 794 and the 10 km from 1,537 to 1,711. **On all 15 shared race dates**, the women’s share was higher in the 5 km, with a median same-day gap of **17.37 percentage points**. The espoir share was also higher on all 15 dates, by a median **1.74 points**. Percentages describe the composition of finishers. Individual distance preferences, nonfinishers and registrations are separate questions.

| Share among retained adults | Distance | Median across 2009, 2011, 2012, 2013, 2014 | Median across 2021–2025 |
| --- | --- | ---: | ---: |
| Women | 5 km | 46.62% | 51.48% |
| Women | 10 km | 22.83% | 38.24% |
| Espoirs | 5 km | 4.35% | 7.18% |
| Espoirs | 10 km | 2.75% | 3.73% |

Over the **same 15 dates**, the median slope across pairs of editions was +7.21 percentage points per decade for women in the 5 km and +14.60 in the 10 km. From 2021 to 2025 the senior share rose from 31.2% to 42.7% in the 5 km and from 27.6% to 44.9% in the 10 km. Masters shares fell from 63.4% to 50.1% and from 70.2% to 49.6%, respectively. Historical veteran and modern masters labels can span different ages. [Edition denominators](data/processed/demography_by_edition.csv) · [Category counts](data/processed/race_categories.csv)

![Adult-category representation at each edition](data/processed/demography_by_edition.png)

The descriptive evidence is 15 positive paired gaps in 15 editions for each measure. A two-sided exact sign test gives p = 0.000061 per measure (0.000122 adjusted for two tests) if the signs across dates are independent and equally likely under the null. Shared event rules and returning runners limit this interpretation. Age and sex are compared separately.

**Could omitting adult juniors change the result?** The 2024 and 2025 entry rules allowed younger entrants in the 5 km. To test the effect of uncertain ages, we gave the 5 km its lowest possible women's share by counting every age-uncertain man as an adult and excluding every age-uncertain woman. We reversed those assignments in the 10 km and assigned any unknown sex in the direction that further narrowed the gap. Even under those extremes the 5 km had a higher women's share on all 15 dates, by at least **9.97 percentage points**. This bound applies to the sex comparison. The espoir figures describe one specific category and cannot establish the share of all young adults. [Age sensitivity calculation](scripts/check_cohort.py) · [2024 organizer rules, article 3](https://assets.zyrosite.com/AoPezaQ1q1SZBEkR/ra-glement_corrida_2024.pdf-A85wykDP7esw9Jzv.pdf) · [2025 entry limits](https://forms.registration4all.com/EventRegistration/Register_Sport_Event.aspx?EventID=215799&RORG=LSCAL)

## Are finishing times right-skewed?

Right skew in finish times means the distribution stretches farther toward slower times. We checked each edition separately so that changes in field size and pace across years would not determine the answer.

| Distance | Editions with positive moment skewness | Editions with positive quartile skewness |
| --- | ---: | ---: |
| 5 km, 2009–2025 | 12 of 15 | 0 of 15 |
| 10 km, 2001–2025 | 24 of 24 | 20 of 24 |

Moment skewness uses every valid time and gives considerable weight to exceptionally slow finishes. Quartile skewness compares the time from the median to the 75th percentile with the time from the 25th percentile to the median. **The 10 km shows consistent evidence of a slower tail. The 5 km finding depends on which part of the field we examine.** In 12 editions the full-field measure was positive, yet in every edition the middle half stretched farther toward faster times. Neither measure tells us whether a fixed pace placed better in an earlier year. That question requires comparing the same time against both fields. [Edition-level skewness](data/processed/distribution_shape.csv) · [Calculation](scripts/compare_distributions.py)

## Where does five minutes per kilometre place a runner?

A 25-minute 5 km and a 50-minute 10 km are equivalent paces. The top percentile is the percentage of valid adult times faster than the target, counting each exact tie as half. Lower means closer to the front. Hypothetical positions follow the faster times and are calculated within the selected field. Source overall ranks include all ages.

| Edition | 5 km top percentile | Adult median | 10 km top percentile | Adult median |
| --- | ---: | ---: | ---: | ---: |
| 2001 | — | — | 72.16% | 45:44 |
| 2009 | 45.65% | 25:55 | 56.80% | 48:48 |
| 2024 | 30.02% | 29:37 | 38.28% | 53:16 |
| 2025 | 28.72% | 29:16.5 | 34.10% | 54:34 |

In 2024, the targets placed **134th** against 443 retained 5 km finishers and **483rd** against 1,259 retained 10 km finishers. In the senior category they placed 28th among women and 40th among men for 5 km, and 44th and 158th for 10 km. From 2009 to 2025 the strict-under-target share also declined within each recorded sex at both distances. The 2024 category figures display the count reaching or beating the target and the number of valid times in each group. [5 km figure](illkirch-5km-2024-25min-categories.png) · [10 km figure](illkirch-10km-2024-50min-categories.png) · [5 km group rankings](data/processed/25min_5km.csv) · [10 km group rankings](data/processed/50min_10km.csv) · [Race summaries](data/processed/race_comparison.csv)

### Why were there two 10 km starts in 2025?

The schedule lists one 10 km with two waves at **08:20 and 08:45**, and one 5 km start at **09:50**. The organizer, APAVIG, initially opened registration to **4,000** runners across the event and redesigned courses to improve flow and safety. Days before the race, the local press reported **4,800 registrations across distances**, including 2,000 for the 10 km. Staggering runners is consistent with managing that volume. The sources checked do not give an explicit rationale for the 25-minute interval or say how runners were assigned. Two waves also existed in 2024, ten minutes apart. Course changes themselves complicate comparisons of speed. [2025 schedule](https://www.le-sportif.com/calendrier/215799/corrida-de-noel-2025-illkirch-graffenstaden/course-a-pied-sur-route/) · [Pre-race registration report](https://www.dna.fr/sport/2025/12/03/corrida-de-noel-illkirch-change-de-braquet) · [APAVIG announcement](https://apavig.fr/evenements-apavig/corrida-de-noel-2025/) · [2024 rules, articles 2 and 7](https://assets.zyrosite.com/AoPezaQ1q1SZBEkR/ra-glement_corrida_2024.pdf-A85wykDP7esw9Jzv.pdf)

The 2025 workbook supplies both `Temps` and `Temps pistolet`. We use **Temps**, the published performance time. In the retained 10 km field, 909 of 1,711 gun times exceed it by at least 25 minutes, consistent with a shared gun clock across starts. The aggregate discrepancy alone cannot establish an individual’s wave.

| 2025 adult field | Median using Temps | Median using gun time | Benchmark percentile using Temps | Using gun time |
| --- | ---: | ---: | ---: | ---: |
| 5 km | 29:16.5 | 30:01 | 28.72% | 27.08% |
| 10 km | 54:34 | 1:15:20 | 34.10% | 28.23% |

Using raw gun times would exaggerate the slowdown, particularly over 10 km. Earlier editions have uneven documentation of chip and gun conventions. The 2024 rules explicitly describe timing from crossing the start line. [Reproduce the clock and age checks](scripts/check_cohort.py)

## Did it get harder to finish in the fastest 5%?

| Edition | Adult 5 km cutoff | Adult 10 km cutoff |
| --- | ---: | ---: |
| 2001 | — | 36:42 |
| 2009 | 18:20 | 38:24 |
| 2024 | 18:12 | 37:18 |
| 2025 | 18:15 | 39:02 |

The cutoff is the time at sorted position `ceil(0.05 × valid times)`. The 5 km cutoff improved by five seconds between 2009 and 2025 despite a slower median. The 10 km cutoff was 38 seconds slower in 2025 than in 2009, although it had been 66 seconds faster in 2024 than in 2009. A faster 10 km front was apparent in 2024 and did not persist in 2025. [Edition quantiles](data/processed/distribution_quantiles.csv)

**At what time did the earlier field give a better relative placement?** We compared the top percentile at every whole second in the range of finish times covered by both editions. The table shows the *last* second at which the earlier edition placed a runner closer to the front. There can be several changes of direction before that point.

| Earlier and later editions | 5 km | 10 km |
| --- | ---: | ---: |
| 2009 and 2024 | 18:40 | 40:38 |
| 2009 and 2025 | 18:40 | No earlier advantage |
| 2001 and 2024 | No 5 km ranking | 35:44 |
| 2001 and 2025 | No 5 km ranking | No earlier advantage |

In the 2009–2025 5 km comparison, only 50 tested seconds favoured 2009. Running faster than 18:40 therefore did not guarantee better placement in 2009. For the 10 km the same target placed closer to the front in 2025 at every tested second, against both 2009 and 2001. One runner represents about 0.54 percentage points among the 184 retained 5 km finishers in 2009. Field size, timing precision and ties limit how literally to use a one-second threshold. [Time-by-time results](data/processed/distribution_comparisons.csv)

## Did podium finishers get faster?

Within each retained sex group we take the three best published overall ranks. An adult-category podium can differ from the official event podium. Each cell below shows the median for **2009, 2011, 2012, 2013 and 2014** followed by the median for **2021–2025**. The same years apply to both distances. In 2010 the short race was listed as 7 km.

| Distance and sex | First | Second | Third |
| --- | --- | --- | --- |
| 5 km women | 19:12 → 17:40 | 19:27 → 18:15 | 20:19 → 18:30 |
| 5 km men | 15:30 → 14:56 | 16:03 → 15:01 | 16:07 → 15:20 |
| 10 km women | 37:24 → 34:39 | 38:15.72 → 35:46 | 39:13.04 → 37:47 |
| 10 km men | 31:31.39 → 30:56 | 31:31.84 → 31:41 | 31:39.71 → 32:06 |

Over these common years the recent medians were faster at all three places for 5 km women, 5 km men and 10 km women. Among 10 km men, only the winner’s median was faster.

![Median adult podium times by edition window](podium-times-comparison.png)

**Baseline sensitivity.** Comparing the earliest five available 10 km editions (**2001–2005**) with **2021–2025** gives men’s first-through-third medians of **30:06, 31:18, 32:51** versus **30:56, 31:41, 32:06**. The winner and runner-up were slower recently, while third place was faster. Compared with the common-distance window, the direction reverses for first and third place. Second place was slower recently under both baselines. For women the 2001–2005 medians were 37:55, 39:21 and 40:28, all slower than the recent medians. The earliest five available 5 km editions are already the common-distance window. Each period contains just five races. [Podium medians and years](data/processed/podium_period_medians.csv) · [Podium results](data/processed/podiums.csv)

## How did winning times vary by edition?

![First retained adult times by distance and sex](winning-times-by-edition.png)

The fastest published adult wins were **17:07** for 5 km women (2018), **14:09** for 5 km men (2025), **34:23** for 10 km women (2024) and **29:29** for 10 km men (2004). The women's 5 km time in 2019 was 17:07.48. The 0.48-second difference is smaller than the reporting unit of the 2018 source. The three fastest women's 10 km times were recorded in 2023–2025. A single winner describes one athlete on one day.

## Conclusions

**Who finishes?** Across all 15 shared race dates, women and espoirs made up larger shares of the 5 km field. The women’s share increased more quickly in the 10 km over those same dates. These are differences in the composition of recorded finishes. Repeat participants, age eligibility and the absence of consistent registration and withdrawal data limit what we can infer about individual preferences.

**Has the race become more competitive?** From 2009 to 2025, five minutes per kilometre moved closer to the front at both distances, while the median finisher took longer. Over the same two editions the fastest-5% cutoff got five seconds faster in the 5 km and 38 seconds slower in the 10 km. Podium results tell a different part of the story. Recent podiums were faster for women at both distances and for 5 km men across the shared five-edition windows. For 10 km men, even the direction of change in the winning time depends on the earlier window. A single claim that runners today are faster would miss those differences.

**What explains the changes?** Larger fields and slower medians are consistent with running reaching a broader public. The archive records finish times and categories. It lacks measures of recreational status, training, footwear, nutrition and weather. The 2025 course redesign, expanded entry capacity and wave timing further limit causal interpretation.

**Source discrepancies and provenance.** We retain 14 February 2016 for the deferred edition from the archive index, the 5 km PDF and the following day's race report. The 10 km PDF header prints 16 February. In 2025 the federation lists 1,752 10 km results and displays 811 women and 939 men in its category filter. The Le-Sportif workbook has 813 and 939 ranked finishes before the adult restriction. The two missing from the federation's displayed sex totals remain unexplained. All 2025 performance and demographic calculations use the Le-Sportif workbook. Re-downloads of web rankings can change identifying fields. [2016 race report](https://cdn-s-www.dna.fr/pdf/b230d077-7740-4d72-99e4-0a9e0332f726/corrida-de-la-saint-valentin-illkirch.pdf) · [Federation results](https://www.athle.fr/bases/liste.aspx?frmbase=resultats&frmcompetition=298531&frmepreuve=10+Km+Route+%2F+10+Km+%2F+TCX&frmespace=0&frmmode=1) · [SHA-256 hashes of the 39 local sources](data/illkirch/snapshot.sha256)

The combined 2025 workbook used for the two exports has SHA-256 `494d4310c24b410c32258d1c055311e0c92d79db7fdc4f356a60b517dd65319d`. [Collection and reproduction guide](data/illkirch/README.md)
