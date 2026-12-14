# Story 1 - The bottom decile is falling behind (Figure 1, 3 slides) + Figure 2 (growth, single chart)

Data: World Bank Poverty and Inequality Platform (PIP), 1,000-bin global distribution, 2021 PPP, 1990-2026.
Source line for every chart: "Source: World Bank Poverty and Inequality Platform (PIP), 2021 PPP. 2025 and 2026 are nowcasts."

## Figure 1 (Flourish story)

### Slide 1 - `fig1_D1_only.csv`
- Line chart. X = `year`, value = `D1 (poorest 10%)`. Colour `#34A7F2`. Y axis 0 to 1.2.
- X axis title `Year`. Y axis title `Share of global income (%)`. Labels on max, lowest and last point.

### Slide 2 - `fig1_income_share_by_decile.csv`
- Line chart, small multiples (one panel per decile), independent Y axes. D1 `#34A7F2`, other deciles `#9E9E9E`.
- X axis title `Year`. Y axis title `Income share (%)`. Note in the subtitle: each panel has its own vertical scale.

### Slide 3 - `fig1_D1_vs_D10.csv`
- Line chart. Values = `D1 (poorest 10%)` and `D10 (richest 10%)`. D1 `#34A7F2`, D10 `#5F5F5F`. Y axis 0 to 60.
- X axis title `Year`. Y axis title `Income share (%)`.

## Figure 2 (single chart) - `fig2_growth_by_decile.csv`
- Column chart. Labels = `decile`, value = `growth_2016_2026_pct`. Colour by row: D1 `#34A7F2`, D2 `#F3B712`, D3-D10 `#9E9E9E`. No legend (the X axis already names the deciles).
- Y axis 0 to 30, title `Growth in mean daily income, 2016-2026 (%)`. X axis title `Global income decile (D1 = poorest decile)`. Value labels on every bar.
- `fig2_D1_only.csv` is the same table with only D1 filled in (optional build-up slide).
