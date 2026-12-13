# Data memo: app_counties (the file the website reads)

## Source and pull date

Not a download. Built on 2026-12-12 from `data_clean/county_table.csv` (3,222
rows, 32 columns) by `scripts/build_app_data.py`, and saved as
`data_clean/app_counties.csv`. The county table and all raw files were only
read. Factor sources: ACS 2024 5-year B25064 (rent), Census SAIPE (income), BLS
LAUS 2025 (unemployment rate), Feeding America Map the Meal Gap 2024 data
(cost per meal), BLS QCEW 2025 (venue counts) and ACS 2024 5-year B01003
(population, pulled 2026-12-12; see `memo_acsdt5y2024-b01003_2026-12-12.md`).

## Rows and unit of observation

2,986 rows and 21 columns. One row is one county or county equivalent. The key
is `GEOID`, 5-character text: unique, all 5 characters long, 301 begin with a
zero, kept as text. `ticker` is also unique. The file has 0 blank cells.
Columns: `GEOID`, `ticker`, `NAME`, `USPS`, `Census Region`, six factor values
(`rent`, `salary`, `unemployment_rate`, `cost_per_meal`, `venues_per_10000`,
`population`), `venues_total`, seven score columns, and the county center point (`latitude`, `longitude`). The name map from the
county table is: `med_rent_clean` to `rent`, `med_income_clean` to `salary`,
`Round_Rate` to `unemployment_rate`, `Cost Per Meal` to `cost_per_meal`,
`population_clean` to `population`.

## Period

No date column. The factors come from different years (see Source). The file
has 51 of the 52 state codes in the county table: the 50 states and DC, not
Puerto Rico.

## Missing and duplicates

None in this file: 0 blank cells, no duplicate rows, no duplicate `GEOID` or
`ticker`. The blanks are in the county table (see Cleaning).

## Cleaning

Steps are in `output/cleaning_log.md`. Control total: `population`, in the
county table 338,156,808 before and after steps 1 and 2.

- Step 1: `venues_per_10000` = `venues_total` / `population_clean` x 10,000,
  computed for every row first. 2,990 rows have a value, 232 are blank because
  the county has no venue count (78 Puerto Rico and 154 others), and 13 are real
  zeros. A blank is not made zero. Rows removed: 0. After the step: 3,222 rows,
  33 columns, population total 338,156,808.
- Step 2: `ticker` for all 3,222 rows. It is the letters of the county name
  (with the generic word County, Parish, Borough, Census Area or Municipality
  removed) plus the state code, for example BENT.AR for Benton County, AR. It
  starts at 4 letters and grows only where two counties in a state would clash.
  3,222 distinct tickers. Letters before the dot: 3 in 27 tickers, 4 in 3,023,
  and 5 to 10 in 172. The longest are ALEUTIANSE.AK, ALEUTIANSW.AK,
  JEFFERSOND.LA and BALTIMOREC.MD. After the step: 3,222 rows, 34 columns,
  population total unchanged.
- Step 3 (filter): kept the counties with a value for all six factors. Rows
  before: 3,222; after: 2,986; removed: 236, of which 78 are Puerto Rico and
  158 are other counties. Blanks among the 158: 154 without a venue count, 7
  without rent, 1 without income and 1 without an unemployment rate (4
  counties had two or more of these blanks). Cost per meal and population had
  no blank among them. Population total after the step: 333,886,753.
- Step 4: seven score columns, each over n = 2,986 counties, from 0 to 99.97
  (the best county has (2,986 - 1) / 2,986 of the counties below it, so it
  does not reach 100). A score is the percent of the 2,986 counties with a
  worse value: for rent, unemployment rate and cost per meal (lower is better)
  the percent with a higher value; for salary, venues per 10,000 and population
  (bigger) the percent with a lower value; `score_population_smaller` is the
  percent with a higher population. Ties share a score. Rows removed: 0.

## Combining

One join in this script (step 5), added for the website's map. The join behind the file's population column
(3,222 of 3,222 rows matched) is in the population memo.

- Key: `GEOID` on both sides, 5-character text with leading zeros, unique on each side.
- Kind: left join, one row to one row. The spine is the 2,986 kept counties. From the 2025 Census Gazetteer
  (`data_raw/2025_Gaz_counties_national_2026-12-08.zip`, only read) only `INTPTLAT` and `INTPTLONG` are taken,
  named `latitude` and `longitude`.
- Rows in: 2,986 kept counties and 3,222 gazetteer rows. Rows out: 2,986. Matched: 2,986.
- Unmatched kept counties: 0. Unmatched gazetteer rows: 236, which are the 236 counties removed in step 3
  (for example 01027, 01029, 01037). No blank in either new column. Latitude runs from 19.60 to 69.45 and
  longitude from -164.19 to 179.62 (the western Aleutian Islands cross the 180th meridian).
- The other 19 columns are identical to the version before the join. Benton County, AR (05007): 36.337819,
  -94.256298. Population total 333,886,753, unchanged.

## Summarizing

Unit of observation: one county. n = 2,986 for each statistic; blanks left
out: 0 (the 236 counties with a blank were removed in step 3).

| column | min | median | mean | max |
|---|---|---|---|---|
| rent (dollars per month) | 264 | 884 | 979.04 | 2,922 |
| salary (dollars per year) | 34,802 | 67,277 | 70,071.98 | 177,457 |
| unemployment_rate (percent) | 1.40 | 4.00 | 4.18 | 18.90 |
| cost_per_meal (dollars) | 2.56 | 3.64 | 3.71 | 6.28 |
| venues_per_10000 (venues per 10,000 residents) | 0.00 | 4.71 | 6.04 | 68.36 |
| population (people) | 447 | 28,141 | 111,817.40 | 9,808,667 |

- `venues_per_10000`: unweighted mean 6.0390, mean weighted by population
  4.6569. The gap shows that small counties have the higher rates.
- `unemployment_rate`: unweighted mean 4.1782, mean weighted by labor force
  4.2821.
- Benton County, AR (05007), BENT.AR: rent 1,277, salary 92,077, unemployment
  3.2, cost per meal 3.75, 150 venues, population 303,632, 4.94 venues per
  10,000. Scores: rent 14.84, salary 90.32, unemployment 79.47, groceries
  35.20, entertainment 52.55, population (bigger) 92.06, (smaller) 7.90.

All seven score columns were recomputed with a different method (a count for
every county against all others) and match the file exactly (largest
difference 0.0).

## Caveats

- Small counties dominate the top rates. The five highest `venues_per_10000`
  are Billings County ND (7 venues, 1,024 residents, 68.4), Daniels County MT
  (60.2), Petroleum County MT (44.7, 2 venues), Bristol Bay Borough AK (43.6)
  and Divide County ND (41.5). Of the 50 highest rates, 41 are counties with
  fewer than 5,000 residents; 249 of the 2,986 counties are that small and 12
  have fewer than 1,000 residents. A venue or two changes a small county's
  rate a lot.
- 154 counties without a venue count are left out, not scored as zero, and
  there is no way to tell from the file whether they have no venues or the
  count was withheld.
- `salary` is median household income, not a finance salary. `unemployment_rate`
  is a current rate, not a forecast. `rent` is the ACS 2024 5-year median gross
  rent, not Zillow.
- The scores compare each county only with the other 2,985 in this file.
