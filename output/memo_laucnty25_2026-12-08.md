# Data memo: BLS Local Area Unemployment Statistics (LAUS), county, 2025 annual averages

## Source and pull date

Bureau of Labor Statistics LAUS workbook, pulled 2026-12-08 at 21:15 (UTC-6)
from https://www.bls.gov/lau/laucnty25.xlsx. Stored unedited as
`data_raw/laucnty25_2026-12-08.xlsx` (232,766 bytes). The SHA-256 hash matches
the manifest, and the manifest row count (3,221) matches the rows found. The
sheet has a title row above the header and three note lines below the table;
the last of these is dated May 19, 2026.

## Rows and unit of observation

3,221 data rows and 9 columns. One row is one county or county-equivalent in
one year, with its labor force, employed, unemployed and unemployment rate.
The file is long in shape, but it holds a single year. The key is the 5-character
FIPS code built from `State FIPS Code` (2 characters) and `County FIPS Code`
(3 characters): 3,221 distinct values, no duplicates, and 318 begin with a
zero, which are kept in the file. `LAUS Code` (15 characters) is also unique
and contains the same FIPS code.

## Period

The `Year` column is "2025" in all 3,221 rows, so there is one period and none
skipped. A note in the file says the 2025 figures outside Puerto Rico are
11-month averages that exclude October 2025, because October data were not
collected during the federal government shutdown. The Puerto Rico figures
use all 12 months.

## Missing and duplicates

No missing values in any of the 9 columns (0 of 3,221 in each). No exact
duplicate rows and no duplicate values of the key.

## Cleaning

Cleaned file: `data_clean/laucnty25_clean.csv`, rebuilt from the raw file by
`scripts/clean_laus.py`.

- Step 1: added `FIPS`, the 2-character `State FIPS Code` followed by the
  3-character `County FIPS Code`, as text. Rows affected: 3,221. The two
  original columns are kept. After the step: 3,221 rows, 10 columns, Labor Force
  172,100,227 (the same as before).
- Step 2: added `Round_Rate`, `Unemployment Rate (%)` rounded to 2 decimals.
  The original column is kept. Rows filled: 3,221; rates that differ in value
  from the original: 0. The raw workbook writes 511 rates with long decimals,
  but they read back as the one-decimal number. After the step: 3,221 rows, 11
  columns, Labor Force 172,100,227.

No filter steps have been applied.

## Combining

Another file joined into `data_clean/county_table.csv` by
`scripts/build_county_table.py` (after the income step). It takes `Round_Rate`,
`Labor Force` and `Unemployed` from `data_clean/laucnty25_clean.csv`.

- Key: `GEOID` on the spine and `FIPS` on the LAUS side, both 5-character text
  with leading zeros (318 begin with a zero), unique on each side.
- Kind: left join, one row to one row. The spine is `county_table.csv` (3,222
  rows, the 2025 Gazetteer).
- Rows in: 3,222 from the spine and 3,221 from LAUS. Rows out: 3,222.
  Matched: 3,221.
- Unmatched spine rows: 1, Kalawao County HI (15005), which has no LAUS row.
  Unmatched LAUS rows: 0, so there are no examples.
- Columns 11 before, 14 after. Control total `Labor Force`: 172,100,227, the
  same as in the cleaned LAUS file. `med_rent_clean` is unchanged at 3,081,499.

## Caveats

- `Year` is stored as text ("2025"), as are all code columns. The four count
  and rate columns are stored as numbers.
- Outside Puerto Rico, the 2025 averages are not fully comparable to other
  years' annual averages (see Period). Puerto Rico (78 rows) is comparable.
- Labor Force ranges from 97 to 5,098,836 (median 11,706, mean 53,430.68).
  Unemployment Rate (%) ranges from 0.7 to 26.5 (median 4.0, mean 4.2511).
  The highest rate is in Maricao Municipio, PR. The lowest labor force is in
  Kenedy County, TX.
- Employed plus Unemployed equals Labor Force in all 3,221 rows. The rate
  differs from unemployed divided by labor force by at most 0.05 points
  (rounding).
- 511 rates are written in the raw workbook with floating-point noise (for
  example 4.9000000000000004). The noise is in the file's text only: read as
  numbers, they equal the one-decimal rate.
- The county name carries the state abbreviation after a comma, except
  "District of Columbia", which has none. There is no separate state column.
- The file has 3,221 rows against 3,222 in the 2025 Census Gazetteer. The
  missing county is Kalawao County (Hawaii has 4 rows here and 5 in the
  Gazetteer). Every code in this file is found in the Gazetteer. The file has
  52 state codes (50 states, DC, Puerto Rico), and Connecticut has 9 rows,
  matching the Gazetteer's planning regions.
