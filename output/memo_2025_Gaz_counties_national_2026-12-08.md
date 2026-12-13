# Data memo: 2025 Census Gazetteer, counties, national

## Source and pull date

Census Bureau 2025 Gazetteer county file, pulled 2026-12-08 at 20:25 (UTC-6)
from https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2025_Gazetteer/2025_Gaz_counties_national.zip.
Stored unedited as `data_raw/2025_Gaz_counties_national_2026-12-08.zip`
(138,993 bytes). It holds one pipe-delimited text file. The manifest row count
(3,222) matches the rows found.

## Rows and unit of observation

3,222 rows and 11 columns. One row is one county or county-equivalent: 52
postal codes (50 states, DC, Puerto Rico). The file is in long shape, one row
per county, with no period dimension. The key is `GEOID`, a 5-character text
code: 3,222 distinct values, no duplicates, all 5 characters long, and 318
begin with a zero. The Puerto Rico rows are 78 municipios. Connecticut has 9
rows.

## Period

The file has no date column, so no first or last date and no skipped period
can be computed. The 2025 vintage comes from the file name only.

## Missing and duplicates

No missing values in any of the 11 columns (0 of 3,222 in each). No exact
duplicate rows. No duplicate values of `GEOID`, `GEOIDFQ`, or `ANSICODE`.
`NAME` has 1,960 distinct values for 3,222 rows, so it is not a key; for
example "Washington County" appears 30 times.

## Cleaning

Joined file: `data_clean/county_spine_venues.csv`, rebuilt by
`scripts/join_venues.py`.

- Step 5 (filter): dropped Puerto Rico (`USPS` PR). Rows before: 3,222; after:
  3,144; removed: 78. Control total `ALAND`: 9,160,934,162,767 before,
  9,152,064,459,588 after.
- Step 6: left join of the CBP venue counts on `GEOID`. Rows before and after:
  3,144. `ALAND` unchanged. Columns: 11 before, 30 after.

## Combining

One join, written to `data_clean/county_spine_venues.csv` by
`scripts/join_venues.py`.

- Key: `GEOID` on both sides, 5-character text with leading zeros, unique on
  each side. On the CBP side it is built from `fipstate` and `fipscty`.
- Kind: left join, one row to one row. The spine is the 2025 Gazetteer without
  Puerto Rico.
- CBP was first filtered to county rows and the 16 venue codes (7,909 rows),
  then aggregated to one row per county, one column per code (2,023 rows).
- Rows in: 3,144 from the Gazetteer and 2,023 from CBP. Rows out: 3,144.
  Matched: 2,023.
- Unmatched Gazetteer rows: 1,121. Of these, 1,119 are in CBP with none of
  the 16 published (for example 01005 Barbour County, AL; 01007 Bibb County, AL; 01011 Bullock County, AL) and
  2 are not in CBP (15005 Kalawao County, HI; 48269 King County, TX).
- Unmatched CBP rows: 0, so there are no examples.

Second join:

One join, written to `data_clean/county_table.csv` by
`scripts/build_county_table.py`.

- Key: `GEOID` on both sides, 5-character text with leading zeros, unique on
  each side. On the ACS side it is the last 5 characters of `GEO_ID`.
- Kind: left join, one row to one row. The spine is the 2025 Gazetteer (all
  3,222 rows, Puerto Rico included), with `GEOID`, `GEOIDFQ`, `USPS` and
  `NAME`. From the ACS file only `med_rent_clean` is taken. The ACS file was
  already filtered to county rows.
- Rows in: 3,222 from the Gazetteer and 3,222 from ACS. Rows out: 3,222.
  Matched: 3,222.
- Unmatched Gazetteer rows: 0. Unmatched ACS rows: 0, so there are no
  examples. `med_rent_clean` is blank in 7 rows (for example 06003 Alpine
  County CA; 06091 Sierra County CA; 48033 Borden County TX) because the
  estimate was not computed, not because a county failed to match.
- Control total `med_rent_clean`: 3,081,499 before and after the join.

Third join:

Second file joined into `data_clean/county_table.csv` by
`scripts/build_county_table.py` (after the ACS rent join).

- Key: `GEOID` on both sides, 5-character text with leading zeros, unique on
  each side. On the Meal Gap side it is built from `FIPS`, which the County
  sheet stores as a whole number (4 digits for 318 counties), padded to 5
  characters.
