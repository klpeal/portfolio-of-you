"""The website's charts. Each function returns the figure, the table of numbers drawn (one row per mark),
the axis start and end, and the caption. Plotly draws the chart in the browser; scripts/chart_examples.py
saves the same charts as pictures."""

import math

import pandas as pd
import plotly.graph_objects as go

from common import BACKGROUND, GOLD, GREEN, PANEL, SOURCE_LINE, TEXT

FACTOR_COLORS = {
    "Rent": "#F3E5AB", "Salary": "#DDA520", "Job Outlook": "#228B22",
    "Cost of Groceries": "#E4572E", "Access to Entertainment": "#A8DADC", "Population": "#B388EB",
}
# Percent text on each slice: dark on the light slices, white on the green and the red-orange, for contrast.
SLICE_TEXT = {"Rent": "#16303A", "Salary": "#16303A", "Job Outlook": "#FFFFFF",
              "Cost of Groceries": "#FFFFFF", "Access to Entertainment": "#16303A", "Population": "#16303A"}
GRID = "rgba(243,229,171,0.22)"


def _style(fig: go.Figure, title: str, height: int) -> go.Figure:
    fig.update_layout(
        title={"text": title, "x": 0.5, "xanchor": "center", "font": {"size": 18, "color": TEXT}},
        paper_bgcolor=BACKGROUND, plot_bgcolor=PANEL, height=height,
        font={"color": TEXT, "size": 13}, margin={"l": 10, "r": 20, "t": 60, "b": 50},
        legend={"font": {"color": TEXT}},
    )
    fig.update_xaxes(gridcolor=GRID, zerolinecolor=GRID, linecolor=GRID, automargin=True)
    fig.update_yaxes(gridcolor=GRID, zerolinecolor=GRID, linecolor=GRID, automargin=True)
    return fig


def top_fit_scores(ranked: pd.DataFrame, top_n: int = 10) -> dict:
    n = len(ranked)
    top = ranked.head(top_n)
    marks = pd.DataFrame({"rank": top["rank"], "ticker": top["ticker"], "county": top["NAME"], "state": top["USPS"],
                          "fit_score_0_100": top["fit"].round(2)})
    fig = go.Figure(go.Bar(
        x=marks["fit_score_0_100"], y=marks["ticker"], orientation="h",
        marker={"color": GREEN, "line": {"color": GOLD, "width": 1.5}},
        customdata=marks[["county", "state"]], text=marks["fit_score_0_100"].map("{:.1f}".format), textposition="outside",
        hovertemplate="%{y}: %{customdata[0]}, %{customdata[1]}<br>Fit score %{x:.1f}<extra></extra>", cliponaxis=False))
    fig.update_xaxes(range=[0, 100], title="Fit score (0-100)")
    fig.update_yaxes(autorange="reversed", title="County ticker")
    _style(fig, f"The {top_n} best-fit counties for your answers", 430)
    caption = (f"{len(marks)} bars: the {top_n} highest fit scores among {n:,} ranked counties (every county had a value "
               f"on all six factors, none left off). The value axis starts at 0 and ends at 100. " + SOURCE_LINE)
    return {"fig": fig, "marks": marks, "x_axis": (0, 100), "y_axis": "county tickers", "caption": caption}


def fit_contributions(ranked: pd.DataFrame, weights: pd.DataFrame, population_pref: str, top_n: int = 10) -> dict:
    from common import score_columns
    cols = score_columns(population_pref)
    top = ranked.head(top_n)
    rows = []
    for county in top.itertuples():
        for w in weights.itertuples():
            rows.append({"ticker": county.ticker, "factor": w.Factor,
                         "weight": round(w.Weight, 6),
                         "factor_score_0_100": round(float(getattr(county, cols[w.Factor])), 2),
                         "points_of_fit_score": round(w.Weight * float(getattr(county, cols[w.Factor])), 2)})
    marks = pd.DataFrame(rows)
    fig = go.Figure()
    for w in weights.itertuples():
        part = marks[marks["factor"] == w.Factor]
        fig.add_trace(go.Bar(
            x=part["points_of_fit_score"], y=part["ticker"], orientation="h", name=f"{w.Rank}. {w.Factor}",
            marker={"color": FACTOR_COLORS[w.Factor], "line": {"color": PANEL, "width": 1}},
            hovertemplate="%{y}<br>" + w.Factor + ": %{x:.1f} points<extra></extra>"))
    fig.update_layout(barmode="stack", legend={"title": {"text": "Factor (most important first)"}})
    fig.update_xaxes(range=[0, 100], title="Points of fit score (0-100); the bar total is the fit score")
    fig.update_yaxes(autorange="reversed", categoryorder="array", categoryarray=list(top["ticker"]), title="County ticker")
    _style(fig, "What each factor adds to the best-fit counties' scores", 470)
    caption = (f"{len(marks)} bar segments: 6 factors for each of the {top_n} best-fit counties. Each segment is the "
               f"factor's weight times the county's score on it, so the segments of a bar add up to its fit score. "
               f"Color shows the factor. The value axis starts at 0 and ends at 100. " + SOURCE_LINE)
    return {"fig": fig, "marks": marks, "x_axis": (0, 100), "y_axis": "county tickers", "caption": caption}


