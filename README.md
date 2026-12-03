# Corrida de Noël d’Illkirch

Where does a 50-minute 10 km finish place you in the overall ranking and within your age and sex category? This project explores that question using published 5 km and 10 km results from Illkirch-Graffenstaden, France, from 2001 through 2025.

[View the 2024 chart](illkirch-10km-2024-50min-categories.png) · [Browse the race inventory](data/illkirch/manifest.csv) · [Explore the Python scripts](scripts/) · [Reproduce the download and analysis](data/illkirch/README.md)

## Study questions and answers

**1. What does the archive cover?** There are 39 published rankings across 24 race dates. The 15 five-kilometre rankings cover 2009–2025 and contain 6,531 ranked finishes. The 24 ten-kilometre rankings cover 2001–2025 and contain 33,655 ranked finishes. That gives 40,186 ranked finishes, plus three withdrawals in the 2025 10 km. A returning runner counts once for each race finished. The original question about numbers registered requires a separate count from the entry list. [Race inventory and collection notes](data/illkirch/README.md)

**2. Who finishes each distance?** On all 15 dates with both distances, the 5 km had a higher share of women and a higher share of runners in the minimes, cadets and juniors categories. The median same-day gaps were 15.7 and 10.7 percentage points respectively. Each two-sided paired sign test gave p = 0.000061 under the assumption that signs are independent across dates. Course eligibility can also affect the age mix. [Demographic analysis](data/illkirch/analysis.md#do-the-differences-recur-across-editions)

**3. Did participation change?** From 2009 to 2025, ranked finishes rose from 218 to 876 in the 5 km and from 1,586 to 1,752 in the 10 km. Comparing **2009, 2011, 2012, 2013 and 2014** with **2021, 2022, 2023, 2024 and 2025**, the median women's share rose from 44.2% to 49.5% in the 5 km and from 22.9% to 38.3% in the 10 km. The younger groups' median shares changed little. From 2021 to 2025, both races saw an increase in the senior share and a decrease in the masters share. [Counts and denominators by edition](data/processed/demography_by_edition.csv) · [Age-category findings](data/illkirch/analysis.md#how-did-each-field-change)

**4. Where would a 5:00/km runner place?** In 2024, the estimated positions were:

| Target | Overall position | Women's senior category | Men's senior category | Overall top percentile |
| --- | ---: | ---: | ---: | ---: |
| 25:00 over 5 km | 161st (501 finishers) | 28th (114) | 40th (67) | 31.94% |
| 50:00 over 10 km | 494th (1,280 finishers) | 44th (260) | 158th (261) | 38.52% |

The percentile counts the share of valid times faster than the target, with half weight for ties. Lower means closer to the front. The 2024 10 km chart was checked against the source, including every displayed category. Exactly 493 of 1,280 finished under 50 minutes and nobody finished exactly at 50:00. [5 km results by group](data/processed/25min_5km.csv) · [10 km results by group](data/processed/50min_10km.csv) · [Chart audit](data/illkirch/analysis.md#audit-of-the-2024-chart)

**5. Does the same pace place better today?** Comparing 2009 with 2025, a 25-minute 5 km moved from the top 47.25% to 30.82%, and a 50-minute 10 km from the top 56.94% to 34.67%. Both placed better in 2025. Over those editions the median times became slower, from 25:28 to 28:52.5 in the 5 km and from 48:47 to 54:23.5 in the 10 km. [Edition summaries](data/processed/race_comparison.csv)

**6. Did the fastest 5% get faster?** The time required to reach the fastest 5% of the 5 km fell from 18:25 in 2009 to 18:14 in 2025. The 10 km result depended on the edition. Its cutoff was 38:24 in 2009, 37:18 in 2024 and 39:00 in 2025. Its earliest available cutoff, in 2001, was 36:42. [Percentile cutoffs by edition](data/processed/distribution_quantiles.csv)

**7. At what time did the earlier edition offer a better relative position?** Comparing 2009 with 2025, the final 5 km reversal occurred between 18:42 and 18:43. At 18:42 a runner placed slightly better in 2009. At 18:43 the advantage switched to 2025. For the 10 km, the only earlier advantage was at 38:02 and amounted to about 0.002 percentage points. Using 2024 instead of 2025 gives final reversals at 18:41–18:42 for the 5 km and 40:28–40:29 for the 10 km. These boundaries depend on the pair of editions. [Crossover analysis](data/illkirch/analysis.md#where-does-the-relative-position-reverse)

**8. Are podium finishers faster?** Comparing **2009 and 2011–2014** with **2021–2025** for both distances, the median time improved at all three podium positions for 5 km women, 5 km men and 10 km women. Among 10 km men, the winner improved by 35 seconds while second and third were slower by about 9 and 26 seconds. The 2001 men's 10 km podium, a separate historical comparison, had all three finishers under 30 minutes. [Podium times, chart and methods](data/illkirch/podium_analysis.md)

**9. Which explanations remain open?** A faster podium can coexist with a slower median as the field grows. Establishing why would require evidence about entrants, training, course conditions, footwear or other changes beyond the results. Whether the full finish-time distribution is right-skewed for each distance and edition also remains open. Podium times alone describe only the fast end. [Distribution analysis](data/illkirch/analysis.md#do-the-fastest-finishers-show-a-different-pattern)

[View the winning-time series for both distances and read the conclusions](data/illkirch/podium_analysis.md#winning-times-across-every-available-edition)
