"""Page 2: Livability Portfolio. The visitor's top pick and the market board ranking of the counties."""

import pandas as pd
import streamlit as st

from common import FACTORS, badge, center_page, how_it_works_link, current_answers, load_data, rank_counties, rank_sum_weights, score_columns

center_page()
order, population_pref = current_answers()
weights = rank_sum_weights(order)
data = load_data()
ranked = rank_counties(data, weights, population_pref)
best = ranked.iloc[0]

st.title("Livability Portfolio")
st.markdown('<div style="height: 3.5rem;"></div>', unsafe_allow_html=True)

st.markdown(
    f"""<div class="pick big">
    <div class="label">Your top pick</div>
    <span class="sym">{best['ticker']}</span>{badge(best['rating'])}
    <div class="county">{best['NAME']}, {best['USPS']}</div>
    <span class="fit">Fit {best['fit']:.1f}</span></div>""",
    unsafe_allow_html=True,
)

st.header("Your Market Board")
controls_a, controls_b = st.columns([1, 2])
with controls_a:
    top_n = st.slider("How many counties to show", 5, 100, 25, step=5)
with controls_b:
    states = st.multiselect("Only these states (leave empty for all)", sorted(ranked["USPS"].unique()))

view = ranked[ranked["USPS"].isin(states)] if states else ranked
view = view.head(top_n)

cols = score_columns(population_pref)
table = pd.DataFrame({
    "Rank": view["rank"],
    "Ticker": view["ticker"],
    "County": view["NAME"],
    "State": view["USPS"],
    "Fit score (0-100)": view["fit"].round(1),
    "Rating": view["rating"],
})
for f in FACTORS:
    table[f"{f['label']} score (0-100)"] = view[cols[f["label"]]].round(1)

st.dataframe(
    table, hide_index=True, width="stretch",
    column_config={"Fit score (0-100)": st.column_config.ProgressColumn(
        "Fit score (0-100)", min_value=0, max_value=100, format="%.1f")},
)
st.download_button("Download these counties (CSV)", table.to_csv(index=False).encode("utf-8"),
                   file_name="my_market_board.csv", mime="text/csv")

st.write("")
st.write("")
st.page_link("views/compare.py", label="Start a Side-by-Side Analysis", icon="⚖️")
st.write("")
st.page_link("views/charts_page.py", label="See my Portfolio Performance", icon="📈")
how_it_works_link()