def rent_vs_salary(ranked: pd.DataFrame, top_n: int = 25) -> dict:
    n = len(ranked)
    marks = pd.DataFrame({"ticker": ranked["ticker"], "county": ranked["NAME"], "state": ranked["USPS"],
                          "salary_dollars_per_year": ranked["salary"], "rent_dollars_per_month": ranked["rent"],
                          "rank": ranked["rank"]})
    marks["group"] = marks["rank"].map(lambda r: f"Your top {top_n}" if r <= top_n else "Other counties")
    x0 = int(math.floor(marks["salary_dollars_per_year"].min() / 10000) * 10000)
    x1 = int(math.ceil(marks["salary_dollars_per_year"].max() / 10000) * 10000)
    y1 = int(math.ceil(marks["rent_dollars_per_month"].max() / 500) * 500)
    fig = go.Figure()
    for group, color, size, opacity in (("Other counties", TEXT, 5, 0.35), (f"Your top {top_n}", GOLD, 9, 1.0)):
        part = marks[marks["group"] == group]
        fig.add_trace(go.Scattergl(
            x=part["salary_dollars_per_year"], y=part["rent_dollars_per_month"], mode="markers", name=group,
            marker={"color": color, "size": size, "opacity": opacity},
            customdata=part[["ticker", "county", "state"]],
            hovertemplate="%{customdata[0]}: %{customdata[1]}, %{customdata[2]}<br>Salary $%{x:,.0f} a year"
                          "<br>Rent $%{y:,.0f} a month<extra></extra>"))
    fig.update_xaxes(range=[x0, x1], title="Median household income (dollars per year)")
    fig.update_yaxes(range=[0, y1], title="Median gross rent (dollars per month)")
    _style(fig, "Pay against rent: where your top counties sit", 470)
    caption = (f"{len(marks):,} dots, one per ranked county ({n:,} of {n:,} had a value; none left off). Gold dots are your "
               f"top {top_n}. Horizontal axis runs from {x0:,} to {x1:,}; vertical axis from 0 to {y1:,}. Lower right is "
               f"high pay with low rent. " + SOURCE_LINE)
    return {"fig": fig, "marks": marks, "x_axis": (x0, x1), "y_axis": (0, y1), "caption": caption}


def compare_factor_scores(a: pd.Series, b: pd.Series, population_pref: str) -> dict:
    from common import FACTORS, score_columns
    cols = score_columns(population_pref)
    rows = []
    for county in (a, b):
        for f in FACTORS:
            rows.append({"ticker": county["ticker"], "factor": f["label"],
                         "factor_score_0_100": round(float(county[cols[f["label"]]]), 2)})
    marks = pd.DataFrame(rows)
    fig = go.Figure()
    for county, color in ((a, GREEN), (b, GOLD)):
        part = marks[marks["ticker"] == county["ticker"]]
        fig.add_trace(go.Bar(
            x=part["factor_score_0_100"], y=part["factor"], orientation="h", name=county["ticker"],
            marker={"color": color, "line": {"color": TEXT, "width": 1 if color == GREEN else 0}},
            text=part["factor_score_0_100"].map("{:.1f}".format), textposition="outside", cliponaxis=False,
            hovertemplate="%{y}: %{x:.1f}<extra>" + county["ticker"] + "</extra>"))
    fig.update_layout(barmode="group", legend={"title": {"text": "County"}})
    fig.update_xaxes(range=[0, 110], title="Factor score (0-100); higher is better for you")
    fig.update_yaxes(autorange="reversed", title="Factor")
    _style(fig, f"{a['ticker']} against {b['ticker']}, factor by factor", 520)
    caption = (f"{len(marks)} bars: 6 factor scores for each of 2 counties (all had a value). The value axis starts at 0 "
               f"and ends at 110 so labels fit; scores reach at most 100. Color shows the county. " + SOURCE_LINE)
    return {"fig": fig, "marks": marks, "x_axis": (0, 110), "y_axis": "six factors", "caption": caption}


