"""Build data_clean/app_counties.csv, the one file the website reads.

Step 1: venues_per_10000 = venues_total / population_clean * 10000, for every row first.
        A blank venue count stays blank; a real zero stays zero.
Step 2: ticker = letters of the county name (without the generic word County, Parish,
        Borough ...) plus the state code, e.g. BENT.AR. Starts at 4 letters and grows only
        as far as needed to make it unique within the state. Built on all 3,222 rows so a
        county's ticker does not depend on which counties are kept.
Step 3 (filter): keep counties with a value for all six factors.
Step 4: for every factor a score from 0 to 100 = percent of the kept counties whose
        value is worse than the county's value (rank 1 = best). For "lower is better"
        factors this is the percent of counties with a HIGHER value; for "higher is
        better" factors it is the percent with a LOWER value (the course percentile).
        Population gets both directions (bigger or smaller place).
Step 5 (join): latitude and longitude of each county's center point from the Census 2025
        Gazetteer (INTPTLAT, INTPTLONG), left join onto the kept counties by GEOID (text), for the map.
The county table and raw files are only read.
Control total: population_clean.
"""

import io
import pathlib
import re
import zipfile

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "data_clean" / "county_table.csv"
GAZ = ROOT / "data_raw" / "2025_Gaz_counties_national_2026-12-08.zip"
OUT = ROOT / "data_clean" / "app_counties.csv"

# source column -> name in the site file
FACTORS = {
    "med_rent_clean": "rent",
    "med_income_clean": "salary",
    "Round_Rate": "unemployment_rate",
    "Cost Per Meal": "cost_per_meal",
    "venues_per_10000": "venues_per_10000",
    "population_clean": "population",
}
GENERIC = [" City and Borough", " Census Area", " Municipality", " Municipio", " Borough", " County", " Parish"]


def report(label, frame, pop="population_clean"):
    total = pd.to_numeric(frame[pop], errors="coerce").sum()
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {pop} total {int(total):,}")


def base_name(name):
    for word in GENERIC:
        if name.endswith(word):
            name = name[: -len(word)]
            break
    return re.sub(r"[^A-Z]", "", name.upper())


def make_tickers(frame):
    base = frame["NAME"].map(base_name)
    length = pd.Series(4, index=frame.index)
    for _ in range(40):
        current = pd.Series([b[:n] for b, n in zip(base, length)], index=frame.index) + "." + frame["USPS"]
        clash = current.duplicated(keep=False)
        if not clash.any():
            return current
        # lengthen only the names that clash and still have letters left
        grow = clash & (length < base.str.len())
        if not grow.any():
            raise SystemExit("clashing names with no letters left: " + str(frame.loc[clash, ["NAME", "USPS"]].head()))
        length[grow] += 1
    raise SystemExit("tickers did not become unique")


def score_below(values):
    """Percent of values strictly below each value (higher is better)."""
    ordered = np.sort(values.to_numpy())
    return pd.Series(np.searchsorted(ordered, values.to_numpy(), side="left") / len(ordered) * 100, index=values.index)


def score_above(values):
    """Percent of values strictly above each value (lower is better)."""
    ordered = np.sort(values.to_numpy())
    return pd.Series((len(ordered) - np.searchsorted(ordered, values.to_numpy(), side="right")) / len(ordered) * 100, index=values.index)


