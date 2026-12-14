# Story 1 - Falling behind (5 slides)

Flourish takes one dataset per visualization, so: build each slide as its own visualization (upload the CSV listed for that slide; the same CSV can be reused across slides), then add the 5 slides to one Story in this order.
Files: `fig1_income_share_by_decile.csv` (slides 1-3), `fig2_growth_by_decile.csv` (slides 4-5), `fig2_growth_D1_only_optional.csv` (slide 4, only if you can't hide the other bars).
Colours: poorest 10% (D1) `#34A7F2`, richest 10% (D10) `#5F5F5F`, other deciles `#9E9E9E`, highlight (D2) `#F3B712`.
Footer / source on every slide: "Source: World Bank Poverty and Inequality Platform (PIP), 2021 PPP. 2025 is an estimate."

## Slide 1 - `fig1_income_share_by_decile.csv`  (Figure 1)
- Chart: line. X = `year`. Show ONLY the series `D1 (poorest 10%)` (leave the other columns out of the series).
- X axis title: `Year`. Y axis title: `Share of global income (%)`. Y axis 0 to 1.2.
- Annotate: 1990 = 0.70%, peak 2014 = 1.04%, 2025 = 0.89%.
- Title: The poorest tenth's share of global income peaked in 2014
- Text: From 0.70% in 1990 to 1.04% in 2014, then back down to 0.89% today.

## Slide 2 - `fig1_income_share_by_decile.csv`  (Figure 1)
- Chart: line, grid / small-multiples layout, one panel per decile (5 columns x 2 rows), each panel with its OWN vertical scale (confirm this option exists in Flourish).
- X = `year`. Series = the 10 decile columns. D1 blue, the rest grey.
- X axis title: `Year`. Y axis title: `Share of global income (%)`.
- Subtitle: Each panel has its own vertical scale: compare shapes, not heights.
- Title: The middle deciles kept gaining share; the poorest tenth peaked in 2014 and fell back
- Text: Share of global income held by each decile.

## Slide 3 - `fig1_income_share_by_decile.csv`  (Figure 1)
- Chart: line. X = `year`. Show ONLY the series `D1 (poorest 10%)` (blue) and `D10 (richest 10%)` (dark grey). Same y scale for both.
- X axis title: `Year`. Y axis title: `Share of global income (%)`. Y axis 0 to 60.
- Annotate: D10 peak 57% (1999); end labels D10 = 47%, D1 = 0.9%.
- Title: The top has been losing share, so the world looks more equal at the top
- Text: The richest tenth fell from 57% (1999) to 47% but still holds roughly half of global income. The poorest tenth holds under 1%.

## Slide 4 - `fig2_growth_by_decile.csv`  (Figure 2)
- Chart: column (vertical bars), showing only the D1 bar (hide or make transparent the other nine; if that's not possible, upload `fig2_growth_D1_only_optional.csv` instead). Category = `decile`, value = `growth_2015_2025_pct`. Colour by `color_group` (Poorest 10% = blue).
- X axis title: `Global income decile (D1 = poorest 10%)`. Y axis title: `Growth in mean daily income, 2015-2025 (%)`. Y axis 0 to 30.
- Label on the bar: +4.1%.
- Title: Over the past decade the poorest tenth's income barely moved
- Text: Mean income of the poorest 10% rose just 4% between 2015 and 2025.

## Slide 5 - `fig2_growth_by_decile.csv`  (Figure 2)
- Same chart and axes as slide 4, with all 10 bars. Colour by `color_group`: Poorest 10% blue, Second-poorest 10% gold, Other deciles grey.
- Value labels only on D1 (+4.1%), D2 (+21.1%) and D10 (+16.5%). Annotation on D2: "grew about 5x faster than D1". Tooltip can show the two mean-income columns ($/day).
- Title: Almost every other decile gained about a quarter
- Text: The second-poorest decile grew about five times faster than the poorest.
