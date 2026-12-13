"""Bar chart of the ten USPS areas (50 states + DC) with the highest state median
rent, where the state value is the median of its counties' med_rent_clean.

Reads data_clean/county_table.csv. Counties with a blank med_rent_clean are left
out of the state's median (a blank is never zero). Writes
output/charts/top10_rent.png and output/charts/top10_rent.csv (one row per bar).
"""
import csv
import statistics
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SRC = "data_clean/county_table.csv"
PNG = "output/charts/top10_rent.png"
OUT = "output/charts/top10_rent.csv"

with open(SRC, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

counties = defaultdict(int)
values = defaultdict(list)
for r in rows:
    counties[r["USPS"]] += 1
    v = r["med_rent_clean"].strip()
    if v != "":
        values[r["USPS"]].append(float(v))

# One value per area; PR is a territory, not a state, so it is not ranked.
state_median = {k: statistics.median(v) for k, v in values.items() if k != "PR"}
top = sorted(state_median.items(), key=lambda kv: kv[1], reverse=True)[:10]

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["rank", "USPS", "median_of_county_med_rent_clean",
                "counties_in_table", "counties_with_value"])
    for i, (k, m) in enumerate(top, 1):
        w.writerow([i, k, m, counties[k], len(values[k])])

labels = [k for k, _ in top]
heights = [m for _, m in top]
n_rows = sum(counties[k] for k in labels)
n_val = sum(len(values[k]) for k in labels)

fig, ax = plt.subplots(figsize=(9, 6))
bars = ax.bar(labels, heights, color="#2a6f97")
ax.set_ylim(0, max(heights) * 1.1)
ax.bar_label(bars, labels=[f"{h:,.0f}" for h in heights], padding=3)
ax.set_title("Ten highest state median rents (median of county median gross rents)")
ax.set_xlabel("State (USPS code)")
ax.set_ylabel("Median monthly gross rent (US dollars)")
fig.text(
    0.5, 0.01,
    "Source: Census Bureau ACS 5-year 2024, table B25064, pulled 2026-12-08, via data_clean/county_table.csv. "
    f"State value = median of its counties' medians; {n_val} of {n_rows} counties in these 10 areas had a value.",
    ha="center", va="bottom", fontsize=7.5, wrap=True)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(PNG, dpi=150)

print("bars", len(top), "min", min(heights), labels[heights.index(min(heights))],
      "max", max(heights), labels[heights.index(max(heights))], "ylim", ax.get_ylim(),
      "xlabels", labels, "counties", n_val, n_rows)
