# Corrida de Noël d’Illkirch

Who finishes the 5 km, 10 km and half marathon, and where would a pace of 5:00 per kilometre place a runner? This study follows **46,416 ranked finishes of all ages** in Illkirch-Graffenstaden from 2001 through 2025. Women made up a larger proportion of the 5 km than the 10 km field on all 15 shared race dates. In 2025 the benchmark times for 5:00/km over the standard race distances placed in the top 31% of the 5 km, 35% of the 10 km and 31% of the half marathon.

**[Read the complete study, with charts, conclusions and methods](STUDY.md)**

The study compares the three distances on each question. Follow every available edition for women’s representation, placement at a fixed pace, the fastest 5% and the women’s and men’s podiums. The 2025 histograms show typical finishing times and paces.

[Race inventory](data/illkirch/manifest.csv) · [Reproduction guide](data/illkirch/README.md) · [Python scripts](scripts/) · [Aggregate data](data/processed/)

## Interactive race simulator

Open [`site/index.html`](site/index.html) in a browser to explore your hypothetical finishing position. The standalone file works offline and includes all 46,410 valid finish times as anonymous grouped counts. Adjust your pace or finishing time, select a race date, and compare sex and category groups or historical editions.

Rebuild the page and its LinkedIn preview after preparing `data/processed/results.csv`:

```sh
.venv/bin/python scripts/build_results_page.py
```

The editable template is `scripts/web/simulator.html`. Barlow Condensed is embedded for offline use under the included SIL Open Font License. The generated `site/` directory contains the deployable HTML and social preview image. The GitHub Actions workflow publishes this directory to GitHub Pages when it changes on `main`. Configure the repository's Pages publishing source as **GitHub Actions** before deployment.

The intended public address is <https://vidigal88.github.io/corrida-de-noel-illkirch/>. Shared result links preserve distance, date, pace and group in the URL fragment. All result links use the same static social preview image.
