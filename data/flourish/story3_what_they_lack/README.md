# Story 3 - What the poor lack (5 slides)

Flourish takes one dataset per visualization: build each slide as its own visualization (upload the CSV named for that slide), then add the 5 slides to one Story in this order.
Colours: year columns, not groups. Earlier year (2000) light grey `#D9D9D9`, latest year `#34A7F2`.
Footer / source on every slide: "Source: World Bank WDI / Data360; fragile and conflict-affected lists from GPID-WB/class. Each point is the % of the group living in a country where most people lack the service."

## Slides 1-4 - one slope chart each  (Figure 4)
Chart: grouped horizontal bars (not stacked), same format as the blog's original Figure 4. Labels = `group` (keep file order: Poorest 10%, Second-poorest 10%, Other 80%, top to bottom). Values = the two year columns (2000 and the latest year). Colour mode By column: 2000 `#D9D9D9`, latest year `#34A7F2`. Legend on (the years). Value labels at the bar ends, no decimals, suffix `%`.
X axis 0 to 100, with the title below. Y axis title: `Group`. The X axis title is different on each slide (the Y title in the lines below is the one to use as the X axis title):
- Slide 1 - `slide1_fig4_internet.csv` (2000 to 2024). Y title: `% of group in countries where most are offline`. Title: Internet use shows the clearest gap. Text: In 2000 almost everyone lived in a country where most people were offline. Today 74% of the bottom decile still do.
- Slide 2 - `slide2_fig4_electricity.csv` (2000 to 2023). Y title: `% of group in countries where most lack electricity`. Title: Electricity has stalled for the poorest. Text: Most people lack power in countries holding 31% of the bottom decile, down only from 39% in 2000.
- Slide 3 - `slide3_fig4_sanitation.csv` (2000 to 2024). Y title: `% of group in countries where most lack sanitation`. Title: Basic sanitation: the poorest now live in worse-off countries. Text: 66% of the bottom decile now live in a country where most people lack basic sanitation, up from 47% in 2000, while the others improved.
- Slide 4 - `slide4_fig4_fragility.csv` (2000 to 2025). Y title: `% of group living in a fragile or conflict-affected state`. Title: More than half now live in a fragile or conflict-affected state. Text: 56% of the bottom decile today, up from 24% in 2000, versus 28% of the second-poorest decile and 6% of everyone else.

## Slide 5 - `slide5_fig4_summary_table.csv`  (Figure 4, dot plot)
- File is in long format: columns `indicator`, `group`, `percentage` (12 rows). Bindings: Labels = `indicator`, Values = `percentage`, series/colour by `group`.
- Chart: dot plot. One row per indicator (`indicator`), 3 dots per row (Poorest 10%, Second-poorest 10%, Other 80%), joined by a thin grey line from the lowest to the highest dot. Label the Poorest 10% dot with its value (e.g. "74%").
- Colours: Poorest 10% `#34A7F2` (largest dot), Second-poorest 10% `#5F5F5F`, Other 80% `#A8A8A8`.
- X axis 0 to 100, title `% of group (latest year)`. Y axis title `Indicator`.
- Title: On all four measures, the bottom 10% is on its own
- Text: Share of each group living in a country where most people lack the service (or in a fragile or conflict-affected state), latest year.
