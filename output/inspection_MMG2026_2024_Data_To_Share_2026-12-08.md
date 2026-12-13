# Inspection: MMG2026_2024_Data_To_Share_2026-12-08.xlsx

Ten checks from CLAUDE.md, run on every table in the workbook.

Sheets present but not one table (ten checks not applicable): Read Me (text notes) and National (50+ Only) (a stacked summary report).

## Sheet: County

### 1. Rows and columns
3,144 data rows and 25 columns; the header is on spreadsheet row 1.

### 2. Unit of observation
One row is one county, with food insecurity and food cost measures for 2024.

### 3. Key column
Key: FIPS; text (identifier); 3,144 distinct values in 3,144 rows, so it is unique. Stored values: 3,144 stored as int. Lengths: 318 codes with 4 digits, 2,826 codes with 5 digits. Codes beginning with a stored zero: 0. Number format: '00000' in 3,144 cells. Excel displays the leading zero, but the stored value does not hold it.

### 4. Columns
| column | type | example |
|---|---|---|
| FIPS | text (identifier) | 1001 |
| State | text | AL |
| County, State | text | Autauga County, Alabama |
| Year | whole number | 2024 |
| Overall Food Insecurity Rate | decimal | 0.156 |
| # of Food Insecure Persons Overall | whole number | 9,350 |
| Food Insecurity Rate among Black Persons (all ethnicities) | decimal | 0.26 |
| Food Insecurity Rate among Hispanic Persons (any race) | decimal | 0.18 |
| Food Insecurity Rate among White, non-Hispanic Persons | decimal | 0.12 |
| SNAP Threshold | decimal | 1.3 |
| % FI ≤ SNAP Threshold | decimal | 0.444 |
| % FI > SNAP Threshold | decimal | 0.556 |
| Child Food Insecurity Rate | decimal | 0.203 |
| # of Food Insecure Children | whole number | 2,850 |
| % food insecure children in HH w/ HH incomes below 185 FPL | decimal | 0.67 |
| % food insecure children in HH w/ HH incomes above 185 FPL | decimal | 0.33 |
| Imputed Market Basket Data | text | imputed |
| Cost Per Meal | decimal | 3.68 |
| Weighted weekly $ needed by FI | decimal | 23.02 |
| Weighted Annual Food Budget Shortfall | whole number | 6,528,000 |
| Rural-Urban Continuum Code (2013) | whole number | 2 |
| Rural-Urban Continuum Code (2023) | whole number | 2 |
| Census Region | text | South |
| Census Division | text | East South Central |
| FNS Region | text | Southeast |

No column holds dates, and no date-like column is stored as text. Year is a whole number.

### 5. Period covered
Year column: first 2024, last 2024; skipped years: none; rows per year: 2024 3,144.

### 6. Missing values (blank cells)
| column | blank rows | share of rows |
|---|---|---|
| Overall Food Insecurity Rate | 2 | 0.1% |
| # of Food Insecure Persons Overall | 2 | 0.1% |
| Food Insecurity Rate among Black Persons (all ethnicities) | 1,666 | 53.0% |
| Food Insecurity Rate among Hispanic Persons (any race) | 1,284 | 40.8% |
| Food Insecurity Rate among White, non-Hispanic Persons | 62 | 2.0% |
| % FI ≤ SNAP Threshold | 2 | 0.1% |
| % FI > SNAP Threshold | 2 | 0.1% |
| Child Food Insecurity Rate | 2 | 0.1% |
| # of Food Insecure Children | 2 | 0.1% |
| % food insecure children in HH w/ HH incomes below 185 FPL | 2 | 0.1% |
| % food insecure children in HH w/ HH incomes above 185 FPL | 2 | 0.1% |
| Imputed Market Basket Data | 1,803 | 57.3% |
| Weighted Annual Food Budget Shortfall | 2 | 0.1% |
| Rural-Urban Continuum Code (2013) | 13 | 0.4% |

11 of 25 columns have no blank. Text codes such as #N/A are not blanks; they are counted in check 8 and listed in check 9.

### 7. Duplicates
Exact duplicate rows: 0. Key values that appear more than once: 0.

