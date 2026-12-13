"""Page 1: Build Your Portfolio. The visitor drags six factor cards into order and answers the population question."""

import streamlit as st
from streamlit_sortables import sort_items

from common import GOLD, GREEN, LABELS, PANEL, TEXT, center_page, how_it_works_link

center_page()
st.markdown(
    f"""
    <style>
    .site-title {{ text-align: center; color: {GOLD}; font-size: clamp(2.2rem, 6.5vw, 4rem); font-weight: 700;
                  line-height: 1.15; margin: 1.6rem 0 .2rem 0; }}
    .stApp h1 {{ font-size: clamp(1.5rem, 4vw, 2.1rem); }}
    .stApp h2 {{ font-size: clamp(1.2rem, 3vw, 1.6rem); }}
    </style>
    <div class="site-title">Where Should I Live Now?</div>
    """,
    unsafe_allow_html=True,
)
st.title("Build Your Portfolio")
st.markdown('<p class="tagline">Pick a county the way you would pick a stock.</p>', unsafe_allow_html=True)

st.header("Rank what matters to you.")
_, middle, note = st.columns([0.9, 2.5, 1.2], gap="small")
with middle:
    sortable_css = f"""
    .sortable-component {{ background: {PANEL}; border-radius: 16px; padding: 16px; }}
    /* The component's own stylesheet has a separate :hover rule that shrinks the padding and margin, which made the
       cards jump when the cursor touched them. The same rules are repeated for :hover so the size never changes. */
    .sortable-item, .sortable-item:hover {{ background: {GREEN}; background-color: {GREEN}; color: {TEXT}; font-weight: 700;
                      font-size: 1.4rem; border-left: 12px solid {GOLD}; border-radius: 12px; padding: 20px 18px;
                      margin: 8px 0; height: auto; cursor: grab; text-align: center; transition: none; }}
    .sortable-item:hover {{ filter: brightness(1.08); }}
    """
    # Streamlit forgets a widget when its page is left, so the order is kept in session_state and
    # used as the starting order when the widget is created again.
    if "factor_order" not in st.session_state:
        st.session_state["initial_items"] = st.session_state.get("saved_order", LABELS)
    order = sort_items(st.session_state["initial_items"], direction="vertical", custom_style=sortable_css,
                       key="factor_order")
    st.session_state["saved_order"] = order

with note:
    st.markdown(
        f"""
        <style>
        .rank-note {{ border-left: 4px solid {GOLD}; background: {PANEL}; border-radius: 10px; padding: .9rem 1rem;
                     margin-top: 16px; font-size: .9rem; line-height: 1.4; text-align: left; }}
        .rank-note b {{ color: {GOLD}; }}
        </style>
        <div class="rank-note"><b>How to rank:</b> drag each card up or down. The card at the top matters most to you; the card at the bottom matters least.</div>
        """,
        unsafe_allow_html=True,
    )

# ---------- the population question: two large buttons, each with a hint ----------------
# The choice is kept in session_state["saved_pref"] under the values "Bigger place" / "Smaller place".
if "saved_pref" not in st.session_state:
    st.session_state["saved_pref"] = "Bigger place"
CHOICES = [("Bigger place", "Bigger town/city", "More city"), ("Smaller place", "Smaller town/city", "More small town")]


def choose(value: str) -> None:
    st.session_state["saved_pref"] = value


st.markdown(
    f"""
    <style>
    .stApp .pref-label {{ text-align: center; font-size: 1.5rem; font-weight: 600; margin: 1.8rem 0 .8rem 0; }}
    .pref-hint {{ text-align: center; opacity: .9; margin-top: .3rem; }}
    .st-key-pref_buttons button {{ border-radius: 999px; min-height: 3.6rem; border: 2px solid {TEXT}; width: 100%; }}
    .st-key-pref_buttons button p {{ font-size: clamp(1rem, 2.4vw, 1.3rem); font-weight: 700; white-space: normal;
                                          overflow: visible; text-overflow: clip; line-height: 1.2; }}
    .st-key-pref_buttons [data-testid="stBaseButton-secondary"] {{ background: transparent; }}
    .st-key-pref_buttons [data-testid="stBaseButton-secondary"] p {{ color: {TEXT}; }}
    .st-key-pref_buttons [data-testid="stBaseButton-secondary"]:hover {{ background: rgba(243,229,171,.18); }}
    .st-key-pref_buttons [data-testid="stBaseButton-primary"] {{ background: {GOLD}; border-color: {GOLD}; }}
    .st-key-pref_buttons [data-testid="stBaseButton-primary"] p {{ color: #16303A; }}
    </style>
    <div class="pref-label">Do you want a bigger or smaller town/city?</div>
    """,
    unsafe_allow_html=True,
)
_, pref_area, _ = st.columns([0.5, 3, 0.5])
with pref_area:
    with st.container(key="pref_buttons"):
        for column, (value, label, hint) in zip(st.columns(2, gap="medium"), CHOICES):
            with column:
                st.button(label, key="pref_" + value, width="stretch", on_click=choose, args=(value,),
                          type="primary" if st.session_state["saved_pref"] == value else "secondary")
                st.markdown(f'<div class="pref-hint">{hint}</div>', unsafe_allow_html=True)
    st.write("")
    st.write("")
    st.page_link("views/portfolio.py", label="See my Livability Portfolio", icon="📈")
how_it_works_link()
