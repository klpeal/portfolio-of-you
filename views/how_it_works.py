"""Page: How this works. Data, sources and dates, the visitor's weights, the fit score, and the caveats."""

import pandas as pd
import streamlit as st

from common import FACTORS, LABELS, RATINGS, fit_scores, load_data, rank_counties, rank_sum_weights, score_columns

data = load_data()
n = len(data)

order = st.session_state.get("saved_order", LABELS)
pref = st.session_state.get("saved_pref", "Bigger place")
answered = "saved_order" in st.session_state
weights = rank_sum_weights(order)

st.markdown("<style>.stApp h1 { display: table; margin: 0 auto; text-align: center; }</style>", unsafe_allow_html=True)
st.title("How this works")
st.markdown('<div style="height: 3.5rem;"></div>', unsafe_allow_html=True)

# ---------- using the site (explanations moved here from the Build page) ---------------
st.header("Using the site")
st.markdown(f"""
**Build Your Portfolio.** Drag the six cards so that the factor that matters **most** to you is on top (rank 1) and the one
that matters **least** is at the bottom (rank 6). Each position becomes a weight, explained below. Under the
cards, choose whether you want a bigger or a smaller town/city; this decides which counties score higher on
Population. The weights you get are shown in the next section.

**Livability Portfolio.** Your top pick, the county with rank 1, is shown in the large card at the top with its ticker, rating and fit score. Below it, \"Your Market Board\" ranks the {n:,} counties by fit score. Rank 1 is the best fit for your answers.
The fit score runs from 0 to 100. Next to it are the six factor scores, also from 0 to 100: each is the percent of
the {n:,} counties whose value on that factor is worse, so a score of 80 means the county beats 80 percent of the
counties on that factor. Use the slider to show 5 to 100 counties, and the state box to look only at some states.
Sources are listed at the end of this page.

**Side-by-Side Analysis.** Pick any two counties by ticker or by name. The page shows each one's rank and fit score,
then every factor side by side with its unit, both scores, and which county is better for *you*. A bar chart shows
the six scores of the two counties. When you want a bigger or smaller town/city, Population follows that choice.

**Portfolio Performance.** The page opens with a pie chart, "Factor Distribution", that shows the weight your
ranking gave each factor as a percent of the fit score. Four more charts follow your answers: the ten best-fit
counties; how much each factor adds to those ten fit scores (the segments of a bar add up to its fit score);
every county's median household income against its rent, with your top 25 in gold; and a map of the 50 states and DC
with one dot per county, colored by fit score, with your top 25 ringed in green. Under each chart, "Numbers behind
this chart" shows the figures drawn and lets you download them.

**The ticker tape.** The scrolling band at the top of every page lists the 30 best-fit counties for your current
answers: the ticker, the fit score, and how many points above the *median* county's fit score it is. It updates when
you change your answers, and it pauses when you point at it.

**Ratings.** Like an analyst's call on a stock, each county gets a rating from its fit score compared with the other
counties (table below). Ratings describe your fit only; they are not financial advice.

**Download.** Under the market board, a button saves the counties you are looking at as a CSV file.
""")

# ---------- the visitor's weights -------------------------------------------------
st.header("Your weights")
if answered:
    st.write("These are the weights from the order you chose on the *Build Your Portfolio* page.")
else:
    st.write("You have not ranked the factors yet, so this shows the starting order. Go to *Build Your "
             "Portfolio*, drag the cards, and come back to see your own weights.")
shown = pd.DataFrame({
    "Rank (1 = most important)": weights["Rank"],
    "Factor": weights["Factor"],
    "Weight (points out of 21)": weights["Points"].astype(str) + " / 21",
    "Weight (percent of the fit score)": (weights["Weight"] * 100).round(1),
})
st.dataframe(shown, hide_index=True, width="stretch")
st.caption(f"The six weights add up to {weights['Weight'].sum():.2f} (6 + 5 + 4 + 3 + 2 + 1 = 21 points). "
           f"Population preference: {pref.lower().replace('place', 'town/city')}.")

st.header("How your answers become weights")
st.write("The site uses the **rank-sum** method. You put the six factors in order. The factor at rank *r* gets "
         "**(7 − r) points**, so rank 1 gets 6 points and rank 6 gets 1 point. A factor's weight is its points "
         "divided by the 21 points in total: **weight = (7 − r) ÷ 21**. A bigger weight means the factor "
         "counts more in the ranking.")

# ---------- the fit score ---------------------------------------------------------
st.header("How the fit score is computed")
st.write(f"1. **Score each factor from 0 to 100.** For every factor, a county's score is the percent of the "
         f"{n:,} counties on the site whose value on that factor is *worse* than the county's value. Where lower "
         f"is better (rent, unemployment, cost of groceries) a worse value is a higher one; where higher is better "
         f"(salary, entertainment) a worse value is a lower one. Counties with the same value share a score.")
st.write("2. **Population** has no fixed direction. If you want a bigger town/city, larger counties score higher; "
         "if you want a smaller town/city, smaller counties score higher.")
st.write("3. **Combine.** Fit score = (weight × score) added up over the six factors. It runs from 0 to 100.")
st.write(f"4. **Rank.** Rank 1 is the highest fit score. Because a score is the percent of counties that are worse, "
         f"the best county on a factor scores {(n - 1) / n * 100:.2f}, not 100, since a county is not worse than itself.")

