# Data memo: 2025_annual_by_area_2026-12-08.zip (2025 QCEW annual averages, one file per area)

## Source and pull date
Bureau of Labor Statistics, Quarterly Census of Employment and Wages. Pulled 2026-12-08T23:14:15-06:00 from https://data.bls.gov/cew/data/files/2025/csv/2025_annual_by_area.zip (114,997,862 bytes; SHA-256 and row count in `data_raw/manifest.csv`). The zip holds 4,451 files, one per area, with the same 43 columns. Full check results: `output/inspection_2025_annual_by_area_2026-12-08.txt`.

## Rows and unit of observation
3,089,813 rows, 43 columns. One row is one area, ownership type and industry code for 2025, at one of 36 aggregation levels. Establishment size is always "all sizes". Key `area_fips` + `own_code` + `industry_code` + `agglvl_code` + `size_code`: no duplicate keys. `area_fips` alone is not a key (4,451 distinct values). It is text of 5 characters with leading zeros kept; 1,123 codes contain a letter instead of five digits (for example `C1010`, a metropolitan or combined area). Shape: long. Of the rows, 2,947,425 are county rows.

## Period
2025, annual averages (`year` 2025 and `qtr` A in all 3,089,813 rows). No date column is stored as text and no period is skipped.

## Missing and duplicates
No blank cell in any column except the three disclosure-code columns, where a blank means the value is disclosed: `disclosure_code` blank in 1,229,454 rows (39.8%), `lq_disclosure_code` 1,217,641 (39.4%), `oty_disclosure_code` 1,152,022 (37.3%). Exact duplicate rows: 0. Duplicate keys: 0. Both were found by comparing a 64-bit fingerprint of each row.

## Cleaning

Cleaned files, rebuilt from the raw zip by `scripts/clean_qcew.py`:
`data_clean/qcew_2025_county_venue_rows.csv` (after step 3) and
`data_clean/qcew_2025_county_venues.csv` (after step 4). Control total
`annual_avg_estabs_count`: 380,804,037 in the raw files, where levels nest.

- Step 1 (filter): county 6-digit rows (`agglvl_code` 78) for the 16 venue
  codes. Rows before: 3,089,813; after: 22,156. Control total 162,386.
- Step 2 (filter): kept gazetteer counties without Puerto Rico. Rows before:
  22,156; after: 21,365; removed: 791 (550 unknown-county, 241 Puerto Rico and
  Virgin Islands). Control total 155,493.
- Step 3: added `_clean` copies of the 6 employment and wage columns, blank
  where `disclosure_code` is N. Rows affected: 14,788; 6,577 rows disclosed.
  Originals kept. 43 columns before, 49 after. Control total unchanged.
- Step 4 (reshape): one row per county, establishments added across ownership
  types. Rows before: 21,365; after: 2,990; 20 columns. Control total 155,493.
  A county and type with no row is blank, not zero. Employment and wages are
  not carried into this file.

## Combining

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
- The file mixes levels (county, state, national, metropolitan area). Rows nest inside each other, so adding `annual_avg_estabs_count` down the whole column gives about 380,804,037, against a largest single value of 12,112,924. Filter to one level first.
- 1,860,359 rows (60.2%) are flagged `N`, not disclosed. In the county rows flagged `N`, employment and wages are all 0 (tested earlier) while the establishment count is kept, so a 0 there means hidden, not none. The median of `annual_avg_emplvl` and of the wage columns is 0 because of these rows.
- `size_code`, `qtr` and `year` have a single value, so they carry no information.
- Counts are establishments covered by unemployment insurance; self-employed venues are not included.