def fit_map(ranked: pd.DataFrame, top_n: int = 25) -> dict:
    """A map of the United States: one dot per ranked county, colored by fit score; the top counties ringed in gold."""
    n = len(ranked)
    marks = pd.DataFrame({"ticker": ranked["ticker"], "county": ranked["NAME"], "state": ranked["USPS"],
                          "latitude": ranked["latitude"], "longitude": ranked["longitude"],
                          "fit_score_0_100": ranked["fit"].round(2), "rank": ranked["rank"]})
    top = marks[marks["rank"] <= top_n]
    fig = go.Figure()
    fig.add_trace(go.Scattergeo(
        lon=marks["longitude"], lat=marks["latitude"], mode="markers", name="All counties",
        marker={"size": 5, "color": marks["fit_score_0_100"], "cmin": 0, "cmax": 100, "opacity": 0.9,
                "colorscale": [[0, "#033B4C"], [0.5, "#F3E5AB"], [1, "#DDA520"]],
                "colorbar": {"title": {"text": "Fit score (0-100)", "font": {"color": TEXT}},
                             "tickfont": {"color": TEXT}, "len": 0.7}},
        customdata=marks[["ticker", "county", "state", "rank"]],
        hovertemplate="%{customdata[0]}: %{customdata[1]}, %{customdata[2]}<br>Rank %{customdata[3]}"
                      "<br>Fit score %{marker.color:.1f}<extra></extra>"))
    fig.add_trace(go.Scattergeo(
        lon=top["longitude"], lat=top["latitude"], mode="markers", name=f"Your top {top_n}",
        marker={"size": 13, "color": "rgba(0,0,0,0)", "line": {"color": GREEN, "width": 3}},
        customdata=top[["ticker", "county", "state", "rank"]],
        hovertemplate="%{customdata[0]}: %{customdata[1]}, %{customdata[2]}<br>Rank %{customdata[3]}<extra></extra>"))
    fig.update_geos(scope="usa", projection_type="albers usa", bgcolor=BACKGROUND, landcolor=PANEL,
                    showlakes=False, showsubunits=True, subunitcolor=GRID, subunitwidth=0.6, showcountries=False,
                    framecolor=GRID)
    _style(fig, "Where the best fits are", 560)
    fig.update_layout(margin={"l": 10, "r": 10, "t": 60, "b": 20},
                      legend={"orientation": "h", "y": -0.02, "font": {"color": TEXT}})
    caption = (f"{len(marks):,} dots, one per ranked county ({n:,} of {n:,} had a value; none left off), placed at the "
               f"county's center point and colored by fit score from 0 (dark) to 100 (gold). Green rings mark your top "
               f"{top_n}; the rings repeat the same counties and add no marks. The map covers the 50 states and DC. "
               + SOURCE_LINE + " County center points: U.S. Census Bureau 2025 Gazetteer, downloaded 2026-12-08.")
    return {"fig": fig, "marks": marks, "x_axis": "longitude (map)", "y_axis": "latitude (map)", "caption": caption}


def factor_distribution(weights: pd.DataFrame) -> dict:
    """A pie chart: one slice per factor, sized by the weight the visitor's ranking gave it (percent of the fit score)."""
    marks = pd.DataFrame({"rank": weights["Rank"], "factor": weights["Factor"],
                          "points_out_of_21": weights["Points"],
                          "percent_of_fit_score": (weights["Weight"] * 100).round(2)})
    labels = [f"{r}. {f}" for r, f in zip(marks["rank"], marks["factor"])]
    fig = go.Figure(go.Pie(
        labels=labels, values=marks["percent_of_fit_score"], sort=False, direction="clockwise", rotation=0,
        marker={"colors": [FACTOR_COLORS[f] for f in marks["factor"]], "line": {"color": BACKGROUND, "width": 3}},
        texttemplate="%{value:.1f}%", textposition="inside", insidetextorientation="horizontal",
        textfont={"color": [SLICE_TEXT[f] for f in marks["factor"]], "size": 20, "family": "IBM Plex Sans, sans-serif"},
        hovertemplate="%{label}<br>%{value:.1f}% of the fit score<extra></extra>"))
    fig.update_layout(legend={"title": {"text": "Factor (most important first)"}}, showlegend=True)
    _style(fig, "Factor Distribution", 560)
    fig.update_layout(margin={"l": 40, "r": 40, "t": 90, "b": 30}, title_font_size=32)
    caption = (f"{len(marks)} slices, one per factor. Each slice is the weight your ranking gave the factor, as a percent of "
               f"the fit score: (7 - rank) / 21, so the slices add up to 100%. Color shows the factor. A pie chart has no "
               f"value axis. Source: your ranking on the Build Your Portfolio page, converted to rank-sum weights by this site.")
    return {"fig": fig, "marks": marks, "x_axis": "none (pie chart)", "y_axis": "none (pie chart)", "caption": caption}
