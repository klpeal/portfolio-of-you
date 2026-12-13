"""Rebuild the cleaned ACS total population (B01003) county file from the raw file.

Step 1 (filter): keep county rows only (GEO_ID begins 0500000US).
Step 2: add population_clean, B01003_E001 with any negative code left blank.
Step 3: add moe_clean, B01003_M001 with the code -555555555 left blank.
The raw file is only read. The original columns are not changed.
Control total: B01003_E001, adding the values that are not codes.
"""

import io
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data_raw" / "acsdt5y2024-b01003_2026-12-12.dat"
OUT = ROOT / "data_clean" / "acsdt5y2024-b01003_counties.csv"
CONTROL = "B01003_E001"
MARGIN = "B01003_M001"
COUNTY_PREFIX = "0500000US"
NO_MARGIN = "-555555555"


def read_text(source, sep):
    return pd.read_csv(source, sep=sep, dtype=str, keep_default_na=False)


def report(label, frame):
    values = pd.to_numeric(frame[CONTROL])
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {CONTROL} total {int(values[values >= 0].sum()):,}"
          f" | values {int((values >= 0).sum()):,} | codes {int((values < 0).sum()):,}")


def main():
    raw = read_text(io.BytesIO(RAW.read_bytes()), "|")
    report("before", raw)

    # step 1: filter to the county level
    counties = raw[raw["GEO_ID"].str.startswith(COUNTY_PREFIX)]
    report("after step 1", counties)
    print(f"step 1: removed {len(raw) - len(counties):,} rows")

    # step 2: new column, original kept; any negative code in the estimate becomes missing
    cleaned = counties.copy()
    coded = pd.to_numeric(cleaned[CONTROL]) < 0
    cleaned["population_clean"] = cleaned[CONTROL].mask(coded, "")
    report("after step 2", cleaned)
    numbers = pd.to_numeric(cleaned["population_clean"])
    print(f"step 2: negative codes made blank in {int(coded.sum()):,} rows | population_clean values {int(numbers.count()):,}"
          f" | blank {int(numbers.isna().sum()):,} | total {int(numbers.sum()):,}")
    print("values changed other than a code", int((cleaned.loc[~coded, "population_clean"] != cleaned.loc[~coded, CONTROL]).sum()))

    # step 3: new column, original kept; the margin code becomes missing
    no_margin = cleaned[MARGIN] == NO_MARGIN
    cleaned["moe_clean"] = cleaned[MARGIN].mask(no_margin, "")
    report("after step 3", cleaned)
    margins = pd.to_numeric(cleaned["moe_clean"])
    print(f"step 3: {NO_MARGIN} made blank in {int(no_margin.sum()):,} rows | moe_clean values {int(margins.count()):,}"
          f" | blank {int(margins.isna().sum()):,} | negative {int((margins < 0).sum())} | moe_clean total {int(margins.sum()):,}")
    print("values changed other than the code", int((cleaned.loc[~no_margin, "moe_clean"] != cleaned.loc[~no_margin, MARGIN]).sum()))

    OUT.parent.mkdir(exist_ok=True)
    cleaned.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = read_text(OUT, ",")
    report("saved file", saved)
    print("original columns same as the raw county rows", saved[list(raw.columns)].equals(counties.reset_index(drop=True)))
    print("GEO_ID duplicated", int(saved["GEO_ID"].duplicated().sum()))
    keys = saved["GEO_ID"].str[-5:]
    print("county codes: unique", keys.is_unique, "| length 5", bool((keys.str.len() == 5).all()), "| begin with 0", int(keys.str.startswith("0").sum()))


if __name__ == "__main__":
    main()
