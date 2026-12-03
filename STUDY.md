# Who runs the Corrida de Noël, and how fast?

Among finishers in identifiable adult categories, five minutes per kilometre placed closer to the front in 2025 than in 2009 for both the 5 km and 10 km. In the half marathon the same happened between 2017 and 2025. The 5 km included a higher share of women on every date with both races. Conclusions about the fastest men in the 10 km depend on which earlier editions are compared.

## Which conclusions can readers rely on?

| Priority | Issue | How to read the results |
| --- | --- | --- |
| 1 | Age eligibility and the clock | All three distances use confirmed adult categories. The 2025 comparisons use the performance time. Switching to gun time adds almost 21 minutes to the 10 km median. |
| 2 | Fair comparisons over time | Compare 5 km and 10 km on their 15 shared dates and include the half marathon on the eight dates shared by all three. For the 10 km alone, also check the 2001–2005 baseline. The men’s podium conclusion changes with the window. |
| 3 | Precision and source disagreements | Whole-second crossovers describe two particular fields. Differences between winning times from different years can be smaller than the precision of the published clocks. The final section identifies the conflicting source dates and counts. |

## Race coverage

We use the same conservative age rule for all 47 rankings. A ranked finisher qualifies if their published category establishes that they were at least 18 on race day: espoirs, seniors, veterans or masters. The archive lacks consistent dates of birth. French categories follow sporting seasons and birth years. On 7 December 2025 the junior category included people born in 2007 and 2008, so it contained both adults and minors. We exclude the entire junior category, younger categories and missing categories. This understates the number of adults, particularly at the youngest adult ages. The youngest retained group is the espoir category. An exact analysis of *everyone* aged 18 or older would require additional age information for juniors and unknowns. [Season category table](https://ainest.athle.fr/asp.net/espaces.html/html.aspx?id=23625) · [Selection code](scripts/adult_cohort.py)

### What do the age categories mean?

The categories are assigned by **birth year and athletics season**. The ages below are approximate ages reached during the 2025 calendar year. Someone whose birthday followed race day was one year younger on 7 December. The table gives the definitions for the **2025 race**, using the 2025–26 season.

| Category | Code | Birth years for the 2025 race | Approximate age in 2025 | Included |
| --- | --- | --- | --- | --- |
| Minimes | MI | 2011–2012 | 13–14 | No |
| Cadets | CA | 2009–2010 | 15–16 | No |
| Juniors | JU | 2007–2008 | 17–18 | No. Some 2007-born juniors were already 18 |
| Espoirs | ES | 2004–2006 | 19–21 | Yes |
| Seniors | SE | 1992–2003 | 22–33 | Yes |
| Masters 0 | M0 | 1987–1991 | 34–38 | Yes |
| Masters 1 | M1 | 1982–1986 | 39–43 | Yes |
| Masters 2 | M2 | 1977–1981 | 44–48 | Yes |
| Masters 3 | M3 | 1972–1976 | 49–53 | Yes |
| Masters 4 | M4 | 1967–1971 | 54–58 | Yes |
| Masters 5 | M5 | 1962–1966 | 59–63 | Yes |
| Masters 6 | M6 | 1957–1961 | 64–68 | Yes |
| Masters 7 | M7 | 1952–1956 | 69–73 | Yes |
| Masters 8 | M8 | 1947–1951 | 74–78 | Yes |
| Masters 9 | M9 | 1942–1946 | 79–83 | Yes |
| Masters 10 | M10 | 1941 or earlier | 84 and older | Yes |

Older results use labels such as V1 or VET 1. Their age bands and historical rules need to be interpreted in the year in which they were published. The 2025 table cannot be applied retrospectively. [2025–26 birth-year categories](https://www.lecacb.fr/wp-content/uploads/2025/07/Informations-inscriptions-2025-2026.pdf) · [Earlier category example](https://occba.athle.fr/asp.net/espaces.html/html.aspx?id=22264)

| Distance | Coverage | All ranked finishes | Retained adults | Excluded |
| --- | --- | ---: | ---: | ---: |
| 5 km | 15 dates, 2009–2025 | 6,531 | 5,702 | 829 |
| 10 km | 24 dates, 2001–2025 | 33,655 | 32,946 | 709 |
| Half marathon | 8 dates, 2017–2025 | 6,230 | 6,188 | 42 |

Across all three distances the exclusions comprise 650 juniors, 917 cadets or minimes and 13 unknown categories. Counts represent finishes. A returning runner contributes once per race. All 44,836 retained finishes have recorded sex. Five retained 10 km finishes have a zero time. They contribute to demographic counts, leaving 44,831 valid times for pace analyses. Twelve additional 2025 results, including ten withdrawals and two disqualifications, have no rank. All analytical tables linked below use the retained adults. The download manifest describes the complete source archive. [Race inventory](data/illkirch/manifest.csv)

## Who finishes each distance?

Between the 2009 and 2025 editions, the retained 5 km field grew from 184 to 794 and the 10 km from 1,537 to 1,711. **On all 15 shared race dates**, the women’s share was higher in the 5 km, with a median same-day gap of **17.37 percentage points**. The espoir share was also higher on all 15 dates, by a median **1.74 points**. Percentages describe the composition of finishers. Individual distance preferences, nonfinishers and registrations are separate questions.

| Share among retained adults | Distance | Median across 2009, 2011, 2012, 2013, 2014 | Median across 2021–2025 |
| --- | --- | ---: | ---: |
| Women | 5 km | 46.62% | 51.48% |
| Women | 10 km | 22.83% | 38.24% |
| Espoirs | 5 km | 4.35% | 7.18% |
| Espoirs | 10 km | 2.75% | 3.73% |

Over the **same 15 dates**, the median slope across pairs of editions was +7.21 percentage points per decade for women in the 5 km and +14.60 in the 10 km. From 2021 to 2025 the senior share rose from 31.2% to 42.7% in the 5 km and from 27.6% to 44.9% in the 10 km. Masters shares fell from 63.4% to 50.1% and from 70.2% to 49.6%, respectively. Historical veteran and modern masters labels can span different ages. [Edition denominators](data/processed/demography_by_edition.csv) · [Category counts](data/processed/race_categories.csv)

The chart shows the **percentage of retained adult finishers recorded as women** at each race. For example, 34.39% of retained half-marathon finishers in 2025 were women. All retained adults in this dataset have recorded sex. Each line starts with the first available ranking for that distance.

![Women as a share of adult finishers at each edition](data/processed/demography_by_edition.png)

The descriptive evidence is 15 positive paired gaps in 15 editions for each measure. A two-sided exact sign test gives p = 0.000061 per measure (0.000366 adjusted for six tests across the three distance pairs and two measures) if the signs across dates are independent and equally likely under the null. Shared event rules and returning runners limit this interpretation. Age and sex are compared separately.

**Could omitting adult juniors change the result?** The 2024 and 2025 entry rules allowed younger entrants in the 5 km. To test the effect of uncertain ages, we gave the 5 km its lowest possible women's share by counting every age-uncertain man as an adult and excluding every age-uncertain woman. We reversed those assignments in the 10 km and assigned any unknown sex in the direction that further narrowed the gap. Even under those extremes the 5 km had a higher women's share on all 15 dates, by at least **9.97 percentage points**. This bound applies to the sex comparison. The espoir figures describe one specific category and cannot establish the share of all young adults. [Age sensitivity calculation](scripts/check_cohort.py) · [2024 organizer rules, article 3](https://assets.zyrosite.com/AoPezaQ1q1SZBEkR/ra-glement_corrida_2024.pdf-A85wykDP7esw9Jzv.pdf) · [2025 entry limits](https://forms.registration4all.com/EventRegistration/Register_Sport_Event.aspx?EventID=215799&RORG=LSCAL)

## What did the 2025 finishing-time distributions look like?

Each bar shows the **percentage of valid retained adult finishers** in a time interval. The 5 km and 10 km bars cover five-minute intervals. Half-marathon bars cover ten-minute intervals. The panels have different horizontal scales and should be read within each race.

![Distributions of finishing times for all three races in 2025](finish-time-distributions-2025.png)

The dashed line marks five minutes per kilometre. The red line shows the median. It lies to the right of that benchmark in every race, meaning that more than half of retained finishers took longer than the benchmark. The 5 km median was **29:16.5**. The 10 km median was **54:34** and the half-marathon median was **1:55:17**. The chart uses the workbook’s performance time and includes every valid retained time. [Plot code](scripts/plot_finish_distributions.py) · [Race summaries](data/processed/race_comparison.csv)

## Are finishing times right-skewed?

Right skew in finish times means the distribution stretches farther toward slower times. We checked each edition separately so that changes in field size and pace across years would not determine the answer.

| Distance | Editions with positive moment skewness | Editions with positive quartile skewness |
| --- | ---: | ---: |
| 5 km, 2009–2025 | 12 of 15 | 0 of 15 |
| 10 km, 2001–2025 | 24 of 24 | 20 of 24 |
| Half marathon, 2017–2025 | 7 of 8 | 5 of 8 |

Moment skewness uses every valid time and gives considerable weight to exceptionally slow finishes. Quartile skewness compares the time from the median to the 75th percentile with the time from the 25th percentile to the median. **The 10 km shows consistent evidence of a slower tail. The 5 km finding depends on which part of the field we examine.** In 12 editions the full-field measure was positive, yet in every edition the middle half stretched farther toward faster times. Neither measure tells us whether a fixed pace placed better in an earlier year. That question requires comparing the same time against both fields. [Edition-level skewness](data/processed/distribution_shape.csv) · [Calculation](scripts/compare_distributions.py)

## Where does five minutes per kilometre place a runner?

Five minutes per kilometre gives a **25:00 5 km**, **50:00 10 km**, and **1:45:29.25 half marathon**, using 21.0975 km. The top percentile is the percentage of valid adult times faster than the target, counting each exact tie as half. A lower percentage means a position closer to the front of that race.

| Race date | 5 km top percentile | Median | 10 km top percentile | Median | Half marathon top percentile | Median |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2001 | — | — | 72.16% | 45:44 | — | — |
| 2009 | 45.65% | 25:55 | 56.80% | 48:48 | — | — |
| 2017 | 30.25% | 29:12 | 44.72% | 50:57.5 | 44.27% | 1:47:57 |
| 2024 | 30.02% | 29:37 | 38.28% | 53:16 | 33.89% | 1:53:08 |
| 2025 | 28.72% | 29:16.5 | 34.10% | 54:34 | 30.58% | 1:55:17 |

The dashes indicate that the distance is outside the available ranking coverage for that year. From **2017 to 2025**, the same pace moved closer to the front in all three races. For example, in the half marathon the benchmark went from the top **44.27%** to **30.58%**, while the median became slower.

For the 2024 editions, the targets would have placed **134th of 443** adults in the 5 km, **483rd of 1,259** in the 10 km, and **366th of 1,077** in the half marathon. These are hypothetical time-based positions within the retained adult fields. Published overall ranks include other age groups. In the senior category, the positions for women and men were respectively **28th and 40th** in the 5 km, **44th and 158th** in the 10 km, and **28th and 143rd** in the half marathon. [5 km categories](illkirch-5km-2024-25min-categories.png) · [10 km categories](illkirch-10km-2024-50min-categories.png) · [Half-marathon categories](illkirch-21km-2024-6329.25sec-categories.png) · [Race summaries](data/processed/race_comparison.csv)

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

The chart below uses a different, common window for all three races, **2017–2019 and 2023–2025**. Its 5 km and 10 km values therefore differ from the table above.

![Median adult podium times by edition window](podium-times-comparison.png)

**Baseline sensitivity.** Comparing the earliest five available 10 km editions (**2001–2005**) with **2021–2025** gives men’s first-through-third medians of **30:06, 31:18, 32:51** versus **30:56, 31:41, 32:06**. The winner and runner-up were slower recently, while third place was faster. Compared with the common-distance window, the direction reverses for first and third place. Second place was slower recently under both baselines. For women the 2001–2005 medians were 37:55, 39:21 and 40:28, all slower than the recent medians. The earliest five available 5 km editions are already the common-distance window. Each period contains just five races. [Podium medians and years](data/processed/podium_period_medians.csv) · [Podium results](data/processed/podiums.csv)

## How did winning times vary by edition?

![First retained adult times by distance and sex](winning-times-by-edition.png)

The fastest published adult wins were **17:07** for 5 km women (2018), **14:09** for 5 km men (2025), **34:23** for 10 km women (2024) and **29:29** for 10 km men (2004). The women's 5 km time in 2019 was 17:07.48. The 0.48-second difference is smaller than the reporting unit of the 2018 source. The three fastest women's 10 km times were recorded in 2023–2025. A single winner describes one athlete on one day.

## What changes when we include the half marathon?

The half marathon has eight available rankings, in **2017, 2018, 2019 and 2021–2025**. It is represented as 21 in filenames and the distance column. The pace calculation uses **21.0975 km**. Like the other analyses, it includes only finishers in confirmed adult categories. The 2025 workbook has 1,562 ranked finishers and nine unranked results, with 1,550 retained adults.

### Who finishes?

The women’s share in the retained half-marathon field increased from **21.33% in 2017** to **34.39% in 2025**. On all eight shared dates it was below both the 5 km and 10 km. The median same-day gaps were **24.68 percentage points** for 5 km minus half marathon and **11.32 points** for 10 km minus half marathon. Espoirs had a higher share in the 5 km on all eight dates, with a median gap of **2.63 points**. The 10 km espoir share was higher on three of eight dates, with a median gap of **−0.21 points**. The women’s-share ordering holds on all eight dates even if age-uncertain records are assigned to minimise each gap. The smallest possible gaps are **15.69 points** for 5 km versus half marathon and **3.12 points** for 10 km versus half marathon.

The two-sided sign test gives p = 0.0078125 for each 8-of-8 result. Adjusting for all six distance-pair and demographic-measure tests gives p = 0.046875. This probability assumes independent, equally likely signs under the null. The 10 km versus half-marathon espoir test gives adjusted p = 1.0. These comparisons describe participants in one event and cannot establish the preferences of runners who did not finish. [Demography by edition](data/processed/demography_by_edition.csv)

Using the same eight dates, the median pairwise slope in women’s share was **+7.80**, **+16.61** and **+14.32 percentage points per decade** for the 5 km, 10 km and half marathon, respectively. Within the half marathon, seniors rose from **29.4% in 2021** to **41.5% in 2025**, while masters fell from **68.3% to 51.4%**. Category definitions and excluded adult juniors limit interpretation of age composition.

### Pace and distribution

Five minutes per kilometre corresponds to **1:45:29.25** for a standard half marathon. In 2017 that benchmark was in the **top 44.27%**, compared with **30.58% in 2025**. The median rose from **1:47:57** to **1:55:17**. The fastest-5% cutoff changed from **1:25:45** to **1:27:27**, while it was **1:27:51 in 2024**. A slower median and a slower cutoff do not identify why the field changed. [Benchmark by category](data/processed/6329.25sec_21km.csv) · [2024 category figure](illkirch-21km-2024-6329.25sec-categories.png)

Moment skewness was positive in **7 of 8** editions and quartile skewness in **5 of 8**. Both statistics describe the observed finish-time distribution and measure different parts of its shape. [Shape by edition](data/processed/distribution_shape.csv)

For 2017 versus 2024, the last tested whole second that gave a better relative placement in the earlier field was **2:57:25**. For 2017 versus 2025 it was **2:59:50**. The direction switches multiple times and these last points are toward the back of the fields. They do not imply that every faster time favoured 2017. [Time-by-time comparisons](data/processed/distribution_comparisons.csv)

### Podiums and timing

The chart above compares **2017–2019 with 2023–2025** for every distance. For half-marathon women, the first-through-third medians changed from **1:25:44, 1:26:32 and 1:29:03** to **1:22:35, 1:25:53 and 1:28:13**. For men, they changed from **1:13:16.16, 1:13:17.02 and 1:17:25.06** to **1:09:23, 1:13:46 and 1:16:16**. These are medians of three editions, so individual fields and course conditions can strongly affect them. The fastest recorded adult wins were **1:18:57.17** for women in 2019 and **1:07:44** for men in 2022. [Podium results](data/processed/podiums.csv)

The 2025 schedule lists half-marathon starts at **09:10 and 09:30**. The workbook’s gun time exceeded its performance time by at least 20 minutes for **732 of 1,550** retained finishers. The performance-time median was **1:55:17** and the uncorrected gun-time median was **2:06:44**. The benchmark percentile was **30.58%** using performance time and **28.00%** using gun time. We use the workbook’s performance time throughout. Earlier timing conventions remain unevenly documented. [2025 event schedule](https://www.le-sportif.com/calendrier/215799/corrida-de-noel-2025-illkirch-graffenstaden/course-a-pied-sur-route/) · [Clock checks](scripts/check_cohort.py)

## Conclusions

**Who finishes?** Across all 15 shared 5 km and 10 km race dates, women and espoirs made up larger shares of the 5 km field. Across the eight dates shared with the half marathon, the women’s share was highest in the 5 km and lowest in the half marathon. The women’s share increased more quickly in the 10 km over those same dates. These are differences in the composition of recorded finishes. Repeat participants, age eligibility and the absence of consistent registration and withdrawal data limit what we can infer about individual preferences.

**Has the race become more competitive?** From 2009 to 2025, five minutes per kilometre moved closer to the front in the 5 km and 10 km, while the median finisher took longer. Over the same two editions the fastest-5% cutoff got five seconds faster in the 5 km and 38 seconds slower in the 10 km. Podium results tell a different part of the story. Recent podiums were faster for women in the 5 km and 10 km and for 5 km men across the shared five-edition windows. For 10 km men, even the direction of change in the winning time depends on the earlier window. In the half marathon, the benchmark also placed closer to the front in 2025 than in 2017, while the fastest-5% cutoff was slower. A single claim that runners today are faster would miss those differences.

**What explains the changes?** Larger fields and slower medians are consistent with running reaching a broader public. The archive records finish times and categories. It lacks measures of recreational status, training, footwear, nutrition and weather. The 2025 course redesign, expanded entry capacity and wave timing further limit causal interpretation.

**Source discrepancies and provenance.** We retain 14 February 2016 for the deferred edition from the archive index, the 5 km PDF and the following day's race report. The 10 km PDF header prints 16 February. In 2025 the federation lists 1,752 10 km results and displays 811 women and 939 men in its category filter. The Le-Sportif workbook has 813 and 939 ranked finishes before the adult restriction. The two missing from the federation's displayed sex totals remain unexplained. All 2025 performance and demographic calculations use the Le-Sportif workbook. Re-downloads of web rankings can change identifying fields. [2016 race report](https://cdn-s-www.dna.fr/pdf/b230d077-7740-4d72-99e4-0a9e0332f726/corrida-de-la-saint-valentin-illkirch.pdf) · [Federation results](https://www.athle.fr/bases/liste.aspx?frmbase=resultats&frmcompetition=298531&frmepreuve=10+Km+Route+%2F+10+Km+%2F+TCX&frmespace=0&frmmode=1) · [SHA-256 hashes of the 47 local sources](data/illkirch/snapshot.sha256)

The combined 2025 workbook used for the two exports has SHA-256 `494d4310c24b410c32258d1c055311e0c92d79db7fdc4f356a60b517dd65319d`. [Collection and reproduction guide](data/illkirch/README.md)
