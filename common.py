"""Shared pieces of the website: palette, factor list, data, weights and fit score."""

from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

DATA_FILE = Path(__file__).parent / "data_clean" / "app_counties.csv"

# One place for the colours, so another palette is a one-block change.
BACKGROUND = "#07779C"  # page background: deep teal
TEXT = "#F3E5AB"        # text: vanilla
GREEN = "#228B22"       # main accent: forest green (drag cards, top-pick card, buttons, bars)
GOLD = "#DDA520"        # secondary accent: goldenrod (lines, borders, highlights)
PANEL = "#055570"       # darker teal for panels behind the cards and tables

# direction: which values are better. score_col: the 0-100 score column in the data file.
FACTORS = [
    {"key": "rent", "label": "Rent", "col": "rent", "score": "score_rent", "unit": "dollars per month", "better": "lower"},
    {"key": "salary", "label": "Salary", "col": "salary", "score": "score_salary", "unit": "dollars per year", "better": "higher"},
    {"key": "jobs", "label": "Job Outlook", "col": "unemployment_rate", "score": "score_unemployment", "unit": "unemployment rate, percent", "better": "lower"},
    {"key": "groceries", "label": "Cost of Groceries", "col": "cost_per_meal", "score": "score_groceries", "unit": "dollars per meal", "better": "lower"},
    {"key": "entertainment", "label": "Access to Entertainment", "col": "venues_per_10000", "score": "score_entertainment", "unit": "venues per 10,000 residents", "better": "higher"},
    {"key": "population", "label": "Population", "col": "population", "score": "score_population_bigger", "unit": "people", "better": "visitor's choice"},
]
LABELS = [f["label"] for f in FACTORS]
N_FACTORS = len(FACTORS)  # weights are (N + 1 - rank) / (N * (N + 1) / 2) = (7 - rank) / 21


@st.cache_data
def _read_data(file_signature: tuple) -> pd.DataFrame:
    """Read the data file. The signature (modified time and size) is part of the cache key, so a changed data file is
    read again instead of an old copy being served from memory."""
    return pd.read_csv(DATA_FILE, dtype={"GEOID": str})


def load_data() -> pd.DataFrame:
    info = DATA_FILE.stat()
    return _read_data((info.st_mtime_ns, info.st_size))


def rank_sum_weights(order: list[str]) -> pd.DataFrame:
    """order: factor labels, most important first. Weight = (7 - rank) / 21."""
    total = N_FACTORS * (N_FACTORS + 1) // 2
    rows = [{"Rank": r, "Factor": label, "Points": N_FACTORS + 1 - r, "Weight": (N_FACTORS + 1 - r) / total}
            for r, label in enumerate(order, start=1)]
    return pd.DataFrame(rows)


def score_columns(population_pref: str) -> dict[str, str]:
    """Factor label -> score column. Population depends on the visitor's choice."""
    cols = {f["label"]: f["score"] for f in FACTORS}
    cols["Population"] = "score_population_bigger" if population_pref == "Bigger place" else "score_population_smaller"
    return cols


def fit_scores(data: pd.DataFrame, weights: pd.DataFrame, population_pref: str) -> pd.Series:
    """Fit score = sum of weight x score over the six factors, 0 to 100."""
    cols = score_columns(population_pref)
    total = pd.Series(0.0, index=data.index)
    for row in weights.itertuples():
        total += row.Weight * data[cols[row.Factor]]
    return total


