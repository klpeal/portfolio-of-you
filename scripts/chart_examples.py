"""Save the website's charts as pictures, with the numbers each one drew, for the default answers
(factors in the starting order, bigger place) and the first two counties of that ranking.
Pictures and data files go to output/charts/ with the same name. Needs plotly and kaleido."""

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd  # noqa: E402

from charts import compare_factor_scores, factor_distribution, fit_contributions, fit_map, rent_vs_salary, top_fit_scores  # noqa: E402
from common import LABELS, load_data, rank_counties, rank_sum_weights  # noqa: E402

OUT = ROOT / "output" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

weights = rank_sum_weights(LABELS)
ranked = rank_counties(load_data(), weights, "Bigger place")
n = len(ranked)

charts = {
    "site_factor_distribution": (factor_distribution(weights), ["percent_of_fit_score"]),
    "site_top10_fit_scores": (top_fit_scores(ranked), ["fit_score_0_100"]),
    "site_top10_fit_contributions": (fit_contributions(ranked, weights, "Bigger place"), ["points_of_fit_score"]),
    "site_rent_vs_salary": (rent_vs_salary(ranked), ["salary_dollars_per_year", "rent_dollars_per_month"]),
    "site_fit_map": (fit_map(ranked), ["fit_score_0_100", "latitude", "longitude"]),
    "site_compare_factor_scores": (compare_factor_scores(ranked.iloc[0], ranked.iloc[1], "Bigger place"),
                                   ["factor_score_0_100"]),
}
for name, (result, value_columns) in charts.items():
    marks: pd.DataFrame = result["marks"]
    marks.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8")
    result["fig"].write_image(str(OUT / f"{name}.png"), width=1000, height=result["fig"].layout.height, scale=2)
    print(f"{name}: marks {len(marks):,} | axes {result['x_axis']} and {result['y_axis']}")
    for column in value_columns:
        print(f"    {column}: smallest {marks[column].min():,.2f} | largest {marks[column].max():,.2f}")
print(f"ranked counties {n:,}; top two: {ranked.iloc[0]['ticker']}, {ranked.iloc[1]['ticker']}")
