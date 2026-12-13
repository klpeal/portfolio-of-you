"""Portfolio of You: a county-ranking website for a finance graduate. Run: streamlit run app.py"""

import streamlit as st

from common import current_answers, load_data, rank_counties, rank_sum_weights, style, ticker_tape

st.set_page_config(page_title="Portfolio of You", page_icon="📈", layout="wide")
style()

# Ticker tape on every page. The slot sits at the top; it is filled after the page has run, so the tape
# already reflects the answers the visitor has just given.
tape_slot = st.container()

pages = [
    st.Page("views/build.py", title="Build Your Portfolio", icon="🧩", default=True),
    st.Page("views/portfolio.py", title="Livability Portfolio", icon="📊"),
    st.Page("views/compare.py", title="Side-by-Side Analysis", icon="⚖️"),
    st.Page("views/charts_page.py", title="Portfolio Performance", icon="📈"),
    st.Page("views/how_it_works.py", title="How this works", icon="📘"),
]
st.navigation(pages).run()

_order, _pref = current_answers()
tape_slot.markdown(ticker_tape(rank_counties(load_data(), rank_sum_weights(_order), _pref)), unsafe_allow_html=True)