st.subheader("Ratings")
labels_rows = []
ranked_now = rank_counties(data, weights, pref)
upper = 100
for floor, label in RATINGS:
    labels_rows.append({"Rating": label, "Fit-score percentile": f"{floor} to under {upper}" if upper < 100 else f"{floor} and above",
                        "Counties with this rating (your answers)": int((ranked_now["rating"] == label).sum())})
    upper = floor
st.dataframe(pd.DataFrame(labels_rows), hide_index=True, width="stretch")
st.caption("A county's fit-score percentile is the percent of the counties on the site with a lower fit score. "
           "A county rated Strong Buy beats at least 95 percent of the others on your weighted fit score.")

example = data[data["GEOID"] == "05007"].iloc[0]
cols = score_columns(pref)
rows = []
for w in weights.itertuples():
    score = float(example[cols[w.Factor]])
    rows.append({"Factor": w.Factor, "Score (0-100)": round(score, 1), "Weight": f"{w.Points} / 21",
                 "Weight × score": round(w.Weight * score, 2)})
total = float(fit_scores(data[data["GEOID"] == "05007"], weights, pref).iloc[0])
rows.append({"Factor": "Fit score", "Score (0-100)": None, "Weight": "21 / 21", "Weight × score": round(total, 2)})
st.subheader(f"Worked example: {example['NAME']}, {example['USPS']} ({example['ticker']})")
st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
st.caption("The example uses your current weights. Each fit score on the market board is computed this way.")

# ---------- the data --------------------------------------------------------------
st.header("The data: sources and dates")
st.write("Each factor is one column in a county table with one value per county. Dates are the year of the data "
         "and the day the file was downloaded.")
sources = pd.DataFrame([
    ["Rent", "Median gross monthly rent", "dollars per month", "Lower",
     "U.S. Census Bureau, American Community Survey 5-year estimates, table B25064", "2020-2024 (2024 release)", "2026-12-08"],
    ["Salary", "Median household income", "dollars per year", "Higher",
     "U.S. Census Bureau, Small Area Income and Poverty Estimates (SAIPE)", "2024", "2026-12-11"],
    ["Job Outlook", "Unemployment rate", "percent of the labor force", "Lower",
     "U.S. Bureau of Labor Statistics, Local Area Unemployment Statistics (LAUS)", "2025 annual average", "2026-12-08"],
    ["Cost of Groceries", "Cost per meal", "dollars per meal", "Lower",
     "Feeding America, Map the Meal Gap 2026", "2024", "2026-12-08"],
    ["Access to Entertainment", "Entertainment and recreation venues per 10,000 residents (16 kinds: museums, theaters, "
     "bars, fitness centers, golf clubs, casinos and others)", "venues per 10,000 residents", "Higher",
     "U.S. Bureau of Labor Statistics, Quarterly Census of Employment and Wages (venue counts), divided by ACS population",
     "2025 (venues); 2020-2024 (population)", "2026-12-08 (venues); 2026-12-12 (population)"],
    ["Population", "Total population", "people", "Your choice: bigger or smaller",
     "U.S. Census Bureau, American Community Survey 5-year estimates, table B01003",
     "2020-2024 (2024 release)", "2026-12-12"],
], columns=["Factor", "What it measures", "Unit", "Better when", "Source", "Data year", "Date downloaded"])
st.table(sources.set_index("Factor"))
st.markdown(
    '<p style="font-size: 0.75rem; opacity: 0.65; line-height: 1.4;">The list of counties, and each county\'s center point '
    'for the map, come from the U.S. Census Bureau 2025 Gazetteer (downloaded 2026-12-08). Every source was joined to it '
    'by the 5-digit county code (FIPS), kept as text so that a code such as 05007 (Benton County, Arkansas) keeps its '
    'leading zero.</p>', unsafe_allow_html=True)

# ---------- caveats ---------------------------------------------------------------
st.header("Caveats")
st.markdown(f"""
- **Counties left out.** The Census list has 3,222 counties. The site ranks **{n:,}**, the ones with a value on all
  six factors. 236 are left out: all 78 in Puerto Rico, and 158 others. Of those 158, 154 have no venue count, 7 have
  no rent estimate, 1 has no income estimate and 1 has no unemployment rate (some counties lack more than one).
  A missing value is never treated as zero.
- **Counties with no venue count.** The 154 counties with no venue count may have no venues or may have had the
  count withheld; the data cannot tell which.
- **Small counties.** Venues per 10,000 residents moves a lot in a small county, where one venue changes the rate
  noticeably. Of the 50 highest rates, 41 are in counties with fewer than 5,000 residents, and 249 of the {n:,}
  counties are that small. All counties are kept, so a small county can rank high on entertainment.
- **Salary is a household income.** It is the median income of all households in the county, not a finance salary.
- **Unemployment is not a forecast.** It is the 2025 rate. The site calls it "Job Outlook" and treats a lower rate as
  better, but a rate does not predict future jobs. Outside Puerto Rico the 2025 figures are 11-month averages that leave out October 2025, because
  that month's data were not collected during the federal government shutdown.
- **Rent is an estimate.** It is the American Community Survey's 5-year median gross rent (2020-2024), not the rent
  on an apartment listed today, and it is not from Zillow.
- **Scores compare counties only with each other.** A score of 80 means a county is better than 80 percent of the
  {n:,} counties on the site, not that it is good in any absolute sense.
- **Your ranking is a guide.** It reflects only these six factors, and the weights are the rank-sum weights above.
""")
st.markdown("#### Tickers")
st.write("Each county has a ticker, like a stock symbol: letters from the county's name plus its state, for example "
         "**BENT.AR** for Benton County, Arkansas. Tickers are unique and carry no financial meaning.")