### 8. Numeric columns
| column | n | left out (blank) | left out (text code) | minimum | median | mean | maximum |
|---|---|---|---|---|---|---|---|
| Year | 3,144 | 0 | 0 | 2,024 | 2,024 | 2,024 | 2,024 |
| Overall Food Insecurity Rate | 3,142 | 2 | 0 | 0.058 | 0.161 | 0.1635 | 0.371 |
| # of Food Insecure Persons Overall | 3,142 | 2 | 0 | 40 | 4,420 | 16,105.4201 | 1,675,720 |
| Food Insecurity Rate among Black Persons (all ethnicities) | 1,478 | 1,666 | 0 | 0.07 | 0.3 | 0.2971 | 0.62 |
| Food Insecurity Rate among Hispanic Persons (any race) | 1,860 | 1,284 | 0 | 0.05 | 0.22 | 0.22 | 0.47 |
| Food Insecurity Rate among White, non-Hispanic Persons | 3,082 | 62 | 0 | 0.03 | 0.13 | 0.1282 | 0.31 |
| SNAP Threshold | 3,144 | 0 | 0 | 1.3 | 1.65 | 1.6842 | 2 |
| % FI ≤ SNAP Threshold | 3,142 | 2 | 0 | 0.028 | 0.562 | 0.5658 | 1 |
| % FI > SNAP Threshold | 3,142 | 2 | 0 | 0 | 0.438 | 0.4342 | 0.972 |
| Child Food Insecurity Rate | 3,142 | 2 | 0 | 0.066 | 0.2205 | 0.2246 | 0.445 |
| # of Food Insecure Children | 3,142 | 2 | 0 | 10 | 1,290 | 4,826.4354 | 453,310 |
| % food insecure children in HH w/ HH incomes below 185 FPL | 3,142 | 2 | 0 | 0 | 0.71 | 0.6991 | 1 |
| % food insecure children in HH w/ HH incomes above 185 FPL | 3,142 | 2 | 0 | 0 | 0.29 | 0.3018 | 1 |
| Cost Per Meal | 3,144 | 0 | 0 | 2.56 | 3.64 | 3.7 | 6.28 |
| Weighted weekly $ needed by FI | 3,144 | 0 | 0 | 16 | 22.765 | 23.1598 | 39.29 |
| Weighted Annual Food Budget Shortfall | 3,142 | 2 | 0 | 29,000 | 3,011,500 | 11,872,450.3501 | 1,270,757,000 |
| Rural-Urban Continuum Code (2013) | 3,131 | 13 | 0 | 1 | 6 | 5.0137 | 9 |
| Rural-Urban Continuum Code (2023) | 3,144 | 0 | 0 | 1 | 6 | 5.249 | 9 |

### 9. Text columns with fewer than 60 distinct values
- State (51 values): TX 254; GA 159; VA 133; KY 120; MO 115; KS 105; IL 102; NC 100; IA 99; TN 95; NE 93; IN 92; OH 88; MN 87; MI 83; MS 82; OK 77; AR 75; WI 72; AL 67; FL 67; PA 67; SD 66; CO 64; LA 64; NY 62; CA 58; MT 56; WV 55; ND 53; SC 46; ID 44; WA 39; OR 36; NM 33; AK 30; UT 29; MD 24; WY 23; NJ 21; NV 17; ME 16; AZ 15; MA 14; VT 14; NH 10; CT 9; HI 5; RI 5; DE 3; DC 1
- Imputed Market Basket Data (2 values): imputed 1,305; #N/A 36
- Census Region (4 values): South 1,422; Midwest 1,055; West 449; Northeast 218
- Census Division (9 values): West North Central 618; South Atlantic 588; West South Central 470; East North Central 437; East South Central 364; Mountain 281; Pacific 168; Middle Atlantic 150; New England 68
- FNS Region (7 values): Southeast 736; Midwest 623; Mountain Plains 575; Southwest 547; Mid-Atlantic 304; Western 229; Northeast 130

### 10. Shape
One row per unit with a Year column that holds a single year, so it is a long table that can be stacked with other years.

## Sheet: Congressional District

