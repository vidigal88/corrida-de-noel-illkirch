# Who runs the Corrida de Noël, and how fast?

Women made up a larger proportion of 5 km finishers than of 10 km finishers on every one of their 15 shared race dates in Illkirch. On the eight dates with all three distances, the half marathon had the lowest proportion. By 2025 women made up **57% of 5 km finishers, 46% of 10 km finishers and 34% of half-marathon finishers**.

In 2025, a pace of **5:00 per kilometre** would have placed a runner in the **top 31% of the 5 km, 35% of the 10 km and 31% of the half marathon**.

## Which races and finishers are included?

The study covers **46,416 ranked finishes of all ages**, including juniors, younger runners and finishers with an unknown age category. A person who finished more than one race appears once in each ranking. Demographics use ranked finishes. Pace calculations use the **46,410 positive finishing times**. Six ranked entries have zero times and 12 other entries have no rank (ten withdrawals and two disqualifications). Registration and starter totals answer different questions. [Race inventory](data/illkirch/manifest.csv)

<!-- table: coverage -->

| Distance | First–latest ranking | Editions | Ranked finishes | Valid times |
| --- | --- | --- | --- | --- |
| 5 km | 2009–2025 | 15 | 6,531 | 6,530 |
| 10 km | 2001–2025 | 24 | 33,655 | 33,650 |
| Half marathon | 2017–2025 | 8 | 6,230 | 6,230 |

<!-- end table -->

We compare distances on the **same race date**. For change within a distance, we show every available edition from its first ranking through **7 December 2025**. The first 5 km ranking is from 2009, the first 10 km from 2001 and the first half marathon from 2017. The half-marathon dates are 2017–2019 and 2021–2025. The 2008 short race was 4.9 km and the 2010 short race was 7 km. The postponed 2015 edition ran in February 2016, followed by another edition in December. The archive has no 2020 ranking. [Collection guide](data/illkirch/README.md)

## Did the distances attract different proportions of women?

**Yes. On all 15 shared dates, women made up a larger share of the 5 km field than of the 10 km field.** Averaging the difference across those dates, the 5 km had about **16 more women per 100 finishers**. Each edition counts once, so a large edition has the same influence as a small one. On all eight dates with a half marathon the ordering was 5 km, then 10 km, then half marathon. Over those eight dates the 5 km averaged about 22 more women per 100 finishers than the half marathon, and the 10 km about nine more.

<!-- table: women -->

| Distance | Women in first available edition | Women / known-sex finishers in 2025 | Women in 2025 |
| --- | --- | --- | --- |
| 5 km | 41.7% (2009) | 496 of 876 | 56.6% |
| 10 km | 16.7% (2001) | 813 of 1,752 | 46.4% |
| Half marathon | 21.3% (2017) | 536 of 1,562 | 34.3% |

<!-- end table -->

![Women among ranked finishers of all ages, 2001–2025. The dashed red line marks 50%.](data/processed/demography_by_edition.png)

Above the **dashed red 50% line**, more women than men finished the race. In the 5 km, women first crossed that line in **2013** (196 of 391). Their share later fell below it. In **2023 it was 46.5%**, rising to **55.9% in 2024** and **56.6% in 2025**. The 10 km came closest to parity in 2025, when 813 women and 939 men finished. Across the archive, nine ranked finishers have no recorded sex. They count toward field size, and the percentages above use finishers whose sex was recorded. [Edition counts and percentages](data/processed/demography_by_edition.csv)

## How did the age mix differ?

