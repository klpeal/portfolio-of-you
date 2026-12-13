# Public datasets on county unemployment

Checked on 2026-12-08. Downloaded so far: the 2025 county annual-average
spreadsheet from dataset 1 (saved by hand, because BLS refused a script). See
`data_raw/manifest.csv`.

Only the first three give an unemployment rate (the second needs one division).
The last two describe jobs and hiring, which help explain it.

## 1. Local Area Unemployment Statistics (LAUS)

- **Publisher:** U.S. Bureau of Labor Statistics (BLS)
- **One row:** in the county flat file, one measure (such as the unemployment
  rate) for one county in one month or one annual average
- **Years covered:** from 1990; latest county annual averages are 2025, with
  monthly figures into 2026
- **Landing page:** https://www.bls.gov/lau/
- **Download:** https://download.bls.gov/pub/time.series/la/ (file
  `la.data.64.County`); annual tables at https://www.bls.gov/lau/tables.htm
- **Terms:** public domain; BLS asks to be cited as the source
  (https://www.bls.gov/bls/linksite.htm)

## 2. American Community Survey, table B23025 (Employment Status)

- **Publisher:** U.S. Census Bureau
- **One row:** one geography (counties and many other kinds), with estimates and
  margins of error as columns
- **Years covered:** the file linked here pools 2020-2024 into one estimate;
  earlier releases were not checked
- **Landing page:** https://www.census.gov/programs-surveys/acs/
- **Download:** https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b23025.dat
- **Terms:** no license or public-domain statement found for downloaded files.
  The Census Bureau asks to be cited
  (https://www.census.gov/about/policies/citation.html). For federal works in
  general, see https://www.usa.gov/government-copyright
- **Note:** the file has counts, not a rate. Divide unemployed (`B23025_E005`)
  by civilian labor force (`B23025_E003`).

## 3. County-level data sets: unemployment and median household income

- **Publisher:** USDA Economic Research Service (ERS)
- **One row:** one measure for one year for one area (US, state or county)
- **Years covered:** 2000-2023 (last updated January 31, 2025)
- **Landing page:** https://www.ers.usda.gov/data-products/county-level-data-sets
- **Download:** https://www.ers.usda.gov/media/5497/unemployment-and-median-household-income-for-the-united-states-states-and-counties-2000-23.csv
- **Terms:** no license or public-domain statement found. ERS says it follows
  USDA website policies
  (https://www.ers.usda.gov/about-ers/policies-and-standards/website); the USDA
  policy page refused the request, so it was not read. ERS gives a recommended
  citation on its documentation page
  (https://www.ers.usda.gov/data-products/county-level-data-sets/documentation)
- **Note:** the unemployment figures come from BLS LAUS (dataset 1), so this is
  not an independent check on it. The US row has the code `0`, not `00000`, so
  check county codes for lost leading zeros.

## 4. Quarterly Census of Employment and Wages (QCEW)

- **Publisher:** U.S. Bureau of Labor Statistics
- **One row:** in the county high-level files, one county, ownership type and
  industry group for one quarter or year
- **Years covered:** 1990 to 2026 (more limited for 1975-1989); 2026 is
  quarterly only so far
- **Landing page and download:** https://www.bls.gov/cew/downloadable-data-files.htm
- **Terms:** the download page links to the BLS public-domain statement
  (https://www.bls.gov/bls/linksite.htm)

## 5. Quarterly Workforce Indicators (QWI)

- **Publisher:** U.S. Census Bureau, Longitudinal Employer-Household Dynamics
  (LEHD) program
- **One row:** one combination of area, industry, ownership and worker or firm
  characteristics for one period
- **Years covered:** varies by state. Start years run from 1990 to 2010. Most
  state files end in the first quarter of 2026, but Arizona and Puerto Rico end
  in late 2025, Michigan in 2021 and Alaska in 2016
- **Landing page:** https://lehd.ces.census.gov/data/
- **Download:** https://lehd.ces.census.gov/data/qwi/latest_release/ (one folder
  per state)
- **Terms:** no license statement found; the landing page gives a citation
  format. For federal works in general, see
  https://www.usa.gov/government-copyright

---

# Public datasets on county median income

Checked on 2026-12-08. Downloaded so far: the 2024 SAIPE state and county file
(dataset 1). See `data_raw/manifest.csv`.

The first two give median household income and the third a median family income.
The last two give averages or totals, not medians.

No license statement was found for any of these five. For federal works in
general, see https://www.usa.gov/government-copyright

## 1. Small Area Income and Poverty Estimates (SAIPE)

- **Publisher:** U.S. Census Bureau
- **One row:** the US, one state or one county for one year, with median
  household income and its 90% range
- **Years covered:** 1989, 1993 and 1995-2024
- **Landing page:** https://www.census.gov/programs-surveys/saipe.html
- **Download (2024):** https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24all.xls
- **Terms:** no license statement found; the Census Bureau asks to be cited
  (https://www.census.gov/about/policies/citation.html)

## 2. American Community Survey, table B19013 (Median Household Income)

- **Publisher:** U.S. Census Bureau
- **One row:** one geography (counties and many other kinds), with the median
  and its margin of error
- **Years covered:** the file linked here pools 2020-2024 into one estimate, in
  2024 dollars; earlier releases were not checked
- **Landing page:** https://www.census.gov/programs-surveys/acs/
- **Download:** https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b19013.dat
- **Terms:** no license statement found; the Census Bureau asks to be cited
  (https://www.census.gov/about/policies/citation.html)

## 3. HUD Income Limits (median family income)

- **Publisher:** U.S. Department of Housing and Urban Development (HUD)
- **One row:** not confirmed, because the file was not opened. HUD sets the
  figures by metropolitan area (or part of one) and non-metropolitan county, so
  counties in one area can share a figure
- **Years covered:** fiscal years 1986-2026
- **Landing page:** https://www.huduser.gov/portal/datasets/il.html
- **Download (FY 2026):** https://www.huduser.gov/portal/datasets/il/il26/Section8-FY26.xlsx
- **Terms:** no license statement found; the site's disclaimer sets no reuse
  conditions (https://www.huduser.gov/portal/about/disclaimer.html)
- **Note:** the site blocks simple scripts, so download in a browser.

## 4. County personal income, table CAINC1

- **Publisher:** U.S. Bureau of Economic Analysis (BEA)
- **One row:** one measure for one area, with a column for each year. The
  measures are total personal income, population and per capita income
- **Years covered:** 1969-2025
- **Landing page:** https://www.bea.gov/data/income-saving/personal-income-county-metro-and-other-areas
- **Download:** https://apps.bea.gov/regional/zip/CAINC1.zip
- **Terms:** no license statement found on the policies page
  (https://www.bea.gov/about/policies-and-information)
- **Note:** per capita income is an average per person, not a median.

## 5. Statistics of Income, county data

- **Publisher:** Internal Revenue Service (IRS)
- **One row:** one county (plus state total rows, county code `000`) in the
  file without income brackets; one county and income bracket in the other
- **Years covered:** tax years 1989-2023
- **Landing page:** https://www.irs.gov/statistics/soi-tax-stats-county-data
- **Download (2023):** https://www.irs.gov/pub/irs-soi/23incyallnoagi.csv (no
  brackets); https://www.irs.gov/pub/irs-soi/23incyallagi.csv (by bracket)
- **Terms:** no license statement found
- **Note:** gives counts of tax returns and income totals, not a median.

---

# Sources for counting entertainment venues, beyond County Business Patterns

Checked on 2026-12-08. Downloaded so far: source 1, the 2025 QCEW county file.

County Business Patterns hides any county and industry count below 3 and leaves
out most government and nonprofit venues. The first source below is the best
test of whether official counts can fill the gaps. The next three list individual
places instead of county counts.

## 1. Quarterly Census of Employment and Wages (QCEW)

- **Publisher:** U.S. Bureau of Labor Statistics
- **One row:** one county, ownership type and industry code for one quarter or
  year. Ownership types are private, federal, state and local government
- **Years covered:** 1975-2026 (2026 by quarter only so far; 2025 by year).
  Industry codes of this kind start in 1990, with more limited data for 1975-1989
- **Landing page:** https://www.bls.gov/cew/downloadable-data-files.htm
- **Download:** https://data.bls.gov/cew/data/files/2025/csv/2025_annual_by_area.zip
  (layout: https://www.bls.gov/cew/about-data/downloadable-file-layouts/quarterly/naics-based-quarterly-layout.htm)
- **Terms:** public domain; BLS asks to be cited
  (https://www.bls.gov/opub/copyright-information.htm)
- **Tested on 2026-12-08:** downloaded to `data_raw/`. Where employment and wages
  are hidden (flag `N`), the establishment count is still published in nearly
  every row, and all 16 venue codes appear at county level. QCEW counts
  establishments covered by unemployment insurance, so self-employed venues
  are not included. BLS blocks scripts on its main pages (www.bls.gov), but not
  on the data file link above.

## 2. Overture Maps Places

- **Publisher:** Overture Maps Foundation
- **One row:** one place, as a map point with a name, category and address
- **Years covered:** a current snapshot, released monthly (latest seen:
  2026-11-18.0); no history was checked
- **Landing page:** https://docs.overturemaps.org/guides/places/
- **Download:** `s3://overturemaps-us-west-2/release/2026-11-18.0/theme=places/type=place/`
  (category list: https://labs.overturemaps.org/web-tools/taxonomy-explorer/taxonomy/2026-10-21.0/taxonomy.csv)
- **Terms:** free; CDLA Permissive 2.0 or Apache 2.0, depending on the source
  of each record
- **Notes:** categories seen include museum, zoo, aquarium, casino, theater and
  dance club; bar and bowling alley were not confirmed. The project warns of
  duplicates, junk entries and uneven completeness. There is no county column,
  so each point must be matched to a county boundary.

## 3. Foursquare Open Source Places

- **Publisher:** Foursquare
- **One row:** one place, with a category code and dates opened or closed
- **Years covered:** a current snapshot; the latest release date was not found
- **Landing page:** https://docs.foursquare.com/data-products/docs/fsq-places-open-source
- **Download:** by sign-up at https://places.foursquare.com/ (how to:
  https://docs.foursquare.com/data-products/docs/access-fsq-os-places)
- **Terms:** Apache 2.0, free
- **Note:** over 1,000 categories; which ones cover bars, museums and zoos was
  not checked. No county column.

## 4. OpenStreetMap

- **Publisher:** OpenStreetMap contributors, extracts by Geofabrik
- **One row:** one mapped feature (point, line or area) with tags such as
  `amenity=bar`
- **Years covered:** current data, with monthly snapshots
- **Landing page and download:** https://download.geofabrik.de/north-america/us.html
  (the whole US file is about 12 GB)
- **Terms:** Open Database License 1.0; free, but derived databases must be
  shared under the same license
  (https://wiki.openstreetmap.org/wiki/Open_Data_Commons_Open_Database_License)
- **Note:** built by volunteers, so completeness was not verified. No county
  column.

## 5. Museum Data Files

- **Publisher:** Institute of Museum and Library Services
- **One row:** not confirmed, probably one museum
- **Years covered:** 2018 only; the agency says it has no plans to update it
- **Landing page and download:** https://www.imls.gov/research-evaluation/data/museum-data-files
- **Terms:** not stated on the page
- **Note:** museums, zoos, aquariums and similar only. County codes are not
  listed among its fields.

## 6. Nonemployer Statistics

- **Publisher:** U.S. Census Bureau
- **One row:** one county, industry and year, for businesses with no paid staff
- **Years covered:** 1997-2024; counts from 2025 onward get privacy protection
- **Landing page and download:** https://www.census.gov/programs-surveys/nonemployer-statistics/data/datasets.html
- **Terms:** not read; the Census Bureau asks to be cited
  (https://www.census.gov/about/policies/citation.html)
- **Note:** whether venue types such as bars and museums can be told apart was
  not checked.