### 1. Rows and columns
436 data rows and 19 columns; the header is on spreadsheet row 1.

### 2. Unit of observation
One row is one congressional district of the 119th Congress.

### 3. Key column
Key: FIPS; text (identifier); 436 distinct values in 436 rows, so it is unique. Stored values: 436 stored as int. Lengths: 86 codes with 3 digits, 350 codes with 4 digits. Codes beginning with a stored zero: 0. Number format: '0000' in 436 cells. Excel displays the leading zero, but the stored value does not hold it.

### 4. Columns
| column | type | example |
|---|---|---|
| FIPS | text (identifier) | 101 |
| State | text | AL |
| District | text | Congressional District 1 (119th Congress), Alaba |
| Year | whole number | 2024 |
| Overall Food Insecurity Rate | decimal | 0.178 |
| # of Food Insecure Persons Overall | whole number | 135,050 |
| Food Insecurity Rate among Black Persons (all ethnicities) | decimal | 0.31 |
| Food Insecurity Rate among Hispanic Persons (any race) | decimal | 0.2 |
| Food Insecurity Rate among White, non-Hispanic Persons | decimal | 0.13 |
| SNAP Threshold | decimal | 1.3 |
| % FI ≤ SNAP Threshold | decimal | 0.492 |
| % FI > SNAP Threshold | decimal | 0.508 |
| Child Food Insecurity Rate | decimal | 0.24 |
| # of Food Insecure Children | whole number | 40,730 |
| % food insecure children in HH w/ HH incomes below 185 FPL | decimal | 0.69 |
| % food insecure children in HH w/ HH incomes above 185 FPL | decimal | 0.31 |
| Census Region | text | South |
| Census Division | text | East South Central |
| FNS Region | text | Southeast |

No column holds dates, and no date-like column is stored as text. Year is a whole number.

### 5. Period covered
Year column: first 2024, last 2024; skipped years: none; rows per year: 2024 436.

### 6. Missing values (blank cells)
| column | blank rows | share of rows |
|---|---|---|
| Food Insecurity Rate among Black Persons (all ethnicities) | 55 | 12.6% |
| Food Insecurity Rate among Hispanic Persons (any race) | 12 | 2.8% |

17 of 19 columns have no blank. Text codes such as #N/A are not blanks; they are counted in check 8 and listed in check 9.

### 7. Duplicates
Exact duplicate rows: 0. Key values that appear more than once: 0.

### 8. Numeric columns
| column | n | left out (blank) | left out (text code) | minimum | median | mean | maximum |
|---|---|---|---|---|---|---|---|
| Year | 436 | 0 | 0 | 2,024 | 2,024 | 2,024 | 2,024 |
| Overall Food Insecurity Rate | 436 | 0 | 0 | 0.078 | 0.151 | 0.1547 | 0.314 |
| # of Food Insecure Persons Overall | 436 | 0 | 0 | 60,410 | 118,200 | 120,600.9633 | 237,060 |
| Food Insecurity Rate among Black Persons (all ethnicities) | 381 | 55 | 0 | 0.02 | 0.29 | 0.289 | 0.42 |
| Food Insecurity Rate among Hispanic Persons (any race) | 424 | 12 | 0 | 0.09 | 0.21 | 0.2105 | 0.37 |
| Food Insecurity Rate among White, non-Hispanic Persons | 436 | 0 | 0 | 0.04 | 0.11 | 0.1125 | 0.21 |
| SNAP Threshold | 436 | 0 | 0 | 1.3 | 2 | 1.7938 | 2 |
| % FI ≤ SNAP Threshold | 436 | 0 | 0 | 0.166 | 0.5075 | 0.5098 | 0.877 |
| % FI > SNAP Threshold | 436 | 0 | 0 | 0.123 | 0.4925 | 0.4902 | 0.834 |
| Child Food Insecurity Rate | 436 | 0 | 0 | 0.081 | 0.204 | 0.2077 | 0.433 |
| # of Food Insecure Children | 436 | 0 | 0 | 13,350 | 33,605 | 35,012.5688 | 81,120 |
| % food insecure children in HH w/ HH incomes below 185 FPL | 436 | 0 | 0 | 0.19 | 0.61 | 0.5996 | 0.96 |
| % food insecure children in HH w/ HH incomes above 185 FPL | 436 | 0 | 0 | 0.04 | 0.39 | 0.4014 | 0.81 |