def main():
    table = pd.read_csv(SRC, dtype=str, keep_default_na=False)
    report("county table", table)

    # step 1: the rate is computed for every row first
    population = pd.to_numeric(table["population_clean"])
    venues = pd.to_numeric(table["venues_total"], errors="coerce")
    table["venues_per_10000"] = venues / population * 10000
    rate = table["venues_per_10000"]
    print(f"step 1: venues_per_10000 computed in {int(rate.notna().sum()):,} rows | blank (no venue count) {int(rate.isna().sum()):,}"
          f" | zeros {int((rate == 0).sum())} | population blank {int(population.isna().sum())}")
    report("after step 1", table)

    # step 2: tickers on all rows
    table["ticker"] = make_tickers(table)
    lengths = table["ticker"].str.split(".").str[0].str.len().value_counts().sort_index().to_dict()
    print(f"step 2: tickers {table['ticker'].nunique():,} distinct of {len(table):,} rows | unique {table['ticker'].is_unique}"
          f" | letters before the dot: {lengths}")
    report("after step 2", table)

    # step 3: filter to counties with all six factors
    for source in FACTORS:
        table[source] = pd.to_numeric(table[source], errors="coerce")
    blank = table[list(FACTORS)].isna()
    complete = ~blank.any(axis=1)
    print("step 3: blank by factor among all rows:", {FACTORS[c]: int(blank[c].sum()) for c in FACTORS})
    print(f"step 3: rows before {len(table):,} | rows after {int(complete.sum()):,} | removed {int((~complete).sum()):,}"
          f" (Puerto Rico {int(((~complete) & (table['USPS'] == 'PR')).sum())}, other {int(((~complete) & (table['USPS'] != 'PR')).sum())})")
    left_out = table[~complete & (table["USPS"] != "PR")]
    only = blank.loc[left_out.index, list(FACTORS)]
    print("step 3: left out, not Puerto Rico, by blank factor (each county counted under every blank it has):",
          {FACTORS[c]: int(only[c].sum()) for c in FACTORS},
          "| counties with 2 or more blanks:", int((only.sum(axis=1) >= 2).sum()))
    print("step 3: examples left out (not PR):", [f"{r.GEOID} {r.NAME}, {r.USPS}" for r in left_out.head(3).itertuples()])
    kept = table[complete].copy()
    report("after step 3", kept)

    # step 4: scores over the kept counties
    n = len(kept)
    kept["score_rent"] = score_above(kept["med_rent_clean"])
    kept["score_salary"] = score_below(kept["med_income_clean"])
    kept["score_unemployment"] = score_above(kept["Round_Rate"])
    kept["score_groceries"] = score_above(kept["Cost Per Meal"])
    kept["score_entertainment"] = score_below(kept["venues_per_10000"])
    kept["score_population_bigger"] = score_below(kept["population_clean"])
    kept["score_population_smaller"] = score_above(kept["population_clean"])
    scores = [c for c in kept.columns if c.startswith("score_")]
    print(f"step 4: {len(scores)} score columns added, each over n = {n:,} counties | min/max:",
          {c: (round(kept[c].min(), 2), round(kept[c].max(), 2)) for c in scores})

    # step 5: join the county center points from the gazetteer (left join onto the kept counties)
    archive = zipfile.ZipFile(io.BytesIO(GAZ.read_bytes()))
    gaz = pd.read_csv(io.BytesIO(archive.read(archive.namelist()[0])), sep="|", dtype=str, keep_default_na=False,
                      encoding="utf-8-sig")
    gaz.columns = [name.strip() for name in gaz.columns]
    points = gaz[["GEOID", "INTPTLAT", "INTPTLONG"]].rename(columns={"INTPTLAT": "latitude", "INTPTLONG": "longitude"})
    points[["latitude", "longitude"]] = points[["latitude", "longitude"]].apply(lambda c: pd.to_numeric(c.str.strip()))
    assert kept["GEOID"].is_unique and points["GEOID"].is_unique
    before = len(kept)
    kept = kept.merge(points, on="GEOID", how="left", validate="one_to_one", indicator=True)
    matched = kept["_merge"] == "both"
    only_gaz = points[~points["GEOID"].isin(kept["GEOID"])]
    print(f"step 5: key GEOID (text) on both sides, unique on both | rows in: kept {before:,}, gazetteer {len(points):,}"
          f" | rows out {len(kept):,} | matched {int(matched.sum()):,} | unmatched kept {int((~matched).sum())}"
          f" | unmatched gazetteer {len(only_gaz):,} (the counties left out in step 3), e.g. {list(only_gaz['GEOID'].head(3))}")
    kept = kept.drop(columns="_merge")
    report("after step 5", kept)

    out = kept[["GEOID", "ticker", "NAME", "USPS", "Census Region", "latitude", "longitude"] + list(FACTORS)
               + ["venues_total"] + scores].rename(columns=FACTORS)
    out["population"] = out["population"].astype(int)
    out["venues_total"] = out["venues_total"].astype(int)
    out[scores] = out[scores].round(4)
    out["venues_per_10000"] = out["venues_per_10000"].round(6)
    OUT.parent.mkdir(exist_ok=True)
    out.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = pd.read_csv(OUT, dtype={"GEOID": str})
    print(f"saved file: rows {len(saved):,} | columns {len(saved.columns)} | population total {int(saved['population'].sum()):,}")
    print("GEOID unique", saved["GEOID"].is_unique, "| length 5", bool((saved["GEOID"].str.len() == 5).all()),
          "| begin with 0", int(saved["GEOID"].str.startswith("0").sum()), "| ticker unique", saved["ticker"].is_unique,
          "| blanks in file", int(saved.isna().sum().sum()))
    print("states and DC in file:", saved["USPS"].nunique())
    cols = ["rent", "salary", "unemployment_rate", "cost_per_meal", "venues_per_10000", "population"]
    print(saved[cols].agg(["count", "min", "median", "mean", "max"]).T.round(3).to_string())
    for col, weight in (("venues_per_10000", "population"),):
        print(f"{col}: unweighted mean {saved[col].mean():.4f} | mean weighted by {weight} "
              f"{np.average(saved[col], weights=saved[weight]):.4f} | n {len(saved):,} | blank left out 0")
    rate_pairs = table.loc[complete]
    labor = pd.to_numeric(rate_pairs["Labor Force"], errors="coerce")
    print(f"unemployment_rate: unweighted mean {saved['unemployment_rate'].mean():.4f} | mean weighted by Labor Force "
          f"{np.average(rate_pairs['Round_Rate'], weights=labor):.4f} | n {len(saved):,}")
    print("top 5 venues_per_10000:", [f"{r.ticker} {r.NAME} pop {r.population:,} venues {r.venues_total} rate {r.venues_per_10000:.1f}"
                                   for r in saved.nlargest(5, "venues_per_10000").itertuples()])
    print("counties under 1,000 residents:", int((saved["population"] < 1000).sum()),
          "| under 5,000:", int((saved["population"] < 5000).sum()),
          "| of the top 50 by venues_per_10000, under 5,000 residents:", int((saved.nlargest(50, "venues_per_10000")["population"] < 5000).sum()))
    print("benton:", saved[saved["GEOID"] == "05007"].T.to_string(header=False))


if __name__ == "__main__":
    main()
