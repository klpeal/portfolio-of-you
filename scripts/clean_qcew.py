"""Rebuild the cleaned 2025 QCEW venue files from the raw zip.

Step 1 (filter): county 6-digit rows (agglvl_code 78) for the 16 venue codes.
Step 2 (filter): keep gazetteer counties without Puerto Rico.
Step 3: add *_clean employment and wage columns, blank where disclosure_code is N.
Step 4 (reshape): one row per county, establishments added across ownership types.

The raw files are only read. A county and type with no row is left blank.
Control total: annual_avg_estabs_count.
"""

import hashlib
import csv
import io
import pathlib
import zipfile

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data_raw" / "2025_annual_by_area_2026-12-08.zip"
GAZ = ROOT / "data_raw" / "2025_Gaz_counties_national_2026-12-08.zip"
ROWS_OUT = ROOT / "data_clean" / "qcew_2025_county_venue_rows.csv"
WIDE_OUT = ROOT / "data_clean" / "qcew_2025_county_venues.csv"
CONTROL = "annual_avg_estabs_count"
HIDDEN = ["annual_avg_emplvl", "total_annual_wages", "taxable_annual_wages", "annual_contributions",
          "annual_avg_wkly_wage", "avg_annual_pay"]
VENUES = {
    "712110": "museums",
    "712120": "historical_sites",
    "712130": "zoos_botanical",
    "712190": "nature_parks",
    "711110": "theater_cos_dinner",
    "512131": "movie_theaters",
    "512132": "drivein_theaters",
    "711310": "promoters_with_venue",
    "722410": "bars",
    "813410": "civic_social_orgs",
    "713910": "golf_country_clubs",
    "713940": "fitness_rec_centers",
    "713950": "bowling",
    "713110": "amusement_theme_parks",
    "713120": "arcades",
    "713210": "casinos",
}


def total(frame, column=CONTROL):
    return int(pd.to_numeric(frame[column]).sum())


def report(label, rows, columns, control):
    print(f"{label}: rows {rows:,} | columns {columns} | {CONTROL} total {control:,}")


def check_raw():
    manifest = {r[0]: r for r in csv.reader(open(ROOT / "data_raw" / "manifest.csv", newline="", encoding="utf-8"))}
    for path in (RAW, GAZ):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == manifest[path.name][4], f"{path.name} changed"


def main():
    check_raw()

    # step 1: filter while reading, one area file at a time
    archive = zipfile.ZipFile(RAW)
    kept, raw_rows, raw_total = [], 0, 0
    for member in archive.namelist():
        if not member.endswith(".csv"):
            continue
        frame = pd.read_csv(io.BytesIO(archive.read(member)), dtype=str, keep_default_na=False)
        raw_rows += len(frame)
        raw_total += total(frame)
        keep = frame[(frame["agglvl_code"] == "78") & frame["industry_code"].isin(VENUES)]
        if len(keep):
            kept.append(keep)
        columns = len(frame.columns)
    step1 = pd.concat(kept).sort_values(["area_fips", "industry_code", "own_code"]).reset_index(drop=True)
    report("raw", raw_rows, columns, raw_total)
    report("after step 1", len(step1), len(step1.columns), total(step1))

    # step 2: the spine without Puerto Rico
    gaz_zip = zipfile.ZipFile(GAZ)
    gaz = pd.read_csv(io.BytesIO(gaz_zip.read(gaz_zip.namelist()[0])), sep="|", dtype=str, encoding="utf-8-sig")
    spine = set(gaz.loc[gaz["USPS"] != "PR", "GEOID"])
    step2 = step1[step1["area_fips"].isin(spine)].reset_index(drop=True)
    report("after step 2", len(step2), len(step2.columns), total(step2))
    dropped = step1[~step1["area_fips"].isin(spine)]
    unknown = dropped["area_fips"].str.endswith("999") & ~dropped["area_fips"].str[:2].isin(["72", "78"])
    print(f"step 2 removed {len(dropped):,} rows: unknown-county {int(unknown.sum()):,}, Puerto Rico and Virgin Islands {int((~unknown).sum()):,}")

    # step 3: new columns, originals kept
    cleaned = step2.copy()
    hidden = cleaned["disclosure_code"] == "N"
    for column in HIDDEN:
        cleaned[column + "_clean"] = cleaned[column].mask(hidden, "")
    report("after step 3", len(cleaned), len(cleaned.columns), total(cleaned))
    print(f"step 3: disclosure_code N in {int(hidden.sum()):,} rows, disclosed {int((~hidden).sum()):,}")
    print("  nonzero values among the hidden cells", int((cleaned.loc[hidden, HIDDEN].astype(float) != 0).sum().sum()))
    print("  disclosed values changed", int(sum((cleaned.loc[~hidden, c + "_clean"] != cleaned.loc[~hidden, c]).sum() for c in HIDDEN)))
    print("  rows with 0 establishments", int((cleaned[CONTROL] == "0").sum()))

    # step 4: one row per county
    counts = cleaned.assign(n=pd.to_numeric(cleaned[CONTROL]))
    wide = counts.pivot_table(index="area_fips", columns="industry_code", values="n", aggfunc="sum")
    wide = wide.reindex(columns=list(VENUES)).astype("Int64")
    wide.columns = [VENUES[code] for code in wide.columns]
    names = list(VENUES.values())
    wide["venues_total"] = wide[names].sum(axis=1).astype("Int64")
    wide["venue_types_with_a_row"] = wide[names].notna().sum(axis=1).astype("Int64")
    wide.insert(0, "area_title", cleaned.drop_duplicates("area_fips").set_index("area_fips")["area_title"])
    wide = wide.rename_axis("GEOID").reset_index()
    report("after step 4", len(wide), len(wide.columns), total(wide, "venues_total"))

    ROWS_OUT.parent.mkdir(exist_ok=True)
    cleaned.to_csv(ROWS_OUT, index=False, encoding="utf-8")
    wide.to_csv(WIDE_OUT, index=False, encoding="utf-8")

    # checks on the saved files
    saved = pd.read_csv(ROWS_OUT, dtype=str, keep_default_na=False)
    saved_wide = pd.read_csv(WIDE_OUT, dtype=str, keep_default_na=False)
    report("saved rows file", len(saved), len(saved.columns), total(saved))
    report("saved county file", len(saved_wide), len(saved_wide.columns), total(saved_wide, "venues_total"))
    print("original columns unchanged", saved[list(step2.columns)].equals(step2))
    print("16 type columns add to", f"{int(saved_wide[names].apply(pd.to_numeric, errors='coerce').sum().sum()):,}")
    print("GEOID duplicated", int(saved_wide["GEOID"].duplicated().sum()),
          "| not 5 long", int((saved_wide["GEOID"].str.len() != 5).sum()),
          "| begin with 0", int(saved_wide["GEOID"].str.startswith("0").sum()))
    print("counties whose total is 0", int((saved_wide["venues_total"] == "0").sum()),
          "| spine counties with no row", len(spine - set(saved_wide["GEOID"])))


if __name__ == "__main__":
    main()
