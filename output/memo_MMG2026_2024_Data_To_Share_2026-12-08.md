# Data memo: MMG2026_2024_Data_To_Share_2026-12-08.xlsx (Map the Meal Gap 2026, 2024 estimates)

## Source and pull date
Feeding America, Map the Meal Gap 2026 (the Read Me sheet gives the file name `MMG2026_2024_Data_To_Share`, last updated July 28, 2026). This copy was taken from `MMG2026_Data_To_Share.zip`, which the earlier project recorded as downloaded 2026-12-03T17:56:54-06:00 from https://feedingamerica.pdx1.qualtrics.com/CP/File.php?F=F_LrSdL0dyjAbOnh8. It is identical to that project's copy (same SHA-256, 90905eaf08ee...; 597,800 bytes). It was placed in `data_raw/` on 2026-12-08 and is listed in `data_raw/manifest.csv`. Full check results: `output/inspection_MMG2026_2024_Data_To_Share_2026-12-08.md`.

## Rows and unit of observation
Six sheets; four are tables, checked separately: County 3,144 rows by 25 columns (one row is one county; key `FIPS`, text, 3,144 distinct values, no duplicates), Congressional District 436 by 19 (one row is one district), State 51 by 26 (one row is one state or the District of Columbia) and Metro Area (50+ Only) 57 by 8 (one row is one metropolitan area). The Read Me and National (50+ Only) sheets are notes and a stacked summary report, not tables. The four tables hold 3,688 data rows in all. Shape: long, one year per table.

## Period
All four tables hold one year: 2024, in every row (3,144 county rows). No year is skipped.

## Missing and duplicates
Exact duplicate rows: County 0, Congressional District 0, State 0, Metro Area 0. Duplicate keys: County 0, Congressional District 0, State 0, Metro Area 0. In the County table, 11 of 25 columns have no blank. The most blank columns: `Imputed Market Basket Data` 1,803 (57.3%); `Food Insecurity Rate among Black Persons (all ethnicities)` 1,666 (53.0%); `Food Insecurity Rate among Hispanic Persons (any race)` 1,284 (40.8%); `Food Insecurity Rate among White, non-Hispanic Persons` 62 (2.0%). The Read Me says a blank means the value is unavailable or not applicable; a blank is not zero. The text code `#N/A` appears 36 times in `Imputed Market Basket Data` and nowhere else in the County table; it is not a number and is counted as missing.

## Cleaning

Step: built `GEOID`, `FIPS` padded to 5-character text, for the 3,144 rows of the
County sheet (see Combining). No value was changed, and no row was removed.

## Combining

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

## Caveats
- `FIPS` is stored as a number, so 318 of the 3,144 county codes lose their leading zero and have four digits; Excel only displays the zero. Build a five-character text key before any join. The same applies to Congressional District (86 of 436 codes have three digits instead of four) and State (7 of 51 codes have one digit instead of two).
- The Read Me describes the food insecurity figures as modeled estimates to be read as approximations.
- Rates for Black and Hispanic residents are blank for many counties (see the blank counts above); do not compare counties on them without saying how many are missing.
- The 3,144 county rows are not checked here against another county list; that comes with any join.
