# Are the podium finishers getting faster?

This analysis compares the first three women and first three men in the 5 km and 10 km. Within each race and recorded sex group, we order finishers by their published overall rank and retain their published times. We exclude unranked withdrawals. The data cover finishers, not registrations.

To reduce the influence of one exceptional edition, we compare the **median time at each podium position** across two sets of five editions. For **both distances**, the earlier set is **2009, 2011, 2012, 2013 and 2014** and the recent set is **2021, 2022, 2023, 2024 and 2025**. The archive lists the short course as 7 km in 2010. The earliest listed 5 km is 2009, while the 10 km archive starts in 2001. The 2001–2008 10 km editions are outside the paired-period table and are considered separately below.

Each cell shows the median for **2009, 2011–2014 → 2021–2025**. A decrease indicates a faster recent time. The same years apply to every row of the table.

| Race and group | First place, earlier → recent | Second place, earlier → recent | Third place, earlier → recent |
| --- | --- | --- | --- |
| 5 km women | 19:12 → 17:40 | 19:27 → 18:15 | 20:19 → 18:30 |
| 5 km men | 15:30 → 14:56 | 16:03 → 15:01 | 16:07 → 15:20 |
| 10 km women | 37:24 → 34:39 | 37:55.36 → 35:46 | 39:13.04 → 37:47 |
| 10 km men | 31:31.39 → 30:56 | 31:31.84 → 31:41 | 31:39.71 → 32:06 |

![Median podium times in the selected earlier and recent editions](../../podium-times-comparison.png)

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

## Winning times across every available edition

![Women's and men's winning times in the Illkirch 5 km and 10 km by race date](../../winning-times-by-edition.png)

Each dot gives the published time of the first finisher by overall rank within the recorded women's or men's group. The 5 km panel covers 15 races from 2009 to 2025, and the 10 km panel covers 24 from 2001 to 2025. Both use the actual race date, including February and December 2016. Gaps mark missing editions in the selected distance. The time axes differ between panels. [Source times and ranks](../processed/podiums.csv)

| Race and group | First available win | Fastest win in the archive | 2025 win |
| --- | ---: | ---: | ---: |
| 5 km women | 20:19 (2009) | 17:07 (2018) | 17:40 |
| 5 km men | 15:59 (2009) | 14:09 (2025) | 14:09 |
| 10 km women | 35:42 (2001) | 34:23 (2024) | 34:30 |
| 10 km men | 29:45 (2001) | 29:29 (2004) | 32:43 |

**5 km.** Both 2025 winners finished faster than their 2009 counterparts. The women's 2025 time was 2 minutes 39 seconds faster than in 2009, although the fastest women's win came in 2018. The men recorded their two fastest wins in the last two editions, 14:16 in 2024 and 14:09 in 2025.

**10 km.** The women's three fastest wins came in 2023, 2024 and 2025. The men's series tells a different story. The 2004 winner ran 29:29, and the 2025 winner ran 32:43. Even so, the median men's winning time improved from 31:31.39 in 2009 and 2011–2014 to 30:56 in 2021–2025. Both observations are possible because that earlier five-edition period excludes 2004 and the recent median represents five winners.

**Conclusion.** Recent editions produced the fastest men's 5 km and women's 10 km wins in the archive. The women's 5 km also improved relative to 2009, with its best time in 2018. For the men's 10 km, the evidence for improvement depends on the baseline. Each point describes one winner on one day, so the series cannot isolate changes in training, equipment or race conditions.

## Distribution shape

Right skew describes the shape of the **full distribution** of finish times. A long tail toward slower times is consistent with right skew. Faster or slower podium times describe changes near the fast end and do not by themselves establish whether a distribution is right-skewed. This podium comparison addresses whether the leading finishers ran faster, while the [previous distribution analysis](analysis.md) examines other parts of the field.

## Reproduce

From the repository root, prepare the data using the instructions in [README.md](README.md), then run:

```sh
.venv/bin/python scripts/analyze_podiums.py
.venv/bin/python scripts/plot_podiums.py
.venv/bin/python scripts/plot_winning_times.py
```

The [analysis script](../../scripts/analyze_podiums.py) writes [podium times for every available edition](../processed/podiums.csv) and [the two-period medians](../processed/podium_period_medians.csv). Original published time strings and overall ranks are retained in the podium file. The median is taken separately for each distance, recorded sex and podium position. The script checks that each of the five selected editions has a valid time for every position. The [chart script](../../scripts/plot_podiums.py) reads the medians and produces the figure above.

The [winning-time chart script](../../scripts/plot_winning_times.py) selects first places from the edition-level podium file.
