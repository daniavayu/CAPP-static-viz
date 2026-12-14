"""Build the CSVs uploaded to Flourish (one folder per Flourish story).

Run from anywhere:  .venv/bin/python report/build_flourish_data.py
Same deciles method as build_figures.py. Output: data/flourish/<story>/

One CSV per distinct dataset; slides that show the same data reuse the same file.
  story1_falling_behind/        Figure 1 (story, 3 slides) and Figure 2 (growth by decile)
  story2_who_is_at_the_bottom/  Figure 3 (slide 1 regions, slide 2 China split, slide 3 Sub-Saharan Africa split, slide 4 countries where most people are in the poorest 10%)
  story3_what_they_lack/        Figure 4 (one file per slide)
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'data' / 'flourish'
S1 = OUT / 'story1_falling_behind'
S2 = OUT / 'story2_who_is_at_the_bottom'
S3 = OUT / 'story3_what_they_lack'
for p in (S1, S2, S3):
    p.mkdir(parents=True, exist_ok=True)
DIST = ROOT / 'GlobalDist1000bins_1990_2026_20260922_2021_01_02_PROD.csv'
LAST_YEAR = 2026          # latest year in the PIP file (a nowcast, like 2025)
BASE_YEAR = LAST_YEAR - 10  # growth is measured over one decade

dist = pd.read_csv(DIST, usecols=['year', 'code', 'region_name', 'welf', 'pop'])
dist = dist[dist['year'].between(1990, LAST_YEAR)]


def global_deciles(year):
    b = dist[dist['year'].eq(year)].sort_values('welf', kind='stable').copy()
    b['decile'] = np.minimum(np.ceil(b['pop'].cumsum() / (b['pop'].sum() / 10)), 10).astype(int)
    return b


DECILES = {y: global_deciles(y) for y in range(1990, LAST_YEAR + 1)}

# Same labels in Figure 1 and Figure 2 so Flourish colours/highlights match
DEC_LABEL = {d: f'D{d}' for d in range(1, 11)}
DEC_LABEL[1] = 'D1 (poorest 10%)'
DEC_LABEL[10] = 'D10 (richest 10%)'

# ---- Story 1: Figure 1 (share) and Figure 2 (growth) ------------------------------------
rows = []
for y, b in DECILES.items():
    g = b.assign(wp=b['welf'] * b['pop']).groupby('decile').agg(pop=('pop', 'sum'), wp=('wp', 'sum'))
    mean = g['wp'] / g['pop']
    for d in range(1, 11):
        rows.append({'year': y, 'decile': d, 'mean_welf': mean[d], 'share': 100 * mean[d] / mean.sum()})
dy = pd.DataFrame(rows)

fig1 = dy.pivot(index='year', columns='decile', values='share').round(3)
fig1.columns = [DEC_LABEL[d] for d in fig1.columns]
fig1 = fig1.reset_index()
D1C, D10C = DEC_LABEL[1], DEC_LABEL[10]
fig1.to_csv(S1 / 'fig1_income_share_by_decile.csv', index=False)
fig1[['year', D1C]].to_csv(S1 / 'fig1_D1_only.csv', index=False)
fig1[['year', D1C, D10C]].to_csv(S1 / 'fig1_D1_vs_D10.csv', index=False)

means = dy.pivot(index='year', columns='decile', values='mean_welf')
B, L = BASE_YEAR, LAST_YEAR
fig2 = pd.DataFrame({
    'decile': [f'D{d}' for d in range(1, 11)],
    'color_group': ['Poorest 10%', 'Second-poorest 10%'] + ['Other deciles'] * 8,
    f'mean_daily_income_{B}': means.loc[B].round(2).values,
    f'mean_daily_income_{L}': means.loc[L].round(2).values,
    f'growth_{B}_{L}_pct': (100 * (means.loc[L] / means.loc[B] - 1)).round(1).values,
})
fig2.to_csv(S1 / 'fig2_growth_by_decile.csv', index=False)
# D1 only (other deciles left blank so all ten stay on the axis)
d1_only = fig2.copy()
d1_only.loc[1:, d1_only.columns[2:]] = np.nan
d1_only.to_csv(S1 / 'fig2_D1_only.csv', index=False)

# ---- Story 2: Figure 3, who is in D1 and where ------------------------------------------
names_raw = requests.get('https://api.worldbank.org/v2/country',
                         params={'format': 'json', 'per_page': 400}, timeout=60).json()[1]
NAMES = pd.Series({r['id']: r['name'] for r in names_raw}).replace({
    'Congo, Dem. Rep.': 'DR Congo', 'Congo, Rep.': 'Republic of Congo', 'Yemen, Rep.': 'Yemen',
    'Central African Republic': 'Central African Rep.', 'Somalia, Fed. Rep.': 'Somalia'})

REGION = {
    'Sub-Saharan Africa': 'Sub-Saharan Africa',
    'Middle East, North Africa, Afghanistan & Pakistan': 'Middle East, N. Africa, Afghanistan & Pakistan',
    'South Asia': 'South Asia',
    'East Asia & Pacific': 'East Asia & Pacific',
}
d1_last = DECILES[LAST_YEAR].query('decile == 1')
ssa_top = (d1_last[d1_last['region_name'].eq('Sub-Saharan Africa')]
           .groupby('code')['pop'].sum().sort_values(ascending=False).head(3).index.tolist())
print(f'Top SSA countries in D1, {LAST_YEAR}:', ssa_top)
SSA_NAMES = [NAMES[c] for c in ssa_top]


def group_of(code, region):
    if code == 'CHN':
        return 'China'
    if code in ssa_top:
        return NAMES[code]
    r = REGION.get(region, 'Rest of the world')
    return {'East Asia & Pacific': 'East Asia & Pacific (excl. China)',
            'Sub-Saharan Africa': 'Sub-Saharan Africa (others)'}.get(r, r)


rows = []
for y, b in DECILES.items():
    d1 = b[b['decile'].eq(1)].copy()
    d1['group'] = [group_of(c, r) for c, r in zip(d1['code'], d1['region_name'])]
    s = d1.groupby('group')['pop'].sum()
    for grp, v in s.items():
        rows.append({'year': y, 'group': grp, 'share': 100 * v / s.sum()})
comp = pd.DataFrame(rows)
# Africa stacked together at the bottom, then Asia, then the rest
order = SSA_NAMES + ['Sub-Saharan Africa (others)',
                     'Middle East, N. Africa, Afghanistan & Pakistan', 'South Asia',
                     'East Asia & Pacific (excl. China)', 'China', 'Rest of the world']
wide = comp.pivot(index='year', columns='group', values='share').fillna(0).round(2)
# Story 2 slides 1-2: regions (original chart), then East Asia split into China / rest. Same stack order in both.
SSA_ALL = SSA_NAMES + ['Sub-Saharan Africa (others)']
MENA = 'Middle East, N. Africa, Afghanistan & Pakistan'
regions = pd.DataFrame({
    'Sub-Saharan Africa': wide[SSA_ALL].sum(axis=1),
    MENA: wide[MENA],
    'South Asia': wide['South Asia'],
    'East Asia & Pacific': wide['East Asia & Pacific (excl. China)'] + wide['China'],
    'Rest of the world': wide['Rest of the world'],
}).round(2)
regions.reset_index().to_csv(S2 / 'fig3_d1_regions.csv', index=False)
split = regions.drop(columns='East Asia & Pacific')
split.insert(3, 'East Asia & Pacific (excl. China)', wide['East Asia & Pacific (excl. China)'])
split.insert(4, 'China', wide['China'])
split.reset_index().to_csv(S2 / 'fig3_d1_regions_china_split.csv', index=False)
# Story 2 slide 3: Sub-Saharan Africa split into the biggest countries; East Asia merged again
ssa_split = wide[SSA_ALL].copy()
ssa_split[MENA] = wide[MENA]
ssa_split['South Asia'] = wide['South Asia']
ssa_split['East Asia & Pacific'] = regions['East Asia & Pacific']
ssa_split['Rest of the world'] = wide['Rest of the world']
ssa_split.reset_index().to_csv(S2 / 'fig3_d1_regions_ssa_split.csv', index=False)

b_last = DECILES[LAST_YEAR]
c = (b_last.assign(in_d1=b_last['decile'].eq(1) * b_last['pop'])
     .groupby('code').agg(in_d1=('in_d1', 'sum'), pop=('pop', 'sum'), region=('region_name', 'first')))
c['country'] = NAMES
c['Share of country population in poorest 10% (%)'] = (100 * c['in_d1'] / c['pop']).round(1)
c['People in poorest 10% (millions)'] = c['in_d1'].round(1)
c = c[c['in_d1'].gt(0)]
cols = ['country', 'region', 'Share of country population in poorest 10% (%)', 'People in poorest 10% (millions)']
# Countries where more than half of the population is in the global poorest 10%, latest year.
SHARE = 'Share of country population in poorest 10% (%)'
top = c[c[SHARE].gt(50)].sort_values(SHARE, ascending=False)
bars = top[['country']].copy()
bars['Share of population in the global poorest 10% (%)'] = top[SHARE]
bars['People in poorest 10% (millions)'] = top['People in poorest 10% (millions)']
bars['region'] = top['region']
bars.to_csv(S2 / 'fig3_countries_majority_in_d1.csv', index=False)

# ---- Story 3: Figure 4, services and fragility (numbers.json, same as the blog) ----------
nums = json.loads((ROOT / 'report' / 'figures' / 'numbers.json').read_text())['services']
INDICATORS = {  # key: (file name, title, before year, today year, short name)
    'Internet': ('internet', 'Most people are offline', 2000, 2024, 'Offline (internet)'),
    'Electricity': ('electricity', 'Most people lack electricity', 2000, 2023, 'No electricity'),
    'Sanitation': ('sanitation', 'Most people lack basic sanitation', 2000, 2024, 'No basic sanitation'),
    'Fragility': ('fragility', 'Fragile or conflict-affected state', 2000, 2025, 'Fragile / conflict-affected'),
}
GROUPS = ['Poorest 10%', 'Second-poorest 10%', 'Other 80%']
summary = []
for n, (k, (fname, title, y0, y1, short)) in enumerate(INDICATORS.items(), start=1):
    pd.DataFrame({'group': GROUPS,
                  str(y0): [nums[k][g]['Before'] for g in GROUPS],
                  str(y1): [nums[k][g]['Today'] for g in GROUPS]}) \
        .to_csv(S3 / f'slide{n}_fig4_{fname}.csv', index=False)
    summary.append({'indicator': short, **{g: nums[k][g]['Today'] for g in GROUPS}})
# long format for Flourish: one row per indicator x group
pd.DataFrame(summary).melt(id_vars='indicator', var_name='group', value_name='percentage') \
    .assign(_g=lambda d: d['group'].map({g: i for i, g in enumerate(GROUPS)})) \
    .sort_values(['indicator', '_g'], key=lambda c: c.map({v['indicator']: i for i, v in enumerate(summary)}) if c.name == 'indicator' else c) \
    .drop(columns='_g').to_csv(S3 / 'slide5_fig4_summary_table.csv', index=False)

for p in sorted(OUT.rglob('*.csv')):
    print(p.relative_to(OUT))