### 9. Text columns with fewer than 60 distinct values
- State (51 values): CA 52; TX 38; FL 28; NY 26; IL 17; PA 17; OH 15; GA 14; NC 14; MI 13; NJ 12; VA 11; WA 10; AZ 9; IN 9; MA 9; TN 9; CO 8; MD 8; MN 8; MO 8; WI 8; AL 7; SC 7; KY 6; LA 6; OR 6; CT 5; OK 5; AR 4; IA 4; KS 4; MS 4; NV 4; UT 4; NE 3; NM 3; HI 2; ID 2; ME 2; MT 2; NH 2; RI 2; WV 2; AK 1; DE 1; DC 1; ND 1; SD 1; VT 1; WY 1
- Census Region (4 values): South 165; West 104; Midwest 91; Northeast 76
- Census Division (9 values): South Atlantic 86; Pacific 71; East North Central 62; Middle Atlantic 55; West South Central 53; Mountain 33; West North Central 29; East South Central 26; New England 21
- FNS Region (7 values): Southeast 89; Western 77; Midwest 74; Southwest 69; Mid-Atlantic 52; Northeast 47; Mountain Plains 28

### 10. Shape
One row per unit with a Year column that holds a single year, so it is a long table that can be stacked with other years.

## Sheet: State

### 1. Rows and columns
51 data rows and 26 columns; the header is on spreadsheet row 1.

### 2. Unit of observation
One row is one state or the District of Columbia.

### 3. Key column
Key: FIPS; text (identifier); 51 distinct values in 51 rows, so it is unique. Stored values: 51 stored as int. Lengths: 7 codes with 1 digits, 44 codes with 2 digits. Codes beginning with a stored zero: 0. Number format: '00' in 51 cells. Excel displays the leading zero, but the stored value does not hold it.

### 4. Columns
| column | type | example |
|---|---|---|
| FIPS | text (identifier) | 1 |
| State Name | text | Alabama |
| State | text | AL |
| Year | whole number | 2024 |
| Overall Food Insecurity Rate | decimal | 0.178 |
| # of Food Insecure Persons Overall | whole number | 919,160 |
| Food Insecurity Rate among Black Persons (all ethnicities) | decimal | 0.31 |
| Food Insecurity Rate among Hispanic Persons (any race) | decimal | 0.19 |
| Food Insecurity Rate among White, non-Hispanic Persons | decimal | 0.13 |
| SNAP Threshold in State | decimal | 1.3 |
| % FI ≤ SNAP Threshold | decimal | 0.452 |
| % FI > SNAP Threshold | decimal | 0.548 |
| Child Food Insecurity Rate | decimal | 0.244 |
| # of Food Insecure Children | whole number | 276,640 |
| % food insecure Children in HH w/HH Incomes Below 185 FPL | decimal | 0.72 |
| % food insecure Children in HH w/HH Incomes Above 185 FPL | decimal | 0.28 |
| Senior Food Insecurity Rate | decimal | 0.076 |
| # of Food Insecure Seniors | whole number | 98,317 |
| Older Adult Food Insecurity Rate | decimal | 0.124 |
| # of Food Insecure Older Adults | whole number | 73,096 |
| Cost Per Meal | decimal | 3.58 |
| Weighted weekly $ needed by FI | decimal | 22.41 |
| Weighted Annual Food Budget Shortfall | whole number | 624,874,000 |
| Census Division | text | South |
| Census Region | text | East South Central |
| FNS Region | text | Southeast |

No column holds dates, and no date-like column is stored as text. Year is a whole number.

### 5. Period covered
Year column: first 2024, last 2024; skipped years: none; rows per year: 2024 51.

### 6. Missing values (blank cells)
| column | blank rows | share of rows |
|---|---|---|
| Food Insecurity Rate among Black Persons (all ethnicities) | 9 | 17.6% |
| Food Insecurity Rate among Hispanic Persons (any race) | 2 | 3.9% |

