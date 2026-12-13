# Portfolio of You

A county-ranking site for the FDA I (FINN 43203) capstone. It answers one question: where in the United States is a home still affordable on a finance salary, and what does it cost to live there? The site treats counties like stocks: each county has a ticker symbol (for example `BENT.AR`), a fit score and a rating.

**Live site:** _add the Streamlit link here after deploying_

## How to use it

1. **Build Your Portfolio:** drag six factor cards into the order that matters to you, and say whether you want a bigger or a smaller town/city.
2. **Livability Portfolio:** see your top-ranked county and a ranked table of 2,986 counties, with a download.
3. **Side-by-Side Analysis:** compare any two counties factor by factor.
4. **Portfolio Performance:** charts and a map that follow your answers.
5. **How this works:** the weights, the fit score, the data sources and the caveats.

## Data

Every county has one value per factor, joined by the 5-digit county code (FIPS, kept as text):

| Factor | Source |
|---|---|
| Rent | U.S. Census Bureau, American Community Survey 5-year, table B25064 |
| Salary | U.S. Census Bureau, SAIPE (median household income, 2024) |
| Job Outlook | U.S. Bureau of Labor Statistics, LAUS (unemployment rate, 2025) |
| Cost of Groceries | Feeding America, Map the Meal Gap 2026 |
| Access to Entertainment | BLS Quarterly Census of Employment and Wages (venues), per 1,000 residents |
| Population | U.S. Census Bureau, American Community Survey 5-year, table B01003 (new source) |

The site reads one file, `data_clean/app_counties.csv` (2,986 counties with a value on all six factors). Raw downloads are not in this repository. The scripts in `scripts/` rebuild every cleaned file from the raw files, and `output/` holds the data memos, the cleaning log and the chart files.

## Run it locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Files

- `app.py`: entry point and navigation
- `common.py`: data loading, weights, scores, ratings, styling
- `charts.py`: the Plotly charts
- `views/`: one file per page
- `.streamlit/config.toml`: theme
