"""Rebuild the cleaned ACS median gross rent (B25064) county file from the raw file.

Step 1 (filter): keep county rows only (GEO_ID begins 0500000US).
Step 2: add med_rent_clean, B25064_E001 with the code -666666666 left blank.
Step 3: add moe_clean, B25064_M001 with the code -222222222 left blank.
Step 4: in moe_clean, leave the code -333333333 blank too.
Step 5: the column added in step 2 is named med_rent_clean (it was est_clean).
The raw file is only read. The original columns are not changed.
Control total: B25064_E001, adding the values that are not codes.
"""

import io
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data_raw" / "acsdt5y2024-b25064_2026-12-08.dat"
OUT = ROOT / "data_clean" / "acsdt5y2024-b25064_counties.csv"
CONTROL = "B25064_E001"
COUNTY_PREFIX = "0500000US"
NOT_COMPUTED = "-666666666"
MARGIN = "B25064_M001"
NO_MARGIN = "-222222222"
OPEN_ENDED = "-333333333"


def read_text(source, sep):
    return pd.read_csv(source, sep=sep, dtype=str, keep_default_na=False)


def report(label, frame):
    values = pd.to_numeric(frame[CONTROL])
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {CONTROL} total {int(values[values >= 0].sum()):,}"
          f" | values {int((values >= 0).sum()):,} | codes {int((values < 0).sum()):,}")


def main():
    raw = read_text(io.BytesIO(RAW.read_bytes()), "|")
    report("before", raw)

    counties = raw[raw["GEO_ID"].str.startswith(COUNTY_PREFIX)]
    report("after step 1", counties)

    # step 2: new column, original kept; the code becomes missing
    cleaned = counties.copy()
    coded = cleaned[CONTROL] == NOT_COMPUTED
    cleaned["med_rent_clean"] = cleaned[CONTROL].mask(coded, "")
    report("after step 2", cleaned)
    numbers = pd.to_numeric(cleaned["med_rent_clean"])
    print(f"step 2: {NOT_COMPUTED} made blank in {int(coded.sum()):,} rows | med_rent_clean values {int(numbers.count()):,}"
          f" | blank {int(numbers.isna().sum()):,} | negative {int((numbers < 0).sum())} | med_rent_clean total {int(numbers.sum()):,}")
    print("values changed other than the code", int((cleaned.loc[~coded, "med_rent_clean"] != cleaned.loc[~coded, CONTROL]).sum()))

    # step 3: new column, original kept; the code becomes missing
    no_margin = cleaned[MARGIN] == NO_MARGIN
    cleaned["moe_clean"] = cleaned[MARGIN].mask(no_margin, "")
    report("after step 3", cleaned)
    margins = pd.to_numeric(cleaned["moe_clean"])
    print(f"step 3: {NO_MARGIN} made blank in {int(no_margin.sum()):,} rows | moe_clean values {int(margins.count()):,}"
          f" | blank {int(margins.isna().sum()):,} | negative {int((margins < 0).sum())} | moe_clean total {int(margins.sum()):,}")
    print("values changed other than the code", int((cleaned.loc[~no_margin, "moe_clean"] != cleaned.loc[~no_margin, MARGIN]).sum()))
    print("rows with both codes", int((no_margin & coded).sum()))

    # step 4: the second margin code becomes missing in moe_clean
    open_ended = cleaned["moe_clean"] == OPEN_ENDED
    cleaned["moe_clean"] = cleaned["moe_clean"].mask(open_ended, "")
    report("after step 4", cleaned)
    margins = pd.to_numeric(cleaned["moe_clean"])
    print(f"step 4: {OPEN_ENDED} made blank in {int(open_ended.sum()):,} rows | moe_clean values {int(margins.count()):,}"
          f" | blank {int(margins.isna().sum()):,} | negative {int((margins < 0).sum())} | moe_clean total {int(margins.sum()):,}")
    for code in (OPEN_ENDED, OPEN_ENDED.lstrip("-")):
        print(f"margin equal to {code}: county rows {int((counties[MARGIN] == code).sum()):,} | whole raw file {int((raw[MARGIN] == code).sum()):,}")

    OUT.parent.mkdir(exist_ok=True)
    cleaned.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = read_text(OUT, ",")
    report("saved file", saved)
    print("original columns same as the raw county rows", saved[list(raw.columns)].equals(counties.reset_index(drop=True)))
    print("GEO_ID duplicated", int(saved["GEO_ID"].duplicated().sum()))


if __name__ == "__main__":
    main()
