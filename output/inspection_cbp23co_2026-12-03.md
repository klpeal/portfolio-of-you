# Inspection: cbp23co_2026-12-03.zip (file cbp23co.txt)

Ten checks from CLAUDE.md. Every figure comes from reading the whole file.

## 1. Rows and columns
1,100,961 data rows and 23 columns (comma-separated text with a header row, inside the zip).

## 2. Unit of observation
One row is one area (a county, or a statewide group with `fipscty` 999) in one industry code, and the codes come at six levels of detail at once, so `est` must not be added down the column.

## 3. Key column
Key: `fipstate` + `fipscty` + `naics`, all text. 1,100,961 distinct combinations in 1,100,961 rows, so the key is unique. Code lengths: `fipstate` 1,100,961 of length 2; `fipscty` 1,100,961 of length 3; `naics` 1,100,961 of length 6. Leading zeros kept: state codes begin with 0 in some rows: True; county codes: True.

## 4. Columns
| column | type | example |
|---|---|---|
| fipstate | text (identifier) | 01 |
| fipscty | text (identifier) | 001 |
| naics | text (code) | ------ |
| emp_nf | text | G |
| emp | whole number | 12749 |
| qp1_nf | text | G |
| qp1 | whole number | 125014 |
| ap_nf | text | G |
| ap | whole number | 527009 |
| est | whole number | 968 |
| n<5 | whole number (N when not available) | 471 |
| n5_9 | whole number (N when not available) | 210 |
| n10_19 | whole number (N when not available) | 144 |
| n20_49 | whole number (N when not available) | 94 |
| n50_99 | whole number (N when not available) | 34 |
| n100_249 | whole number (N when not available) | 11 |
| n250_499 | whole number (N when not available) | 3 |
| n500_999 | whole number (N when not available) | N |
| n1000 | whole number (N when not available) | N |
| n1000_1 | whole number (N when not available) | N |
| n1000_2 | whole number (N when not available) | N |
| n1000_3 | whole number (N when not available) | N |
| n1000_4 | whole number (N when not available) | N |

No column holds dates, and no date-like column is stored as text.

## 5. Period covered
No date column. The file name gives reference year 2023, so the period is 2023 for every row, and none is skipped.

## 6. Missing values
Blank cells: 0 in all columns, so no column has a blank. Not-available codes (the letter N) in the size-class columns:
| column | rows with N | share of rows |
|---|---|---|
| n<5 | 353,543 | 32.1% |
| n5_9 | 702,365 | 63.8% |
| n10_19 | 801,928 | 72.8% |
| n20_49 | 883,554 | 80.3% |
| n50_99 | 1,011,557 | 91.9% |
| n100_249 | 1,046,594 | 95.1% |
| n250_499 | 1,084,924 | 98.5% |
| n500_999 | 1,095,262 | 99.5% |
| n1000 | 1,096,914 | 99.6% |
| n1000_1 | 1,099,448 | 99.9% |
| n1000_2 | 1,099,803 | 99.9% |
| n1000_3 | 1,100,280 | 99.9% |
| n1000_4 | 1,100,637 | 100.0% |

## 7. Duplicates
Exact duplicate rows: 0. Key values that appear more than once: 0.

## 8. Numeric columns
| column | n | left out (N) | minimum | median | mean | maximum |
|---|---|---|---|---|---|---|
| emp | 1,100,961 | 0 | 0 | 75 | 730.62 | 3,987,736 |
| qp1 | 1,100,961 | 0 | 0 | 818 | 12,993.29 | 109,765,074 |
| ap | 1,100,961 | 0 | 5 | 3,492 | 50,095.28 | 339,413,027 |
| est | 1,100,961 | 0 | 3 | 8 | 44.31 | 304,988 |
| n<5 | 747,418 | 353,543 | 3 | 7 | 35.67 | 194,117 |
| n5_9 | 398,596 | 702,365 | 3 | 6 | 19.98 | 44,699 |
| n10_19 | 299,033 | 801,928 | 3 | 6 | 18.69 | 31,163 |
| n20_49 | 217,407 | 883,554 | 3 | 5 | 18.36 | 21,960 |
| n50_99 | 89,404 | 1,011,557 | 3 | 5 | 13.28 | 7,280 |
| n100_249 | 54,367 | 1,046,594 | 3 | 5 | 11.37 | 4,089 |
| n250_499 | 16,037 | 1,084,924 | 3 | 4 | 8.54 | 1,073 |
| n500_999 | 5,699 | 1,095,262 | 3 | 4 | 7.47 | 362 |
| n1000 | 4,047 | 1,096,914 | 3 | 4 | 8.04 | 252 |
| n1000_1 | 1,513 | 1,099,448 | 3 | 4 | 6.29 | 118 |
| n1000_2 | 1,158 | 1,099,803 | 3 | 4 | 6.00 | 72 |
| n1000_3 | 681 | 1,100,280 | 3 | 4 | 5.61 | 45 |
| n1000_4 | 324 | 1,100,637 | 3 | 4 | 6.40 | 72 |

## 9. Text columns with fewer than 60 distinct values
- emp_nf (3 values): G 398,087; J 397,022; H 305,852
- qp1_nf (3 values): G 444,057; H 379,377; J 277,527
- ap_nf (3 values): G 479,955; H 386,378; J 234,628

## 10. Shape
Long: one row per area and industry code, with no period columns (a single year).

## Levels of the industry code
all sectors 3,192; 2-digit sector 50,500; 3-digit 128,406; 4-digit 237,478; 5-digit 325,249; 6-digit 356,136
