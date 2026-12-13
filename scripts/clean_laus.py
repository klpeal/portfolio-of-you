"""Rebuild the cleaned LAUS county file from the raw workbook.

Step 1: add FIPS, the five-character county code (state code + county code).
Step 2: add Round_Rate, the unemployment rate rounded to 2 decimals.
The raw file is only read. Control total: Labor Force.
"""

import io
import pathlib
import zipfile

import openpyxl
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data_raw" / "laucnty25_2026-12-08.xlsx"
GAZ = ROOT / "data_raw" / "2025_Gaz_counties_national_2026-12-08.zip"
OUT = ROOT / "data_clean" / "laucnty25_clean.csv"
CONTROL = "Labor Force"
CODES = ["State FIPS Code", "County FIPS Code"]


def read_raw():
    book = openpyxl.load_workbook(io.BytesIO(RAW.read_bytes()), data_only=True)
    rows = list(book.worksheets[0].iter_rows(values_only=True))
    start = next(i for i, row in enumerate(rows) if CONTROL in [str(c).replace("\n", " ").strip() for c in row])
    header = [str(c).replace("\n", " ").strip() for c in rows[start]]
    # county rows have both codes; the title and footnote lines do not
    data = [row for row in rows[start + 1:] if row[1] not in (None, "") and row[2] not in (None, "")]
    return pd.DataFrame(data, columns=header)


def report(label, frame):
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {CONTROL} {int(frame[CONTROL].sum()):,}")


def main():
    frame = read_raw()
    report("before", frame)

    # step 1: new column, originals kept
    for code in CODES:
        frame[code] = frame[code].astype(str)
    fips = frame[CODES[0]].str.zfill(2) + frame[CODES[1]].str.zfill(3)
    frame.insert(frame.columns.get_loc(CODES[1]) + 1, "FIPS", fips)
    report("after step 1", frame)

    # step 2: new column, original rate kept
    rate = frame["Unemployment Rate (%)"].astype(float)
    frame["Round_Rate"] = rate.round(2)
    report("after step 2", frame)
    print("step 2: rates that differ from the original", int((frame["Round_Rate"] != rate).sum()),
          "| blank", int(frame["Round_Rate"].isna().sum()))

    OUT.parent.mkdir(exist_ok=True)
    frame.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = pd.read_csv(OUT, dtype={"FIPS": str, CODES[0]: str, CODES[1]: str})
    report("saved file", saved)
    print("code lengths", {code: sorted(saved[code].str.len().unique().tolist()) for code in CODES + ["FIPS"]})
    print("FIPS blank", int(saved["FIPS"].isna().sum()), "| duplicated", int(saved["FIPS"].duplicated().sum()),
          "| starting with 0", int(saved["FIPS"].str.startswith("0").sum()))

    archive = zipfile.ZipFile(io.BytesIO(GAZ.read_bytes()))
    gaz = pd.read_csv(io.BytesIO(archive.read(archive.namelist()[0])), sep="|", dtype=str, encoding="utf-8-sig")
    gaz.columns = [c.strip() for c in gaz.columns]
    found = saved["FIPS"].isin(gaz["GEOID"])
    missing = gaz[~gaz["GEOID"].isin(saved["FIPS"])]
    print("FIPS found in gazetteer", int(found.sum()), "of", len(saved))
    print("gazetteer counties with no LAUS row:", [f"{r.GEOID} {r.NAME}, {r.USPS}" for r in missing.itertuples()])


if __name__ == "__main__":
    main()