24 of 26 columns have no blank. Text codes such as #N/A are not blanks; they are counted in check 8 and listed in check 9.

### 7. Duplicates
Exact duplicate rows: 0. Key values that appear more than once: 0.

### 8. Numeric columns
| column | n | left out (blank) | left out (text code) | minimum | median | mean | maximum |
|---|---|---|---|---|---|---|---|
| Year | 51 | 0 | 0 | 2,024 | 2,024 | 2,024 | 2,024 |
| Overall Food Insecurity Rate | 51 | 0 | 0 | 0.112 | 0.152 | 0.1526 | 0.207 |
| # of Food Insecure Persons Overall | 51 | 0 | 0 | 83,570 | 790,510 | 1,031,020 | 6,062,890 |
| Food Insecurity Rate among Black Persons (all ethnicities) | 42 | 9 | 0 | 0.03 | 0.29 | 0.29 | 0.4 |
| Food Insecurity Rate among Hispanic Persons (any race) | 49 | 2 | 0 | 0.12 | 0.21 | 0.2157 | 0.31 |
| Food Insecurity Rate among White, non-Hispanic Persons | 51 | 0 | 0 | 0.04 | 0.11 | 0.1131 | 0.17 |
| SNAP Threshold in State | 51 | 0 | 0 | 1.3 | 2 | 1.7608 | 2 |
| % FI ≤ SNAP Threshold | 51 | 0 | 0 | 0.307 | 0.515 | 0.503 | 0.688 |
| % FI > SNAP Threshold | 51 | 0 | 0 | 0.312 | 0.485 | 0.497 | 0.693 |
| Child Food Insecurity Rate | 51 | 0 | 0 | 0.155 | 0.206 | 0.2057 | 0.273 |
| # of Food Insecure Children | 51 | 0 | 0 | 19,420 | 218,240 | 299,323.1373 | 1,995,810 |
| % food insecure Children in HH w/HH Incomes Below 185 FPL | 51 | 0 | 0 | 0.37 | 0.62 | 0.602 | 0.73 |
| % food insecure Children in HH w/HH Incomes Above 185 FPL | 51 | 0 | 0 | 0.27 | 0.38 | 0.398 | 0.63 |
| Senior Food Insecurity Rate | 51 | 0 | 0 | 0.036 | 0.083 | 0.0853 | 0.151 |
| # of Food Insecure Seniors | 51 | 0 | 0 | 8,311 | 95,762 | 148,309.7843 | 900,941 |
| Older Adult Food Insecurity Rate | 51 | 0 | 0 | 0.065 | 0.12 | 0.1237 | 0.233 |
| # of Food Insecure Older Adults | 51 | 0 | 0 | 5,658 | 65,641 | 98,984.5098 | 626,822 |
| Cost Per Meal | 51 | 0 | 0 | 3.17 | 3.68 | 3.7004 | 4.53 |
| Weighted weekly $ needed by FI | 51 | 0 | 0 | 19.81 | 23.01 | 23.1602 | 28.38 |
| Weighted Annual Food Budget Shortfall | 51 | 0 | 0 | 61,531,000 | 520,996,000 | 712,653,588.2353 | 4,257,453,000 |