def style() -> None:
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');
        html, body, .stApp, [data-testid="stMarkdownContainer"], label, button, input {{ font-family: 'IBM Plex Sans', sans-serif; }}
        h1, h2, h3, h4 {{ font-family: 'IBM Plex Sans', sans-serif; color: {TEXT}; letter-spacing: -0.01em; }}
        h1 {{ border-bottom: 4px solid {GOLD}; padding-bottom: .25rem; display: inline-block; }}
        .pick {{ border: 2px solid {GOLD}; border-left: 10px solid {GOLD}; border-radius: 10px;
                 padding: 1rem 1.2rem; background: {GREEN}; color: {TEXT}; }}
        .pick .sym {{ font-family: 'IBM Plex Mono', monospace; font-size: 2.1rem; font-weight: 700; color: {TEXT}; }}
        .pick .fit {{ font-size: 1.5rem; font-weight: 700; color: {TEXT}; float: right;
                      border-bottom: 3px solid {GOLD}; }}
        .pick .sub {{ color: {TEXT}; }}
        .pick .label {{ font-size: .85rem; letter-spacing: .08em; text-transform: uppercase; opacity: .9; }}
        .tagline {{ color: {TEXT}; opacity: .9; font-size: 1.05rem; margin-top: -.4rem; }}
        [data-testid="stSliderThumbValue"] {{ color: {TEXT}; font-weight: 700; }}
        div[data-baseweb="slider"] [role="slider"] {{ background-color: {GOLD}; border-color: {GOLD}; }}
        /* rating badges */
        .badge {{ display: inline-block; padding: .1rem .6rem; border-radius: 999px; font-size: .8rem; font-weight: 700;
                  letter-spacing: .04em; text-transform: uppercase; border: 1.5px solid {GOLD}; margin-left: .5rem;
                  vertical-align: middle; }}
        .badge.strong-buy {{ background: {GOLD}; color: #16303A; }}
        .badge.buy {{ background: {PANEL}; color: {TEXT}; }}
        .badge.hold {{ background: transparent; color: {TEXT}; border-color: {TEXT}; }}
        .badge.underperform, .badge.sell {{ background: transparent; color: {TEXT}; border-style: dashed; opacity: .85; }}
        /* ticker tape */
        .tape {{ overflow: hidden; white-space: nowrap; background: {PANEL}; border-top: 2px solid {GOLD};
                 border-bottom: 2px solid {GOLD}; border-radius: 4px; margin: 0 0 1rem 0; }}
        .tape-track {{ display: inline-block; padding: .35rem 0; animation: tape-scroll 90s linear infinite;
                       font-family: 'IBM Plex Mono', monospace; font-size: .95rem; }}
        .tape:hover .tape-track {{ animation-play-state: paused; }}
        .tape .tick {{ margin: 0 1.6rem; color: {TEXT}; }}
        .tape .tick b {{ color: {GOLD}; }}
        .tape .up {{ color: #7CD67C; }}
        @keyframes tape-scroll {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-50%); }} }}
        @media (prefers-reduced-motion: reduce) {{ .tape-track {{ animation: none; }} }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def center_page() -> None:
    """Center the title, headings, tagline, radio and buttons of the page that calls it."""
    st.markdown(
        f"""
        <style>
        .stApp h1 {{ display: table; margin: 0 auto; text-align: center; }}
        .stApp h2, .stApp h3 {{ text-align: center; }}
        .tagline {{ text-align: center; }}
        .stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stCaptionContainer"] {{ text-align: center; }}
        [data-testid="stSelectbox"] [data-testid="stWidgetLabel"] {{ justify-content: center; }}
        .pick.center {{ text-align: center; border-left: 2px solid {GOLD}; }}
        .pick.center .fit {{ float: none; display: inline-block; margin-top: .6rem; }}
        [data-testid="stPageLink-NavLink"] {{ background: {GOLD}; border: 2px solid {TEXT}; border-radius: 14px;
                                            padding: .9rem 2.6rem; justify-content: center; width: 440px; max-width: calc(100vw - 4rem); box-sizing: border-box;
                                            box-shadow: 0 4px 14px rgba(0,0,0,.25); }}
        [data-testid="stPageLink-NavLink"] p, [data-testid="stPageLink-NavLink"] span {{ color: #16303A; font-size: 1.4rem;
                                            font-weight: 700; }}
        [data-testid="stPageLink-NavLink"]:hover {{ background: {GREEN}; }}
        [data-testid="stPageLink-NavLink"]:hover p, [data-testid="stPageLink-NavLink"]:hover span {{ color: {TEXT}; }}
        .st-key-how_link [data-testid="stPageLink-NavLink"] {{ padding: .4rem 1.4rem; border-width: 1px; border-radius: 10px; width: auto;
                                    box-shadow: none; }}
        .st-key-how_link [data-testid="stPageLink-NavLink"] p, .st-key-how_link [data-testid="stPageLink-NavLink"] span {{
                                    font-size: 1rem; font-weight: 600; }}
        [data-testid="stElementContainer"]:has([data-testid="stRadio"]),
        [data-testid="stElementContainer"]:has([data-testid="stPageLink"]),
        [data-testid="stElementContainer"]:has([data-testid="stDownloadButton"]) {{ display: flex; justify-content: center; width: 100% !important; }}
        [data-testid="stRadio"] [data-testid="stWidgetLabel"] {{ justify-content: center; }}
        .pick.big {{ max-width: 860px; margin: .5rem auto 2rem auto; padding: 2rem 2rem 1.8rem 2rem;
                     text-align: center; border-left: 2px solid {GOLD}; }}
        .pick.big .label {{ font-size: 1rem; }}
        .pick.big .sym {{ font-size: 4rem; line-height: 1.15; }}
        .pick.big .badge {{ font-size: 1rem; padding: .2rem .9rem; margin-left: 1rem; }}
        .pick.big .county {{ font-size: 1.7rem; font-weight: 600; margin-top: .2rem; }}
        .pick.big .fit {{ float: none; display: inline-block; font-size: 2.2rem; margin-top: 1rem; padding: 0 .4rem; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


SOURCE_LINE = ("Source: U.S. Census Bureau (ACS 2020-2024, SAIPE 2024), Bureau of Labor Statistics (LAUS 2025, QCEW 2025), "
               "Feeding America (Map the Meal Gap 2026, 2024 data); files downloaded 2026-12-08 to 2026-12-12; "
               "scores and fit scores computed by this site.")


def how_it_works_link() -> None:
    """A small centered button at the bottom of a page that opens the How this works page."""
    st.write("")
    st.write("")
    with st.container(key="how_link"):
        st.page_link("views/how_it_works.py", label="How this works", icon="📘")


def current_answers() -> tuple[list[str], str]:
    """The visitor's factor order and population choice (the starting order if they have not answered yet)."""
    return st.session_state.get("saved_order", LABELS), st.session_state.get("saved_pref", "Bigger place")


RATINGS = [  # (lowest percentile that earns it, label); percentile = percent of counties with a lower fit score
    (95, "Strong Buy"), (80, "Buy"), (20, "Hold"), (5, "Underperform"), (0, "Sell"),
]


def rating_for(percentile: float) -> str:
    for floor, label in RATINGS:
        if percentile >= floor:
            return label
    return RATINGS[-1][1]


def rank_counties(data: pd.DataFrame, weights: pd.DataFrame, population_pref: str) -> pd.DataFrame:
    """Add fit (0-100), rank (1 = best, ties share a rank), fit_percentile and rating; sort best first."""
    ranked = data.assign(fit=fit_scores(data, weights, population_pref))
    ranked["rank"] = ranked["fit"].rank(method="min", ascending=False).astype(int)
    ordered = np.sort(ranked["fit"].to_numpy())
    ranked["fit_percentile"] = np.searchsorted(ordered, ranked["fit"].to_numpy(), side="left") / len(ranked) * 100
    ranked["rating"] = ranked["fit_percentile"].map(rating_for)
    return ranked.sort_values(["rank", "ticker"]).reset_index(drop=True)


def badge(rating: str) -> str:
    """HTML pill for a rating."""
    css = rating.lower().replace(" ", "-")
    return f'<span class="badge {css}">{rating}</span>'


def ticker_tape(ranked: pd.DataFrame, count: int = 30) -> str:
    """HTML for a scrolling ticker tape: the best counties, their fit score, and the gap to the median county."""
    median = float(ranked["fit"].median())
    items = []
    for r in ranked.head(count).itertuples():
        gap = r.fit - median
        items.append(f'<span class="tick"><b>{r.ticker}</b> {r.fit:.1f} '
                     f'<span class="up">&#9650; +{gap:.1f}</span></span>')
    row = "".join(items)
    return f'<div class="tape" aria-label="Best-fit counties ticker tape"><div class="tape-track">{row}{row}</div></div>'


