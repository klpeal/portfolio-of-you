"""Page: compare two counties side by side, like two stocks."""

import pandas as pd
import streamlit as st

from charts import compare_factor_scores
from common import FACTORS, badge, center_page, how_it_works_link, current_answers, load_data, rank_counties, rank_sum_weights, score_columns

center_page()
order, pref = current_answers()
weights = rank_sum_weights(order)
ranked = rank_counties(load_data(), weights, pref)
n = len(ranked)
by_ticker = ranked.set_index("ticker", drop=False)

st.title("Side-by-Side Analysis")
st.markdown('<p class="tagline">Two tickers, side by side.</p>', unsafe_allow_html=True)

tickers = ranked["ticker"].tolist()


def label(t: str) -> str:
    row = by_ticker.loc[t]
    return f"{t}  ·  {row['NAME']}, {row['USPS']}"


# A widget is forgotten when its page is left, so the picks are kept in session_state.
for slot, default in (("cmp_a", tickers[0]), ("cmp_b", tickers[1])):
    if slot not in st.session_state:
        st.session_state[slot] = st.session_state.get("saved_" + slot, default)
pick_a, pick_b = st.columns(2, gap="large")
with pick_a:
    ta = st.selectbox("First county (type to search)", tickers, format_func=label, key="cmp_a")
with pick_b:
    tb = st.selectbox("Second county (type to search)", tickers, format_func=label, key="cmp_b")
st.session_state["saved_cmp_a"], st.session_state["saved_cmp_b"] = ta, tb

a, b = by_ticker.loc[ta], by_ticker.loc[tb]
if ta == tb:
    st.warning("You picked the same county twice. Choose two different counties to compare.")

for column, county in zip(st.columns(2, gap="large"), (a, b)):
    with column:
        st.markdown(
            f"""<div class="pick center">
            <div class="label">Rank {int(county['rank']):,} of {n:,}</div>
            <span class="sym">{county['ticker']}</span>{badge(county['rating'])}
            <div class="sub"><b>{county['NAME']}, {county['USPS']}</b></div>
            <span class="fit">Fit {county['fit']:.1f}</span></div>""",
            unsafe_allow_html=True)
st.write("")

# ---------- factor by factor ---------------------------------------------------
cols = score_columns(pref)
formats = {
    "Rent": lambda r: f"${r['rent']:,.0f}",
    "Salary": lambda r: f"${r['salary']:,.0f}",
    "Job Outlook": lambda r: f"{r['unemployment_rate']:.1f}%",
    "Cost of Groceries": lambda r: f"${r['cost_per_meal']:.2f}",
    "Access to Entertainment": lambda r: f"{r['venues_per_10000']:.1f} ({int(r['venues_total']):,} venues)",
    "Population": lambda r: f"{int(r['population']):,}",
}
rows, wins_a, wins_b, ties = [], 0, 0, 0
for f in FACTORS:
    score_a, score_b = float(a[cols[f["label"]]]), float(b[cols[f["label"]]])
    if score_a > score_b:
        better, wins_a = ta, wins_a + 1
    elif score_b > score_a:
        better, wins_b = tb, wins_b + 1
    else:
        better, ties = "Tie", ties + 1
    rows.append({"Factor": f["label"], "Unit": f["unit"], ta: formats[f["label"]](a), tb: formats[f["label"]](b),
                 f"{ta} score (0-100)": round(score_a, 1), f"{tb} score (0-100)": round(score_b, 1),
                 "Better for you": better})
table = pd.DataFrame(rows)
st.subheader("Factor by factor")
st.dataframe(table, hide_index=True, width="stretch")
if ta != tb:
    st.write(f"**{ta}** is better on {wins_a} of 6 factors, **{tb}** on {wins_b}, and they tie on {ties}. "
             f"Fit score: {ta} {a['fit']:.1f}, {tb} {b['fit']:.1f}.")

result = compare_factor_scores(a, b, pref)
st.plotly_chart(result["fig"], width="stretch", config={"displayModeBar": False})
st.caption(result["caption"])
with st.expander("Numbers behind this chart"):
    st.dataframe(result["marks"], hide_index=True, width="stretch")

st.write("")
st.write("")
st.page_link("views/charts_page.py", label="See my Portfolio Performance", icon="📈")
how_it_works_link()