### 9. Text columns with fewer than 60 distinct values
- State Name (51 values): Alabama 1; Alaska 1; Arizona 1; Arkansas 1; California 1; Colorado 1; Connecticut 1; Delaware 1; District of Columbia 1; Florida 1; Georgia 1; Hawaii 1; Idaho 1; Illinois 1; Indiana 1; Iowa 1; Kansas 1; Kentucky 1; Louisiana 1; Maine 1; Maryland 1; Massachusetts 1; Michigan 1; Minnesota 1; Mississippi 1; Missouri 1; Montana 1; Nebraska 1; Nevada 1; New Hampshire 1; New Jersey 1; New Mexico 1; New York 1; North Carolina 1; North Dakota 1; Ohio 1; Oklahoma 1; Oregon 1; Pennsylvania 1; Rhode Island 1; South Carolina 1; South Dakota 1; Tennessee 1; Texas 1; Utah 1; Vermont 1; Virginia 1; Washington 1; West Virginia 1; Wisconsin 1; Wyoming 1
- State (51 values): AL 1; AK 1; AZ 1; AR 1; CA 1; CO 1; CT 1; DE 1; DC 1; FL 1; GA 1; HI 1; ID 1; IL 1; IN 1; IA 1; KS 1; KY 1; LA 1; ME 1; MD 1; MA 1; MI 1; MN 1; MS 1; MO 1; MT 1; NE 1; NV 1; NH 1; NJ 1; NM 1; NY 1; NC 1; ND 1; OH 1; OK 1; OR 1; PA 1; RI 1; SC 1; SD 1; TN 1; TX 1; UT 1; VT 1; VA 1; WA 1; WV 1; WI 1; WY 1
- Census Division (4 values): South 17; West 13; Midwest 12; Northeast 9
- Census Region (9 values): South Atlantic 9; Mountain 8; West North Central 7; New England 6; Pacific 5; East North Central 5; East South Central 4; West South Central 4; Middle Atlantic 3
- FNS Region (7 values): Southeast 8; Mountain Plains 8; Western 7; Southwest 7; Northeast 7; Mid-Atlantic 7; Midwest 7

### 10. Shape
One row per unit with a Year column that holds a single year, so it is a long table that can be stacked with other years.

## Sheet: Metro Area (50+ Only)

### 1. Rows and columns
57 data rows and 8 columns; the header is on spreadsheet row 1.

### 2. Unit of observation
One row is one metropolitan area, with figures for people aged 50 and over.

### 3. Key column
Key: Metro Area Name; text; 57 distinct values in 57 rows, so it is unique.

### 4. Columns
| column | type | example |
|---|---|---|
| Metro Area Name | text | Atlanta-Sandy Springs-Roswell, GA |
| Year | whole number | 2024 |
| Total Senior Population (CPS) | decimal | 1,395,841.1185 |
| Senior Food Insecurity Rate | decimal | 0.079 |
| # of Food Insecure Seniors | whole number | 110,300 |
| Total Older Adults Population (CPS) | decimal | 872,783.2016 |
| Older Adult Food Insecurity Rate | decimal | 0.081 |
| # of Food Insecure Older Adults | whole number | 70,700 |

No column holds dates, and no date-like column is stored as text. Year is a whole number.

### 5. Period covered
Year column: first 2024, last 2024; skipped years: none; rows per year: 2024 57.

### 6. Missing values (blank cells)
| column | blank rows | share of rows |
|---|---|---|

8 of 8 columns have no blank. Text codes such as #N/A are not blanks; they are counted in check 8 and listed in check 9.

### 7. Duplicates
Exact duplicate rows: 0. Key values that appear more than once: 0.

### 8. Numeric columns
| column | n | left out (blank) | left out (text code) | minimum | median | mean | maximum |
|---|---|---|---|---|---|---|---|
| Year | 57 | 0 | 0 | 2,024 | 2,024 | 2,024 | 2,024 |
| Total Senior Population (CPS) | 57 | 0 | 0 | 153,365.9083 | 537,639.0057 | 752,531.6456 | 4,784,662.5651 |
| Senior Food Insecurity Rate | 57 | 0 | 0 | 0.037 | 0.078 | 0.0802 | 0.166 |
| # of Food Insecure Seniors | 57 | 0 | 0 | 10,300 | 34,400 | 64,249.1228 | 440,200 |
| Total Older Adults Population (CPS) | 57 | 0 | 0 | 102,620.6986 | 282,022.2672 | 423,162.6108 | 2,655,695.5924 |
| Older Adult Food Insecurity Rate | 57 | 0 | 0 | 0.045 | 0.105 | 0.1106 | 0.206 |
| # of Food Insecure Older Adults | 57 | 0 | 0 | 8,400 | 30,900 | 45,414.0351 | 276,200 |

### 9. Text columns with fewer than 60 distinct values
None.

### 10. Shape
One row per unit with a Year column that holds a single year, so it is a long table that can be stacked with other years.
