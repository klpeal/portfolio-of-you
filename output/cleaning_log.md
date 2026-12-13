# Cleaning log

| file | step | column | what changed | rows affected |
|---|---|---|---|---|
| laucnty25 | 1 | FIPS (new) | State FIPS Code and County FIPS Code joined as 5-character text; originals kept | 3,221 |
| laucnty25 | 2 | Round_Rate (new) | Unemployment Rate (%) rounded to 2 decimals; original kept | 3,221 filled, 0 differ in value from the original |
| acsdt5y2024-b25064 | 1 (filter) | GEO_ID | kept county rows only (begins 0500000US) | 543,579 rows before, 3,222 after (540,357 removed) |
| acsdt5y2024-b25064 | 2 | est_clean (new, renamed in step 5) | copy of B25064_E001 with code -666666666 left blank; original kept | 7 |
| acsdt5y2024-b25064 | 3 | moe_clean (new) | copy of B25064_M001 with code -222222222 left blank; original kept | 7 |
| acsdt5y2024-b25064 | 4 | moe_clean | code -333333333 left blank | 0 |
| acsdt5y2024-b25064 | 5 | est_clean | renamed to med_rent_clean; no values changed | 0 values changed, 3,222 rows carry the new name |
| est24all | 1 (filter) | County FIPS Code | kept county rows only (code not 000) | 3,196 rows before, 3,144 after (52 removed) |
| est24all | 2 | FIPS (new) | State FIPS Code and County FIPS Code joined as 5-character text; originals kept | 3,144 |
| cbp23co | 1 | GEOID (new) | fipstate and fipscty joined as 5-character text; originals kept | 1,100,961 |
| cbp23co | 2 (filter) | fipscty | dropped statewide groups (999) | 1,100,961 rows before, 1,090,436 after (10,525 removed) |
| cbp23co | 3 (filter) | naics | kept the 16 venue codes | 1,090,436 rows before, 7,909 after (1,082,527 removed) |
| cbp23co | 4 (reshape) | naics, est | one row per county, one column per code, plus total and types published | 7,909 rows before, 2,023 after |
| 2025_Gaz_counties_national | 5 (filter) | USPS | dropped Puerto Rico | 3,222 rows before, 3,144 after (78 removed) |
| county_spine_venues | 6 (join) | GEOID | left join of venue counts to the gazetteer; blanks kept; venue_status added | 2,023 of 3,144 rows received counts |
| 2025_annual_by_area | 1 (filter) | agglvl_code, industry_code | kept county 6-digit rows for the 16 venue codes | 3,089,813 rows before, 22,156 after (3,067,657 removed) |
| 2025_annual_by_area | 2 (filter) | area_fips | kept gazetteer counties without Puerto Rico | 22,156 rows before, 21,365 after (791 removed) |
| 2025_annual_by_area | 3 | 6 employment and wage columns (new _clean copies) | blank where disclosure_code is N; originals kept | 14,788 |
| 2025_annual_by_area | 4 (reshape) | industry_code, annual_avg_estabs_count | one row per county, one column per code, ownership types added | 21,365 rows before, 2,990 after |
| county_table | 7 (join) | GEOID | left join of med_rent_clean onto the gazetteer (all 3,222 rows); key built from the last 5 characters of GEO_ID | 3,222 of 3,222 rows matched |
| MMG2026_2024 County sheet | 8 | GEOID (new) | FIPS padded to 5-character text; original kept | 3,144 |
| county_table | 9 (join) | GEOID | left join of 4 Meal Gap columns onto the gazetteer spine (3,222 rows); Puerto Rico unmatched | 3,144 of 3,222 rows matched, 78 unmatched |
| county_table | 10 (join) | GEOID = FIPS | left join of Median Household Income from the SAIPE county file onto the gazetteer spine (3,222 rows); Puerto Rico unmatched | 3,144 of 3,222 rows matched, 78 unmatched; 1 county marked "." |
| county_table | 11 | med_income_clean (new) | copy of Median Household Income with the "." mark (no estimate) left blank; original kept | 1 |
| county_table | 12 (join) | GEOID = FIPS | left join of Round_Rate, Labor Force and Unemployed from the cleaned LAUS file onto the gazetteer spine (3,222 rows); Kalawao County HI unmatched | 3,221 of 3,222 rows matched, 1 unmatched |
| qcew_2025_county_venues | 13 | area_title, venue_types_with_a_row | dropped both columns before the join; no rows removed | 2,990 rows, columns 20 before and 18 after |
| county_table | 14 (join) | GEOID | left join of the cleaned QCEW venue columns onto the gazetteer spine (3,222 rows); Puerto Rico and 154 counties with no venue row unmatched | 2,990 of 3,222 rows matched, 232 unmatched |
| acsdt5y2024-b01003 | 1 (filter) | GEO_ID | kept county rows only (begins 0500000US) | 616,690 rows before, 3,222 after (613,468 removed) |
| acsdt5y2024-b01003 | 2 | population_clean (new) | copy of B01003_E001 with any negative code left blank; original kept | 0 (the estimate has no codes) |
| acsdt5y2024-b01003 | 3 | moe_clean (new) | copy of B01003_M001 with code -555555555 left blank; original kept | 3,090 |
| county_table | 15 (join) | GEOID | left join of population_clean from the cleaned ACS B01003 county file onto the gazetteer spine (3,222 rows); key built from the last 5 characters of GEO_ID | 3,222 of 3,222 rows matched, 0 unmatched |
| app_counties | 1 | venues_per_10000 (new) | venues_total / population_clean x 10,000 for every county row; blank venue count stays blank, real zero stays zero; computed in the build script, county_table not changed | 2,990 computed, 232 blank, 13 zeros |
| app_counties | 2 | ticker (new) | county name letters (generic word removed) plus state code, 4 letters or more as needed to be unique in the state, e.g. BENT.AR | 3,222 |
| app_counties | 3 (filter) | rent, salary, unemployment_rate, cost_per_meal, venues_per_10000, population | kept counties with a value for all six factors | 3,222 rows before, 2,986 after (236 removed: 78 Puerto Rico, 158 other) |
| app_counties | 4 | 7 score columns (new) | percent of the 2,986 counties with a worse value, 0 to 100; lower-is-better factors count higher values; population in both directions | 2,986 |
| app_counties | 5 (join) | latitude, longitude (new) | left join of county center points (INTPTLAT, INTPTLONG) from the 2025 Gazetteer onto the 2,986 kept counties by GEOID (text), for the map; no row removed | 2,986 of 2,986 rows matched, 236 gazetteer rows unmatched (the counties left out in step 3) |
