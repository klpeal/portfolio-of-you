"""Page: charts that help read the ranking."""

import streamlit as st

from charts import factor_distribution, fit_contributions, fit_map, rent_vs_salary, top_fit_scores
from common import center_page, how_it_works_link, current_answers, load_data, rank_counties, rank_sum_weights

center_page()
order, pref = current_answers()
weights = rank_sum_weights(order)
ranked = rank_counties(load_data(), weights, pref)

st.title("Portfolio Performance")
st.markdown('<div style="height: 3.5rem;"></div>', unsafe_allow_html=True)


def show(result: dict, name: str) -> None:
    st.plotly_chart(result["fig"], width="stretch", config={"displayModeBar": False})
    st.caption(result["caption"])
    with st.expander("Numbers behind this chart"):
        st.dataframe(result["marks"], hide_index=True, width="stretch")
        st.download_button("Download these numbers (CSV)", result["marks"].to_csv(index=False).encode("utf-8"),
                           file_name=f"{name}.csv", mime="text/csv", key="dl_" + name)


show(factor_distribution(weights), "factor_distribution")

st.header("The best fits")
show(top_fit_scores(ranked), "top10_fit_scores")

st.header("What drives the scores")
show(fit_contributions(ranked, weights, pref), "top10_fit_contributions")

st.header("Pay against rent")
show(rent_vs_salary(ranked), "rent_vs_salary")

st.header("The map")
show(fit_map(ranked), "fit_map")

how_it_works_link()
