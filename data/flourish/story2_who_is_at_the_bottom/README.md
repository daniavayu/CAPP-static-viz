# Story 2 - Who is at the bottom (4 slides)

Flourish takes one dataset per visualization: build each slide as its own visualization (upload the CSV named for that slide), then add the 4 slides to one Story in this order. (Slide 3 is optional: delete it if it isn't wanted, the rest still works.)
Footer / source on every slide: "Source: World Bank Poverty and Inequality Platform (PIP), 2021 PPP. 2025 is an estimate."

Slides 1, 2 and 3 are the same chart: each one splits a single block (slide 2: East Asia into China and the rest; slide 3: Sub-Saharan Africa into its biggest countries) and leaves the others as in slide 1. Keep the colours of the unchanged blocks identical so the block that splits is easy to follow.

## Slide 1 - `fig3_d1_regions.csv`  (Figure 3, original regional chart)
- Chart: 100% stacked area. X = `year`. Series = the 5 columns, in file order (this is the stack order, bottom to top): Sub-Saharan Africa, Middle East N. Africa Afghanistan & Pakistan, South Asia, East Asia & Pacific, Rest of the world.
- Colours: Sub-Saharan Africa `#2370cd`, Middle East, N. Africa, Afghanistan & Pakistan `#f2a600`, South Asia `#f47230`, East Asia & Pacific `#6a4ce2`, Rest of the world `#bdbdbd`.
- X axis title: `Year`. Y axis title: `Share of the poorest 10% (%)` (0% to 100%). Legend on; direct labels at the right edge if possible.
- Title: The poorest tenth has moved from East Asia to Sub-Saharan Africa
- Text: In 1990 almost two-thirds lived in East Asia. Today over 2 in 3 live in Sub-Saharan Africa (71%).

## Slide 2 - `fig3_d1_regions_china_split.csv`  (Figure 3, East Asia split)
- Same chart and axes as slide 1. Series in file order: Sub-Saharan Africa, Middle East N. Africa Afghanistan & Pakistan, South Asia, East Asia & Pacific (excl. China), China, Rest of the world.
- Colours: same as slide 1, except East Asia & Pacific (excl. China) `#a897ef` (light purple) and China `#4b2fb8` (dark purple), so they read as the two halves of the previous purple block.
- Callout: "1990: China 54%, rest of East Asia 11%".
- Title: In 1990 China alone made up more than half of the poorest tenth
- Text: As China, and then India, grew, hundreds of millions climbed out of the bottom. China is now at 0%.

## Slide 3 (optional) - `fig3_d1_regions_ssa_split.csv`  (Figure 3, Sub-Saharan Africa split)
- Same chart and axes as slide 1. East Asia & Pacific is one block again (China no longer separate). Series in file order (bottom to top): Nigeria, DR Congo, Ethiopia, Sub-Saharan Africa (others), Middle East N. Africa Afghanistan & Pakistan, South Asia, East Asia & Pacific, Rest of the world.
- Colours: the four African series are shades of the Sub-Saharan blue: Nigeria `#0f4a96`, DR Congo `#2370cd`, Ethiopia `#519ced`, Sub-Saharan Africa (others) `#84b9f3`. The other blocks keep the colours of slide 1.
- Callout at 2025: "Nigeria, DR Congo and Ethiopia: 28%".
- Title: Within Africa, the poorest are clustered in a few countries
- Text: Nigeria, the DR Congo and Ethiopia alone account for more than a quarter of the bottom decile.

## Slide 4 - `fig3_top15_countries_by_share.csv`  (Figure 3, countries; same ranking as the blog's original Figure 3)
- Chart: horizontal bars, one series. Labels = `country`. Value = `Share of population in the global poorest 10% (%)`. Rows are already sorted largest first (keep the data order).
- Colour: one colour for all bars, blue `#34A7F2`. No legend needed (single series).
- X axis 0 to 100. X axis title: `Share of population in the global poorest 10% (%)`. Y axis title: `Country`. Value labels at the bar ends, no decimals.
- Popups (Info for custom popups): `People in poorest 10% (millions)` and `region`.
- Title: The poor are clustered in a handful of countries
- Text: Share of each country's population in the global poorest 10%, 2025. Top 15 countries.
