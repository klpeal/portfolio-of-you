# Data memo: the website's charts

## Source and pull date

Not a download. The charts are drawn by `charts.py` from `data_clean/app_counties.csv` (see
`memo_app_counties.md`). `scripts/chart_examples.py` saved the pictures and data files below on 2026-12-12
for the starting answers: factors in the order Rent, Salary, Job Outlook, Cost of Groceries, Access to
Entertainment, Population, and a preference for a bigger place. On the website the charts redraw for the
visitor's own answers. Source line on every chart: U.S. Census Bureau (ACS 2020-2024, SAIPE 2024), Bureau of
Labor Statistics (LAUS 2025, QCEW 2025), Feeding America (Map the Meal Gap 2026, 2024 data); files downloaded
2026-12-08 to 2026-12-12.

## Visualizing

The county charts are on 2,986 ranked counties; no county was left off any chart because every one has a value on
all six factors. The pie chart is on the six factors, with no blank. Pictures and data files are in `output/charts/` (same name, one data row per mark).

| chart | drawn from | marks | smallest and largest value drawn | axes |
|---|---|---|---|---|
| `site_factor_distribution` (pie, color = factor, legend) | the weight of each factor as a percent of the fit score (rank-sum, (7 - rank) / 21) | 6 slices | 4.76% to 28.57% (slices add to 100%) | none (pie chart) |
| `site_top10_fit_scores` (horizontal bars, one color) | fit score of the 10 best counties | 10 | fit score 79.23 to 82.47 | value axis 0 to 100; county tickers |
| `site_top10_fit_contributions` (stacked bars, color = factor, legend) | weight x score for 6 factors in 10 counties | 60 | 0.02 to 27.47 points | value axis 0 to 100; county tickers |
| `site_rent_vs_salary` (scatter, color = top 25 or not, legend) | salary and rent of every ranked county | 2,986 | salary 34,802 to 177,457 dollars per year; rent 264 to 2,922 dollars per month | horizontal 30,000 to 180,000; vertical 0 to 3,000 |
| `site_fit_map` (map, color = fit score, colorbar; green rings repeat the top 25) | county center point and fit score of every ranked county | 2,986 | fit score 11.10 to 82.47; latitude 19.60 to 69.45; longitude -164.19 to 179.62 | map of the 50 states and DC; colorbar 0 to 100 |
| `site_compare_factor_scores` (grouped bars, color = county, legend) | six factor scores of CLAY.NE and GOSP.NE | 12 | score 2.18 to 94.61 | value axis 0 to 110 (labels need room; scores reach at most 100); six factors |

Bar charts start at 0. The stacked chart's bars total each county's fit score. In the scatter, the 25 best-fit
counties are gold and all others vanilla and see-through. No 3-D. The pie chart `site_factor_distribution` is an exception to the project rule of no pie charts, added because the user asked for it on 2026-12-12 (page title "Portfolio Performance", chart title "Factor Distribution").

## Caveats

- The pictures show only the starting answers. Charts on the site follow the visitor's weights, so a visitor's
  charts differ from the saved ones.
- Each chart's caption (source, date, number of marks, axis range) is shown under the chart on the website and
  is not drawn inside the picture.
- Small counties can reach the top 10 on Access to Entertainment (see `memo_app_counties.md`).
