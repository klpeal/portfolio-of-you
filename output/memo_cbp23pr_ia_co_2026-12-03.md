# Data memo: cbp23pr_ia_co_2026-12-03.zip (2023 County Business Patterns, Puerto Rico and island areas file)

## Source and pull date
Census Bureau, County Business Patterns. Pulled 2026-12-03T19:43:05-06:00 from https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23pr_ia_co.zip (182,975 bytes; SHA-256 d6aef1604af7... and row count in `data_raw/manifest.csv`). It was first pulled in the earlier project and is the same file (checksum recorded there). Full check results: `output/inspection_cbp23pr_ia_co_2026-12-03.md`.

## Rows and unit of observation
16,953 rows, 23 columns, inside `cbp23pr_ia_co.txt`. One row is one area (county, or a statewide group with `fipscty` 999) in one industry code, at six levels of the code at once: all sectors 108; 2-digit sector 1,293; 3-digit 2,659; 4-digit 3,969; 5-digit 4,332; 6-digit 4,592. Key `fipstate` + `fipscty` + `naics`: text, unique, leading zeros kept. 108 areas in 5 state or territory codes, including 239 statewide rows. Shape: long. The columns are identical in both CBP data files.

## Period
Reference year 2023, from the file name. There is no date column, so none is stored as text and no period is skipped.

## Missing and duplicates
No blank cell in any column. The size-class columns use `N` for not available, from 6,243 rows (36.8%) in `n<5` to 16,950 rows (100.0%) in `n1000_2`. Columns `n1000_3` and `n1000_4` hold only N, in all 16,953 rows, so they have no numbers. Exact duplicate rows: 0. Duplicate keys: 0. Numeric columns (minimum, median, mean, maximum): `est` 3, 6, 18.59, 12,333; `emp` 0, 49, 263.56, 208,446; `ap` 16, 1,240, 8,517.77, 8,362,279.

## Caveats
- The file mixes industry levels, so rows nest inside each other. Adding `est` down the whole column gives 315,239, against 58,417 on the 108 all-sector rows. Filter to one level first.
- The smallest `est` in the file is 3; counties and industries with fewer establishments have no row at all, so a missing row is not a zero.
- The noise flags `emp_nf`, `qp1_nf` and `ap_nf` show how much the figures were altered; `emp`, `qp1` and `ap` are not exact counts.
- `fipscty` 999 rows are statewide groups, not a county; leave them out of any county table.
