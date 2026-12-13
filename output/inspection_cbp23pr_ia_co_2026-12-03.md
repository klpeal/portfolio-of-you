# Inspection: cbp23pr_ia_co_2026-12-03.zip (file cbp23pr_ia_co.txt)

Ten checks from CLAUDE.md. Every figure comes from reading the whole file.

## 1. Rows and columns
16,953 data rows and 23 columns (comma-separated text with a header row, inside the zip).

## 2. Unit of observation
One row is one area (a county, or a statewide group with `fipscty` 999) in one industry code, and the codes come at six levels of detail at once, so `est` must not be added down the column.

## 3. Key column
Key: `fipstate` + `fipscty` + `naics`, all text. 16,953 distinct combinations in 16,953 rows, so the key is unique. Code lengths: `fipstate` 16,953 of length 2; `fipscty` 16,953 of length 3; `naics` 16,953 of length 6. Leading zeros kept: state codes begin with 0 in some rows: False; county codes: True.

## 4. Columns
| column | type | example |
|---|---|---|
| fipstate | text (identifier) | 60 |
| fipscty | text (identifier) | 010 |
| naics | text (code) | ------ |
| emp_nf | text | G |
| emp | whole number | 3334 |
| qp1_nf | text | G |
| qp1 | whole number | 20446 |
| ap_nf | text | G |
| ap | whole number | 88139 |
| est | whole number | 86 |
| n<5 | whole number (N when not available) | 29 |
| n5_9 | whole number (N when not available) | 25 |
| n10_19 | whole number (N when not available) | 13 |
| n20_49 | whole number (N when not available) | 8 |
| n50_99 | whole number (N when not available) | 7 |
| n100_249 | whole number (N when not available) | N |
| n250_499 | whole number (N when not available) | N |
| n500_999 | whole number (N when not available) | N |
| n1000 | whole number (N when not available) | N |
| n1000_1 | whole number (N when not available) | N |
| n1000_2 | whole number (N when not available) | N |
| n1000_3 | text | N |
| n1000_4 | text | N |

No column holds dates, and no date-like column is stored as text.

## 5. Period covered
No date column. The file name gives reference year 2023, so the period is 2023 for every row, and none is skipped.

## 6. Missing values
Blank cells: 0 in all columns, so no column has a blank. Not-available codes (the letter N) in the size-class columns:
| column | rows with N | share of rows |
|---|---|---|
| n<5 | 6,243 | 36.8% |
| n5_9 | 12,238 | 72.2% |
| n10_19 | 13,837 | 81.6% |
| n20_49 | 14,961 | 88.2% |
| n50_99 | 16,338 | 96.4% |
| n100_249 | 16,648 | 98.2% |
| n250_499 | 16,865 | 99.5% |
| n500_999 | 16,905 | 99.7% |
| n1000 | 16,940 | 99.9% |
| n1000_1 | 16,946 | 100.0% |
| n1000_2 | 16,950 | 100.0% |

## 7. Duplicates
Exact duplicate rows: 0. Key values that appear more than once: 0.

## 8. Numeric columns
| column | n | left out (N) | minimum | median | mean | maximum |
|---|---|---|---|---|---|---|
| emp | 16,953 | 0 | 0 | 49 | 263.56 | 208,446 |
| qp1 | 16,953 | 0 | 0 | 291 | 2,104.66 | 2,118,979 |
| ap | 16,953 | 0 | 16 | 1,240 | 8,517.77 | 8,362,279 |
| est | 16,953 | 0 | 3 | 6 | 18.59 | 12,333 |
| n<5 | 10,710 | 6,243 | 3 | 5 | 15.30 | 6,932 |
| n5_9 | 4,715 | 12,238 | 3 | 5 | 10.93 | 2,200 |
| n10_19 | 3,116 | 13,837 | 3 | 5 | 10.39 | 1,510 |
| n20_49 | 1,992 | 14,961 | 3 | 5 | 10.08 | 1,024 |
| n50_99 | 615 | 16,338 | 3 | 4 | 8.08 | 359 |
| n100_249 | 305 | 16,648 | 3 | 4 | 6.50 | 182 |
| n250_499 | 88 | 16,865 | 3 | 4 | 5.97 | 75 |
| n500_999 | 48 | 16,905 | 3 | 3 | 4.29 | 35 |
| n1000 | 13 | 16,940 | 3 | 3 | 4.69 | 16 |
| n1000_1 | 7 | 16,946 | 3 | 3 | 3.57 | 7 |
| n1000_2 | 3 | 16,950 | 4 | 4 | 5 | 7 |

## 9. Text columns with fewer than 60 distinct values
- emp_nf (3 values): J 6,653; G 5,763; H 4,537
- qp1_nf (3 values): G 6,308; H 5,986; J 4,659
- ap_nf (3 values): G 7,109; H 6,156; J 3,688
- n1000_3 (1 values): N 16,953
- n1000_4 (1 values): N 16,953

## 10. Shape
Long: one row per area and industry code, with no period columns (a single year).

## Levels of the industry code
all sectors 108; 2-digit sector 1,293; 3-digit 2,659; 4-digit 3,969; 5-digit 4,332; 6-digit 4,592
