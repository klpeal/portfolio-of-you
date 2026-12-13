"""Rebuild the cleaned SAIPE 2024 county file from the raw workbook.

Step 1 (filter): keep county rows only (County FIPS Code is not 000).
Step 2: add FIPS, the five-character county code (state code + county code).
The raw file is only read. Values and the "." missing marks are not changed.
The sheet's header repeats "90% CI Lower Bound" and "90% CI Upper Bound", so
each of those columns is named after the estimate to its left.
Control total: Poverty Estimate, All Ages, adding the values that are numbers.
"""

import io
import pathlib
import zipfile

import pandas as pd
import xlrd

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data_raw" / "est24all_2026-12-11.xls"
GAZ = ROOT / "data_raw" / "2025_Gaz_counties_national_2026-12-08.zip"
OUT = ROOT / "data_clean" / "est24all_counties.csv"
CONTROL = "Poverty Estimate, All Ages"
HEADER_ROW = 3  # fourth row of the sheet


def as_text(value, whole):
    if isinstance(value, float):
        return str(int(value)) if whole else repr(value)
    return str(value)


def read_raw():
    sheet = xlrd.open_workbook(file_contents=RAW.read_bytes()).sheet_by_index(0)
    names, estimate = [], ""
    for cell in sheet.row_values(HEADER_ROW):
        name = str(cell).strip()
        if name.startswith("90% CI"):
            name = f"{estimate}: {name}"
        else:
            estimate = name
        names.append(name)
    assert len(names) == len(set(names)), "column names repeat"
    rows = [sheet.row_values(i) for i in range(HEADER_ROW + 1, sheet.nrows)]
    rows = [row for row in rows if any(str(c).strip() for c in row)]
    columns = {}
    for i, name in enumerate(names):
        values = [row[i] for row in rows]
        whole = all(v % 1 == 0 for v in values if isinstance(v, float))
        columns[name] = [as_text(v, whole) for v in values]
    return pd.DataFrame(columns)


def report(label, frame):
    values = pd.to_numeric(frame[CONTROL], errors="coerce")
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {CONTROL} total {int(values.sum()):,}"
          f" | values {int(values.count()):,} | missing {int(values.isna().sum())}")


def main():
    raw = read_raw()
    report("before", raw)

    counties = raw[raw["County FIPS Code"] != "000"].reset_index(drop=True)
    report("after step 1", counties)

    # step 2: new column, originals kept
    cleaned = counties.copy()
    joined = cleaned["State FIPS Code"].str.zfill(2) + cleaned["County FIPS Code"].str.zfill(3)
    cleaned.insert(cleaned.columns.get_loc("County FIPS Code") + 1, "FIPS", joined)
    report("after step 2", cleaned)

    OUT.parent.mkdir(exist_ok=True)
    cleaned.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = pd.read_csv(OUT, dtype=str, keep_default_na=False)
    report("saved file", saved)
    print("original columns same as the raw county rows", saved[list(raw.columns)].equals(counties))
    fips = saved["FIPS"]
    print("FIPS blank", int((fips == "").sum()), "| code lengths", sorted(fips.str.len().unique().tolist()), "| duplicated", int(fips.duplicated().sum()),
          "| begin with 0", int(fips.str.startswith("0").sum()))
    print("rows with a . mark", int((saved == ".").any(axis=1).sum()))
    archive = zipfile.ZipFile(io.BytesIO(GAZ.read_bytes()))
    gaz = pd.read_csv(io.BytesIO(archive.read(archive.namelist()[0])), sep="|", dtype=str, encoding="utf-8-sig")
    print("codes found in gazetteer", int(fips.isin(gaz["GEOID"]).sum()), "of", len(fips))


if __name__ == "__main__":
    main()