The 5 km included a higher share of **juniors, cadets and minimes combined** than the 10 km on all 15 shared dates. The half marathon had the smallest share on all eight dates with all three races. Eligibility helps explain the difference. In 2025 the youngest eligible birth years were **2012 for the 5 km, 2010 for the 10 km and 2008 for the half marathon**. The 2024 rules also opened the shorter distances to younger categories. These field differences reflect who could enter as well as who chose a distance and finished. [2025 entry limits](https://forms.registration4all.com/EventRegistration/Register_Sport_Event.aspx?EventID=215799&RORG=LSCAL) · [2024 organizer rules, article 3](https://assets.zyrosite.com/AoPezaQ1q1SZBEkR/ra-glement_corrida_2024.pdf-A85wykDP7esw9Jzv.pdf)

The table compares **2021 → 2025**, when all three races used modern masters categories. Each percentage uses finishers with a recorded category in that race and year. In 2025, juniors and younger runners turned 18 or younger during the calendar year, espoirs turned 19–21, seniors 22–33 and masters 34 or older. Exact ages on race day depend on birthdays. Thirteen ranked finishes lack a category across the whole archive. [Full age brackets](#what-do-the-age-categories-mean)

<!-- table: ages -->

| Distance | Junior or younger | Espoirs | Seniors | Masters |
| --- | --- | --- | --- | --- |
| 5 km | 21.5% → 9.4% | 4.2% → 6.5% | 24.5% → 38.7% | 49.8% → 45.4% |
| 10 km | 2.2% → 2.3% | 2.2% → 5.3% | 27.0% → 43.9% | 68.6% → 48.5% |
| Half marathon | 0.7% → 0.8% | 2.4% → 7.0% | 29.2% → 41.2% | 67.8% → 51.0% |

<!-- end table -->

The senior share grew and the masters share fell in all three distances between those editions. The biggest change among the younger categories came in the 5 km. Juniors and younger finishers went from **87 of 404** in 2021 to **82 of 876** in 2025. Their share more than halved while their number changed little. The full edition tables retain the historical labels, including the older veteran categories whose boundaries changed. [Counts by date, category and sex](data/processed/race_categories.csv) · [Edition denominators](data/processed/demography_by_edition.csv)

## How do finishing times vary by age category?

The 2025 results below show the distribution for **each recorded age category**, separately for women and men at all three distances. The label gives the number of finishers with a valid time and the median time. Each box covers the middle 50% of times and the red line marks the median. Whiskers extend to observations within 1.5 times the box width. Dots beyond the whiskers are individual recorded times.

![Finishing-time distributions by age category and sex in the three 2025 races](age-time-distributions-2025.png)

The boxplot includes every category. For the comparison below, a category qualifies when at least **15 finishers of the same sex** recorded a valid time in that distance. The table shows the qualifying category with the lowest median in each panel.

| Distance | Women’s category | Median time | Women in category | Men’s category | Median time | Men in category |
| --- | --- | --- | ---: | --- | --- | ---: |
| 5 km | Masters 2 (M2) | 29:50.5 | 38 | Cadet (CA) | 20:43 | 15 |
| 10 km | Masters 2 (M2) | 55:51 | 51 | Junior (JU) | 48:01.5 | 20 |
| Half marathon | Masters 2 (M2) | 2:02:08 | 51 | Espoir (ES) | 1:46:30 | 68 |

Among the qualifying groups in 2025, Masters 2 women had the lowest median at all three distances. For men, cadets had the lowest median in the 5 km, juniors in the 10 km and espoirs in the half marathon. Some gaps were small. In the men’s half marathon, just nine seconds separated the espoir median (1:46:30) from the Masters 1 median (1:46:39).

In the women’s 5 km panel, the middle half of the 209 seniors finished between **27:16 and 34:47**. The middle half of the 59 Masters 0 finishers fit entirely inside that interval, from **28:23 to 34:08.5**. The red median lines are just 36 seconds apart. This overlap shows how much finishing times can vary even among runners in the same age category.

Across the three distances, among 2025 senior women the median was **30:46** in the 5 km, **58:29** in the 10 km and **2:04:39** in the half marathon. For senior men the corresponding medians were **23:43**, **49:28** and **1:49:02**. These compare different people and races.

### How did category medians change?

The comparison covers **2021–2025**, five shared editions in which the source uses modern M0–M10 labels for masters. Earlier editions use broader veteran groups with different boundaries, and a senior category that included older runners before M0 appeared. We therefore do not join the older and newer labels in one series. A category represents a new set of finishers each year, and category assignment uses birth year rather than exact race-day age. The modern categories are comparable as approximate age bands across these editions, with the published categories and season rules as the reference. [Historical masters definitions](https://www.athle.fr/Reglement/Reglementation_Hors-Stade_2019.pdf) · [2025–26 category definitions](https://www.lecacb.fr/wp-content/uploads/2025/07/Informations-inscriptions-2025-2026.pdf)

For senior women, the 10 km median rose from **54:57 in 2021** to **58:29 in 2025**, and the half-marathon median rose from **1:55:16.5** to **2:04:39**. For senior men, those medians rose from **46:24 to 49:28** and from **1:41:16 to 1:49:02**. In the 5 km, the senior women’s median fell from **31:54.5 to 30:46**, while the senior men’s median rose from **23:08 to 23:43**. The results describe finishers in each edition and do not establish how the same runners changed with age.

The analysis includes ranked finishers of all ages with recorded sex, category and a valid time. Four ranked 10 km entries in 2021–2022 have missing categories and cannot be assigned to a category. All 4,190 ranked 2025 finishers are included in the distribution chart. Entry age rules differ by distance, and race conditions, route changes and time cutoffs can also affect the observed fields. [Category definitions](#what-do-the-age-categories-mean) · [Edition-level medians and counts](data/processed/age_time_by_edition.csv) · [Analysis code](scripts/analyze_age_times.py)

## How did the median finishing time change from the first edition to 2025?

For each distance, we compare the first available ranking with 2025, using all ranked finishers with a valid time and combining women and men of all ages. The median was higher in 2025 for all three distances. The table compares two editions per distance. [Median times for every edition](data/processed/race_comparison.csv)

<!-- table: typical -->

| Distance | First available median (year) | 2025 median | Change in median | Timed finishers in 2025 | 2025 median pace |
| --- | --- | --- | --- | --- | --- |
| 5 km | 25:28 (2009) | 28:52.5 | 3:24.5 longer | 876 | 5:47/km |
| 10 km | 45:44.5 (2001) | 54:23.5 | 8:39 longer | 1,752 | 5:26/km |
| Half marathon | 1:47:57 (2017) | 1:55:05.5 | 7:08.5 longer | 1,562 | 5:27/km |

<!-- end table -->

Half of the field finished on either side of the median, allowing for ties. The pace alongside it uses the standard length of each distance, including **21.0975 km** for the half marathon, and is rounded to the nearest second per kilometre.

![Median finishing times for women and men by race date, with one panel per distance](median-finishing-times-by-edition.png)

Women and men each took longer at the median in 2025 than in the first available edition at every distance. The largest increases were in the 10 km. From 2001 to 2025 the women’s median rose from **52:38 to 58:46** and the men’s from **44:31.5 to 49:33**. The series also shows reversals. From 2024 to 2025, the 5 km median fell for both women and men, while the 10 km and half-marathon medians rose for both. Each point describes the finishers with a recorded sex and valid time on that race date. [Median times and field sizes by sex and edition](data/processed/median_times_by_sex.csv)

![Finishing-time distributions with median time, median pace and the 5:00/km benchmark for each race](finish-time-distributions-2025.png)

Each bar gives the percentage of that race’s finishers in a time interval. The intervals span five minutes for the 5 km and 10 km and ten minutes for the half marathon. The red median line lies to the right of the dashed 5:00/km line in all three races. More than half the field ran slower than 5:00/km in each.

**Do the distributions stretch farther toward slow times?** The clearest case is the 10 km. Across all 24 editions, exceptionally long finishing times pulled the distribution toward the slower end. The half marathon showed that pattern in seven of eight editions. In the 5 km a few slow finishes also often stretched the tail, even when the middle half of the field spread farther toward faster times. A single description of the shape would miss that distinction. The two measures are defined in the methods below. [Distribution shape by edition](data/processed/distribution_shape.csv)

## Where would 5:00 per kilometre place a runner?

<!-- table: placement -->

| Distance | Finish at 5:00/km | Place in first available edition | Place in 2025 |
| --- | --- | --- | --- |
| 5 km | 25:00 | top 47% (2009) | top 31% |
| 10 km | 50:00 | top 72% (2001) | top 35% |
| Half marathon | 1:45:29.25 | top 44% (2017) | top 31% |

<!-- end table -->

In the **2025 5 km**, exactly **270 of 876** finishers ran faster than 25:00 and nobody ran exactly 25:00. A runner at that pace would slot in **271st**, roughly the **top 31%**. The same pace put a runner closer to the front in 2025 than in the first available edition of each distance. The chart follows that one pace through every edition. [Times, ties and field sizes](data/processed/race_comparison.csv)

![Relative placement at 5:00/km at every edition of the 5 km, 10 km and half marathon](pace-placement-by-edition.png)

Placement also depends on the comparison group. In the **2024 10 km**, 493 of 1,280 finishers ran under 50:00, and nobody tied the target. That time would have placed **494th overall**. In the senior category, it would have placed **44th among women** or **158th among men**. On the same date the equivalent pace would have placed **161st in the 5 km** (501 finishers) and **368th in the half marathon** (1,089 finishers). The three category charts show the number finishing **at or below** the target out of all timed finishers in each group. [5 km categories](illkirch-5km-2024-25min-categories.png) · [10 km categories](illkirch-10km-2024-50min-categories.png) · [Half-marathon categories](illkirch-21km-2024-6329.25sec-categories.png)

## Did it get harder to finish in the fastest 5%?

Only the **men’s 5 km** required a faster time in 2025 than in its first recorded edition. The women’s 5 km cutoff was almost identical in 2009 and 2025. In both the 10 km and the half marathon, the 2025 cutoffs were slower for women and men than in their respective first editions.

Each cutoff is calculated within the women’s or men’s field on that race date. For example, 496 women and 380 men recorded a time in the 2025 5 km. The 25th-fastest woman ran **21:29** and the 19th-fastest man ran **17:09**. A finisher who matched or beat the cutoff for their field qualified. The position is rounded up to a whole finisher, and ties at the cutoff are included.

<!-- table: cutoffs -->

| Distance | Field | First edition | 2025 | Change in cutoff time | Fastest cutoff (race date) |
| --- | --- | --- | --- | --- | --- |
| 5 km | Women | 21:27 (2009) | 21:29 | 0:02 slower | 19:58.42 (2019-12-08) |
| 5 km | Men | 17:37 (2009) | 17:09 | 0:28 faster | 16:26 (2022-12-11) |
| 10 km | Women | 43:30 (2001) | 45:51 | 2:21 slower | 42:25 (2022-12-11) |
| 10 km | Men | 36:22 (2001) | 37:38 | 1:16 slower | 35:41 (2024-12-08) |
| Half marathon | Women | 1:38:01 (2017) | 1:40:29 | 2:28 slower | 1:28:53 (2022-12-11) |
| Half marathon | Men | 1:25:04 (2017) | 1:25:12 | 0:08 slower | 1:21:50 (2021-12-12) |

<!-- end table -->

![Women’s and men’s fastest-5% cutoff times by race date, with one panel per distance](fastest-five-percent-by-edition.png)

The fastest cutoffs often came between the first and last editions. In the 10 km, women needed **42:25 in 2022** and men needed **35:41 in 2024**, the quickest cutoffs in their respective series. These comparisons describe what it took to qualify among the finishers present on each day. [Cutoffs, field sizes and cutoff positions for every edition](data/processed/fastest_five_by_sex.csv)

## Did podium finishers get faster?

The lines show **first, second and third place** in each recorded sex group, using the published ranking. To ask when it took the fastest run to earn a podium place, follow the **third-place line**. The ring marks the fastest published third-place time in each panel.

![Six time series showing first, second and third for women and men at every available edition](podium-times-comparison.png)

<!-- table: podiums -->

| Distance | Fastest women’s third place | Fastest men’s third place |
| --- | --- | --- |
| 5 km | 18:16 (2018) | 14:53 (2025) |
| 10 km | 36:32 (2024) | 29:57 (2001) |
| Half marathon | 1:24:44 (2022) | 1:10:10 (2021) |

<!-- end table -->

Comparing each distance’s first recorded edition with 2025, **all three places were faster in 2025 for women at all distances, and for men in the 5 km and half marathon**. All three men’s 10 km places were slower in 2025 than in 2001. Each distance and sex group reached its fastest third place in a different year. The results describe the performances required on those days. Course, conditions and who turned up also affect the level of a podium. [All 282 podium places](data/processed/podiums.csv)

**Winning and making the podium can peak in different years.** In the half marathon the fastest women’s win was **1:18:57.17 in 2019**, while the fastest women’s third place came in 2022. For men the fastest win was **1:07:44 in 2022** and the fastest third place came in 2021. In the 10 km the fastest women’s win was **34:23 in 2024** and the fastest men’s win was **29:29 in 2004**. The men’s 5 km mark was **14:09 in 2025**. The women’s 5 km winners in 2018 and 2019 both ran about **17:07**. The 2018 source gives whole seconds, while 2019 reports **17:07.48**. That precision leaves the ordering of those two performances uncertain. [Winning times by edition](winning-times-by-edition.png)

## Did the podium and fastest 5% get harder to reach as 5:00/km runners moved up?

In the **men’s 5 km**, all three patterns appeared together. Across 15 editions, third place got about **6 seconds faster per year**, the fastest-5% cutoff got **4 seconds faster per year**, and a 25-minute finish moved **0.29 percentage points closer to the front per year**. In the **women’s 5 km**, both competitive cutoffs also got faster, but a 25-minute finish moved **0.47 points farther back per year**.

The table uses every recorded edition of each distance. For the three time columns, a minus sign means a faster time. For placement, a minus sign means that fewer finishers of the same sex were ahead at 5:00/km, counting ties at half weight. For example, a move from the top 35% to the top 34% is a one-percentage-point improvement. Absolute place also depends on field size.

<!-- table: trends -->

| Distance | Field | Years (editions) | Third place (s/yr) | Fastest 5% (s/yr) | Median (s/yr) | 5:00/km placement (pp/yr) |
| --- | --- | --- | --- | --- | --- | --- |
| 5 km | Women | 2009–2025 (15) | -10.01 | -8.87 | +8.11 | +0.47 |
| 5 km | Men | 2009–2025 (15) | -5.88 | -4.01 | +3.10 | -0.29 |
| 10 km | Women | 2001–2025 (24) | -6.01 | +0.86† | +9.81 | -0.40 |
| 10 km | Men | 2001–2025 (24) | -0.99 | -0.56† | +8.62 | -0.90 |
| Half marathon | Women | 2017–2025 (8) | -33.02 | +17.46† | +45.68 | -0.42† |
| Half marathon | Men | 2017–2025 (8) | -15.13† | +2.09† | +36.98 | -1.40 |

<!-- end table -->

**How is the annual change calculated?** Take the women’s 10 km. In each of 24 editions, we recorded the time needed to finish among the fastest 5% of women. That cutoff went from 43:30 in 2001 to 44:00 in 2002, about 30 seconds slower per year for this pair. We repeat the calculation for every possible pair, dividing each time difference by the actual elapsed years. We sort the resulting 276 rates and take their median. This gives **+0.86 seconds per year** across the series (the Theil–Sen slope). The same calculation applies to the other columns. For placement, the input is a percentage, so its annual change is in percentage points. The two 2016 race dates are separate observations.

**What does † mean?** The table uses all editions. As a sensitivity check, we recalculate the trend after temporarily leaving out each edition in turn. For the women’s 10 km cutoff, leaving out 2025 gives **−0.28 seconds per year** and leaving out 2024 gives **−0.20**, compared with **+0.86** using all editions. Either omission changes the answer from slightly slower to slightly faster. A † flags a direction that reverses or reaches zero in this check. For this cutoff, the data support no clear direction. The check measures sensitivity to one edition and provides no test of statistical significance. [Trend estimates and leave-one-edition-out ranges](data/processed/field_trends.csv) · [Calculation](scripts/analyze_field_trends.py)

- **5 km (2009–2025).** The median got slower for both sexes. For women, the share finishing ahead of 25:00 grew even as the median moved later. The median tracks the middle finisher, whereas placement at 25:00 depends on how many women finished ahead of that particular time.
- **10 km (2001–2025).** Third place got faster, particularly for women. Both fastest-5% slopes were under one second per year in magnitude and changed direction when one edition was omitted. A 50-minute finish moved closer to the front for both sexes.
- **Half marathon (2017–2025).** Women’s third place got faster across the eight editions. The men’s third-place trend also pointed toward faster times, but its direction depended on the edition omitted. The fastest-5% cutoff tended toward slower times for both sexes, with both directions sensitive to single editions. At 1:45:29.25, placement improved for men and tended to improve for women, whose estimate was also sensitive to one edition.

## Conclusions

**Who finishes?** Women’s share increased from the first available edition to 2025 in all three distances. The 5 km consistently had the highest share on shared dates and a women’s majority in **2024 and 2025**. The 10 km rose from **16.7% in 2001 to 46.4% in 2025**. The half marathon rose from **21.3% in 2017 to 34.3% in 2025**. The 5 km also reached a younger field, helped by entry rules that allowed younger runners.

**Age and finishing times.** The 2025 distributions overlap across age categories. Between 2021 and 2025 senior medians rose in the 10 km and half marathon for both women and men. In the 5 km they fell for senior women and rose for senior men. Small category counts and changes in who finished limit broader interpretation.

**How has performance changed?** Across editions, third-place times tended to get faster in all six fields. Only in the 5 km did the fastest-5% cutoff consistently trend faster for both sexes under the leave-one-edition-out check. Placement at 5:00/km tended to improve in five fields, with the women’s 5 km the exception.

**First versus last edition.** A 5:00/km runner placed closer to the front in 2025 than in the earliest available field for every distance. Only the men’s 5 km required a faster time to reach the fastest 5% in 2025 than in its first recorded edition. At the podium, five of the six distance and sex groups had faster first, second and third places in 2025 than in their first edition. The men’s 10 km had its fastest third place at the start of the archive.

**What might explain it?** In all three distances, more people finished in 2025 than in the first available edition, and the median finisher took longer. One possible explanation is that the race attracted a wider public. Race results record who finished and how long they took. Explaining *why* would require evidence about training, participation motives, footwear, nutrition, weather and course changes. [Comparison of median finishing times](#how-did-the-median-finishing-time-change-from-the-first-edition-to-2025)

## Methods and source notes

### How comparisons were calculated

- **Sex and age.** Each date contributes one difference in proportions per pair of distances. The reported average is the arithmetic mean of those differences. The median gives the middle date after sorting the differences and is less sensitive to an unusual edition. For the 5 km versus 10 km women’s comparison they are 16.24 and 15.72 percentage points, respectively.
- **Sign test.** The test asks whether the same distance tends to have the higher share across paired dates. Under the null, either distance is equally likely to have the higher share on a non-tied date. It does not test for a 50/50 split within a race. We apply a two-sided exact sign test to women’s share and espoir share for each of the three distance pairs, omit tied dates, and adjust for six tests using Bonferroni. Shared rules and returning runners limit the independence assumption. [Calculation](scripts/analyze_demographics.py)
- **Pace and placement.** We count faster times plus half of exact ties, then divide by the number of valid times. A smaller percentage is closer to the front. Hypothetical equal times can occupy a range of positions. The half-marathon benchmark is fixed at **1:45:29.25** for comparability across editions. The 2024 rules list the course at 21.147 km, so the fixed time represents nominal half-marathon pace. [Placement code](scripts/analyze_target_time.py) · [2024 course lengths, article 2](https://assets.zyrosite.com/AoPezaQ1q1SZBEkR/ra-glement_corrida_2024.pdf-A85wykDP7esw9Jzv.pdf)
- **Fastest 5% and podiums.** The cutoff is the published time at position `ceil(0.05 × valid times)` after sorting ranked finishers with valid times within each distance, date and recorded sex (F or M). Ties can put additional runners on the cutoff. Podiums use official overall rank within each recorded sex group. The optional period-median table identifies the editions used for each historical comparison. [Cutoffs by sex](data/processed/fastest_five_by_sex.csv) · [Supplementary podium period medians](data/processed/podium_period_medians.csv)
- **Crossover times.** To reproduce the earlier question about when a runner would have placed better in an older field, the supplement compares every whole second within the observed time ranges shared by two editions. For first edition versus 2025 the last second favouring the earlier field was **18:42 for the 5 km** and **2:59:50 for the half marathon**. No tested second favoured the 2001 10 km. The direction can switch several times, so a last crossover alone cannot predict placement for every faster runner. [Time-by-time calculations](data/processed/distribution_comparisons.csv)

For the women’s comparison, the 5 km exceeded the 10 km on **15 of 15** dates (adjusted p = 0.00037). Each shorter distance exceeded the half marathon on **eight of eight** dates (adjusted p = 0.0469 for each pair). For espoirs, the shorter distance had the higher share on **15 of 15** dates for 5 km versus 10 km, **seven of eight** for 5 km versus half marathon and **three of eight** for 10 km versus half marathon (adjusted p = 0.00037, 0.422 and 1.00). The descriptive date counts apply directly to these editions.

### How we checked the shape of the distributions

Moment skewness weights large deviations from the mean heavily, so a few long times can pull it upward. Quartile skewness looks at the middle half of the field. A positive value means the gap from the median-ranked time to the 75th percentile exceeds the gap from the 25th percentile to the median-ranked time. We evaluate each edition separately. Quartiles use observed ranked times, while reported median finishing times average the two central times for even-sized fields. [Distribution calculations](scripts/compare_distributions.py)

<!-- table: skew -->

| Distance | Longer slow tail (moment skewness > 0) | Middle half stretches farther toward slow times (quartile skewness > 0) |
| --- | --- | --- |
| 5 km | 13 of 15 | 2 of 15 |
| 10 km | 24 of 24 | 20 of 24 |
| Half marathon | 7 of 8 | 5 of 8 |

<!-- end table -->

### What do the age categories mean?

French athletics categories follow **sporting season and birth year**. These are the brackets for the **7 December 2025 race**, using the 2025–26 season. The age is the age reached during calendar year 2025. A runner whose birthday fell after the race was one year younger on race day. Juniors therefore include some adults. Older results use veteran labels such as V1 or VET 1, whose boundaries depend on the season. [2025–26 category definitions](https://www.lecacb.fr/wp-content/uploads/2025/07/Informations-inscriptions-2025-2026.pdf) · [Complete masters brackets](https://fenschmoselle.athle.fr/asp.net/espaces.news/news.aspx?id=362196) · [Earlier category example](https://occba.athle.fr/asp.net/espaces.html/html.aspx?id=22264)

| Category | Code | Birth years for the 2025 race | Approximate age in 2025 |
| --- | --- | --- | --- |
| Minimes | MI | 2011–2012 | 13–14 |
| Cadets | CA | 2009–2010 | 15–16 |
| Juniors | JU | 2007–2008 | 17–18 |
| Espoirs | ES | 2004–2006 | 19–21 |
| Seniors | SE | 1992–2003 | 22–33 |
| Masters 0 | M0 | 1987–1991 | 34–38 |
| Masters 1 | M1 | 1982–1986 | 39–43 |
| Masters 2 | M2 | 1977–1981 | 44–48 |
| Masters 3 | M3 | 1972–1976 | 49–53 |
| Masters 4 | M4 | 1967–1971 | 54–58 |
| Masters 5 | M5 | 1962–1966 | 59–63 |
| Masters 6 | M6 | 1957–1961 | 64–68 |
| Masters 7 | M7 | 1952–1956 | 69–73 |
| Masters 8 | M8 | 1947–1951 | 74–78 |
| Masters 9 | M9 | 1942–1946 | 79–83 |
| Masters 10 | M10 | 1941 or earlier | 84 and older |

### Why were there two 10 km starts in 2025, and which clock did we use?

The 10 km had two waves at **08:20 and 08:45**, the half marathon two at **09:10 and 09:30**, and the 5 km one start at **09:50**. The organizer redesigned courses to improve flow and safety, and the local press reported 4,800 registrations across distances. Staggering starts is consistent with managing that volume. The available sources give no assignment rule or specific reason for the 25-minute interval. Earlier editions also used waves. [2025 schedule](https://www.le-sportif.com/calendrier/215799/corrida-de-noel-2025-illkirch-graffenstaden/course-a-pied-sur-route/) · [Organizer announcement](https://apavig.fr/evenements-apavig/corrida-de-noel-2025/) · [Pre-race report](https://www.dna.fr/sport/2025/12/03/corrida-de-noel-illkirch-change-de-braquet)

The study uses **Temps**, the workbook’s performance time. In the 10 km, gun time exceeded performance time by at least 25 minutes for **924 of 1,752** finishers. In the half marathon the difference was at least 20 minutes for **733 of 1,562**. An individual runner’s wave cannot be inferred reliably from that difference alone. Earlier clock conventions are unevenly documented. The 2024 rules specify timing from crossing the start line. [2024 rules, article 7](https://assets.zyrosite.com/AoPezaQ1q1SZBEkR/ra-glement_corrida_2024.pdf-A85wykDP7esw9Jzv.pdf) · [Workbook clock check](scripts/check_cohort.py)

| 2025 distance | Median performance time | Median gun time | 5:00/km placement using performance time | Using gun time |
| --- | ---: | ---: | ---: | ---: |
| 5 km | 28:52.5 | 29:39 | top 30.82% | top 29.11% |
| 10 km | 54:23.5 | 1:15:15 | top 34.67% | top 28.65% |
| Half marathon | 1:55:05.5 | 2:06:08 | top 30.86% | top 28.30% |

**Source discrepancies and provenance.** We retain 14 February 2016 for the deferred edition from the archive index, the 5 km PDF and the following day's race report. The 10 km PDF header prints 16 February. In 2025 the federation lists 1,752 10 km results and displays 811 women and 939 men in its category filter. The Le-Sportif workbook has 813 and 939 ranked finishes. The two missing from the federation's displayed sex totals remain unexplained. All 2025 performance and demographic calculations use the Le-Sportif workbook. Re-downloads of web rankings can change identifying fields. [2016 race report](https://cdn-s-www.dna.fr/pdf/b230d077-7740-4d72-99e4-0a9e0332f726/corrida-de-la-saint-valentin-illkirch.pdf) · [Federation results](https://www.athle.fr/bases/liste.aspx?frmbase=resultats&frmcompetition=298531&frmepreuve=10+Km+Route+%2F+10+Km+%2F+TCX&frmespace=0&frmmode=1) · [SHA-256 hashes of the 47 local sources](data/illkirch/snapshot.sha256)

The combined 2025 workbook used for the three distance exports has SHA-256 `494d4310c24b410c32258d1c055311e0c92d79db7fdc4f356a60b517dd65319d`. [Collection and reproduction guide](data/illkirch/README.md)
