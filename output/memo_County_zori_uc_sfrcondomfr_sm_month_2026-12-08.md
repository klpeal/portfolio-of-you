# Data memo: Zillow Observed Rent Index (ZORI), county, monthly

## Source and pull date

Zillow Research public CSV, pulled 2026-12-08 at 21:25 (UTC-6) from
https://files.zillowstatic.com/research/public_csvs/zori/County_zori_uc_sfrcondomfr_sm_month.csv.
Stored unedited as `data_raw/County_zori_uc_sfrcondomfr_sm_month_2026-12-08.csv`
(1,988,012 bytes). The SHA-256 hash of the file matches the manifest, and the
manifest row count (1,400) matches the rows found.

## Rows and unit of observation

1,400 rows and 151 columns: 9 descriptive columns and 142 monthly columns.
One row is one county, and the monthly columns hold its rent index in dollars.
The file is wide (one column per month). The key is the 5-character FIPS code
built from `StateCodeFIPS` (2 characters) and `MunicipalCodeFIPS` (3
characters): 1,400 distinct values, no duplicates, and 156 begin with a zero,
which are kept in the file. `RegionID` is also unique (1,400 values).

## Period

Monthly, from 2015-01-31 to 2026-10-31: 142 month-end columns, none skipped,
none repeated.

## Missing and duplicates

Missing values are concentrated in the monthly columns: 102,080 of 198,800
cells (51.35%). Coverage grows over time: 1,008 of 1,400 counties (72.00%)
have no value for 2015-01-31, 458 (32.71%) for 2024-10-31, and none for
2026-10-31. Only 365 counties have a value in every month, and 221 have
gaps between their first and last observed month. Among the descriptive
columns, only `Metro` has missing values (125 rows, 8.93%). No exact
duplicate rows and no duplicate values of the key.

## Caveats

- The 142 month headers are dates stored as text. The rows hold no dates.
- Rents range from 528.24 to 10,006.32 dollars across all 96,720 filled cells
  (median 1,316.74, mean 1,415.16). The 2026-10-31 column ranges from
  650.00 to 9,869.17 (median 1,493.75, mean 1,584.01).
- Because coverage changes over time, month-to-month averages compare
  different sets of counties; compare the same counties across months.
- `StateName` and `State` hold the same 2-letter code in all 1,400 rows, so
  `StateName` is not a full name. `RegionType` is "county" in every row.
- `SizeRank` is not unique (4 values appear twice).
- Connecticut has 8 rows with old county codes (09001 to 09015). None of the 8
  match the 2025 Census Gazetteer, which uses planning-region codes for
  Connecticut.
- The file covers 51 postal codes (50 states and DC) and no Puerto Rico rows.
- Per-column counts and statistics for all 144 numeric columns are in
  `output/zori_2026-12-08_per_column_checks.csv`.