- Kind: left join, one row to one row. The spine is `county_table.csv` (3,222
  rows, the 2025 Gazetteer with ACS rent). From the County sheet only
  `Overall Food Insecurity Rate`, `# of Food Insecure Persons Overall`,
  `Cost Per Meal` and `Census Region` are taken.
- Rows in: 3,222 from the spine and 3,144 from the County sheet. Rows out:
  3,222. Matched: 3,144.
- Unmatched spine rows: 78, all Puerto Rico municipios (for example 72001
  Adjuntas Municipio; 72003 Aguada Municipio; 72005 Aguadilla Municipio).
  Unmatched Meal Gap rows: 0, so there are no examples.
- Matched rows with a blank value: Kalawao County HI and Loving County TX have
  no food insecurity rate or persons count in the workbook.
- Columns 5 before, 9 after. Control total `med_rent_clean`: 3,081,499 before
  and after.

Fourth join:

Another file joined into `data_clean/county_table.csv` by
`scripts/build_county_table.py` (after the ACS rent and Meal Gap joins). It
takes `Median Household Income` from `data_clean/est24all_counties.csv`.

- Key: `GEOID` on the spine and `FIPS` on the SAIPE side, both 5-character text
  with leading zeros (318 begin with a zero), unique on each side.
- Kind: left join, one row to one row. The spine is `county_table.csv` (3,222
  rows, the 2025 Gazetteer). Only `Median Household Income` is taken.
- Rows in: 3,222 from the spine and 3,144 from SAIPE. Rows out: 3,222.
  Matched: 3,144.
- Unmatched spine rows: 78, all Puerto Rico municipios (for example 72001
  Adjuntas Municipio; 72003 Aguada Municipio; 72005 Aguadilla Municipio).
  Unmatched SAIPE rows: 0, so there are no examples.
- One matched county, Kalawao County HI, has the source's "." mark instead of
  an income, so 3,143 counties have a value. The mark was carried over
  unchanged.
- Columns 9 before, 10 after. Control total `med_rent_clean`: 3,081,499 before
  and after.

Fifth join:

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

Sixth join:

Another file joined into `data_clean/county_table.csv` by
`scripts/build_county_table.py` (after the LAUS join). It takes the cleaned
county venue file `data_clean/qcew_2025_county_venues.csv` without `area_title`
and `venue_types_with_a_row`, which were dropped before the join (20 columns to
18; no rows removed).

- Key: `GEOID` on both sides, 5-character text with leading zeros (303 begin
  with a zero on the QCEW side), unique on each side.
- Kind: left join, one row to one row. The spine is `county_table.csv` (3,222
  rows, the 2025 Gazetteer).
- Rows in: 3,222 from the spine and 2,990 from QCEW. Rows out: 3,222.
  Matched: 2,990.
- Unmatched spine rows: 232. Of these, 78 are Puerto Rico municipios, which
  the QCEW venue file does not cover, and 154 are other counties with no row
  for any of the 16 types (for example 01027 Clay County AL; 01029 Cleburne
  County AL; 01037 Coosa County AL). Unmatched QCEW rows: 0, so there are no
  examples.
- A blank type count means no row in QCEW, not a zero.
- Columns 14 before, 31 after. `venues_total` sums to 155,493, the same as in
  the cleaned QCEW file. `med_rent_clean` is unchanged at 3,081,499.

## Caveats

- Read the code columns as text. `GEOID` and `ANSICODE` look like whole
  numbers and would lose their leading zeros otherwise.
- Land area in square miles ranges from 2.046 to 145,767.488 (median 604.478,
  mean 1,097.7829). Water area in square miles ranges from 0 to 9,913.858
  (median 7.488, mean 84.1254).
- 3 counties have a water area of 0 square miles.
- Longitude has one positive value written with an explicit plus sign
  (+179.621188), which is a stray format to handle when parsing. Longitude
  ranges from -164.188912 to 179.621188.
- Some square-mile values end in a bare decimal point (for example "613."),
  so a strict number pattern would reject them.
- NAME mixes county types (County 2,999; Municipio 78; Parish 64; city 40;
  Borough 17; Area 11; Region 9; Municipality 2 as the final word).
  Connecticut rows are planning regions, so they may not match older
  Connecticut county codes in other files.
