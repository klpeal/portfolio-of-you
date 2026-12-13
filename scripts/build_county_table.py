"""Build data_clean/county_table.csv: the 2025 gazetteer as the spine, with the
cleaned ACS median rent and four Map the Meal Gap columns joined onto it.

Join 1: the cleaned ACS file (only med_rent_clean). GEOID is built as text from
the last five characters of the ACS GEO_ID.
Join 2: the County sheet of the Map the Meal Gap workbook (FIPS, Overall Food
Insecurity Rate, # of Food Insecure Persons Overall, Cost Per Meal, Census
Region). FIPS is stored as a whole number, so it is built as 5-character text.
Join 3: Median Household Income from the cleaned SAIPE county file, keyed on its
FIPS (text). Counties with no estimate keep the source's "." mark.
Join 4: Round_Rate, Labor Force and Unemployed from the cleaned LAUS county file,
keyed on its FIPS (text).
Join 5: the cleaned QCEW county venue file, keyed on GEOID, without area_title and
venue_types_with_a_row (both dropped). Counts left blank there stay blank.
Join 6: population_clean from the cleaned ACS total population (B01003) county
file, keyed on the last five characters of its GEO_ID (text).
Step after join 3: med_income_clean, Median Household Income with the "." mark
left blank (the original column is kept).
All are left joins onto the spine, one row to one row. Raw files are only read.
Control total: med_rent_clean (it must not change in any step).
"""

import io
import pathlib
import zipfile

import openpyxl
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
GAZ = ROOT / "data_raw" / "2025_Gaz_counties_national_2026-12-08.zip"
ACS = ROOT / "data_clean" / "acsdt5y2024-b25064_counties.csv"
MMG = ROOT / "data_raw" / "MMG2026_2024_Data_To_Share_2026-12-08.xlsx"
SAIPE = ROOT / "data_clean" / "est24all_counties.csv"
INCOME = "Median Household Income"
LAUS = ROOT / "data_clean" / "laucnty25_clean.csv"
LAUS_COLUMNS = ["Round_Rate", "Labor Force", "Unemployed"]
QCEW = ROOT / "data_clean" / "qcew_2025_county_venues.csv"
QCEW_DROP = ["area_title", "venue_types_with_a_row"]
POP = ROOT / "data_clean" / "acsdt5y2024-b01003_counties.csv"
OUT = ROOT / "data_clean" / "county_table.csv"
SPINE_COLUMNS = ["GEOID", "GEOIDFQ", "USPS", "NAME"]
VALUE = "med_rent_clean"
MMG_COLUMNS = ["Overall Food Insecurity Rate", "# of Food Insecure Persons Overall", "Cost Per Meal", "Census Region"]


def report(label, frame):
    values = pd.to_numeric(frame[VALUE], errors="coerce")
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {VALUE} total {int(values.sum()):,}")


def examples(frame, columns):
    return [" ".join(str(row[c]) for c in columns) for _, row in frame.head(3).iterrows()]


def as_text(values):
    numbers = [v for v in values if isinstance(v, (int, float)) and not pd.isna(v)]
    whole = all(float(v).is_integer() for v in numbers)
    return [("" if pd.isna(v) else str(int(v)) if whole and isinstance(v, (int, float)) else str(v)) for v in values]


def read_mmg():
    book = openpyxl.load_workbook(io.BytesIO(MMG.read_bytes()), data_only=True)
    rows = list(book["County"].iter_rows(values_only=True))
    header = [h for h in rows[0] if h is not None]
    data = [dict(zip(header, r[:len(header)])) for r in rows[1:] if any(c not in (None, "") for c in r)]
    frame = pd.DataFrame(data, dtype=object)
    out =pd.DataFrame({"GEOID": frame["FIPS"].astype(int).astype(str).str.zfill(5)})
    for column in MMG_COLUMNS:
        out[column] = as_text(frame[column].tolist())
    return out


def join(spine, other, label):
    assert spine["GEOID"].is_unique and other["GEOID"].is_unique
    joined = spine.merge(other, on="GEOID", how="left", validate="one_to_one", indicator=True)
    matched = joined["_merge"] == "both"
    only_spine = spine[~spine["GEOID"].isin(other["GEOID"])]
    only_other = other[~other["GEOID"].isin(spine["GEOID"])]
    print(f"{label}: rows in spine {len(spine):,}, other {len(other):,} | rows out {len(joined):,} | matched {int(matched.sum()):,}"
          f" | unmatched spine {len(only_spine):,} {examples(only_spine, ['GEOID', 'NAME', 'USPS'])}"
          f" | unmatched other {len(only_other):,} {examples(only_other, ['GEOID'])}")
    return joined.drop(columns="_merge"), only_spine


def main():
    archive = zipfile.ZipFile(io.BytesIO(GAZ.read_bytes()))
    gaz = pd.read_csv(io.BytesIO(archive.read(archive.namelist()[0])), sep="|", dtype=str,
                      keep_default_na=False, encoding="utf-8-sig")
    gaz.columns = [name.strip() for name in gaz.columns]
    spine = gaz[SPINE_COLUMNS]

    acs = pd.read_csv(ACS, dtype=str, keep_default_na=False)
    acs["GEOID"] = acs["GEO_ID"].str[-5:]
    table, _ = join(spine, acs[["GEOID", VALUE]], "join 1 (ACS rent)")
    report("after join 1", table)

    mmg = read_mmg()
    table, unmatched = join(table, mmg, "join 2 (Map the Meal Gap)")
    report("after join 2", table)
    print("unmatched spine rows by state", unmatched["USPS"].value_counts().to_dict())

    saipe = pd.read_csv(SAIPE, dtype=str, keep_default_na=False)[["FIPS", INCOME]].rename(columns={"FIPS": "GEOID"})
    table, unmatched = join(table, saipe, "join 3 (SAIPE income)")
    report("after join 3", table)
    print("unmatched spine rows by state", unmatched["USPS"].value_counts().to_dict())

    # new column, original kept; the "." mark means no estimate and becomes missing
    marked = table[INCOME] == "."
    table["med_income_clean"] = table[INCOME].mask(marked, "")
    report("after income step", table)
    numbers = pd.to_numeric(table["med_income_clean"], errors="coerce")
    print(f'income step: "." made blank in {int(marked.sum())} rows | med_income_clean values {int(numbers.count()):,}'
          f' | blank {int(numbers.isna().sum()):,} | total {int(numbers.sum()):,}')
    print("values changed other than the mark",
          int((table.loc[~marked, "med_income_clean"].fillna("") != table.loc[~marked, INCOME].fillna("")).sum()))

    laus = pd.read_csv(LAUS, dtype=str, keep_default_na=False)[["FIPS"] + LAUS_COLUMNS].rename(columns={"FIPS": "GEOID"})
    table, unmatched = join(table, laus, "join 4 (LAUS)")
    report("after join 4", table)
    print("unmatched spine rows by state", unmatched["USPS"].value_counts().to_dict())

    qcew = pd.read_csv(QCEW, dtype=str, keep_default_na=False)
    print(f"QCEW file: rows {len(qcew):,} | columns {len(qcew.columns)} | dropping {QCEW_DROP}")
    qcew = qcew.drop(columns=QCEW_DROP)
    print(f"QCEW file after the drop: rows {len(qcew):,} | columns {len(qcew.columns)}")
    table, unmatched = join(table, qcew, "join 5 (QCEW venues)")
    report("after join 5", table)
    print("unmatched spine rows: Puerto Rico", int((unmatched["USPS"] == "PR").sum()), "| other", int((unmatched["USPS"] != "PR").sum()),
          "| other examples", examples(unmatched[unmatched["USPS"] != "PR"], ["GEOID", "NAME", "USPS"]))

    pop = pd.read_csv(POP, dtype=str, keep_default_na=False)
    pop["GEOID"] = pop["GEO_ID"].str[-5:]
    table, unmatched = join(table, pop[["GEOID", "population_clean"]], "join 6 (ACS population)")
    report("after join 6", table)
    people = pd.to_numeric(table["population_clean"], errors="coerce")
    print(f"population_clean: values {int(people.count()):,} | blank {int(people.isna().sum())} | total {int(people.sum()):,}")

    OUT.parent.mkdir(exist_ok=True)
    table.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = pd.read_csv(OUT, dtype=str, keep_default_na=False)
    report("saved file", saved)
    print("spine cells unchanged", saved[SPINE_COLUMNS].equals(spine))
    print("GEOID duplicated", int(saved["GEOID"].duplicated().sum()), "| lengths", sorted(saved["GEOID"].str.len().unique().tolist()),
          "| begin with 0", int(saved["GEOID"].str.startswith("0").sum()))
    for column in MMG_COLUMNS:
        values = pd.to_numeric(saved[column], errors="coerce")
        text = "" if values.notna().any() else f" values {int((saved[column] != '').sum()):,}"
        print(f"{column}: blank {int((saved[column] == '').sum()):,}{text}"
              + (f" | total {values.sum():,.2f} | min {values.min()} | max {values.max()}" if values.notna().any() else ""))
    print("unmatched spine rows with names:", [f"{r.GEOID} {r.NAME}" for r in unmatched.itertuples()])
    ar = saved[(saved["USPS"] == "AR") & saved["NAME"].isin(["Benton County", "Washington County"])]
    income = pd.to_numeric(saved[INCOME], errors="coerce")
    print(f"{INCOME}: counties with a value {int(income.count()):,} | '.' marks {int((saved[INCOME] == '.').sum())}"
          f" | blank (unmatched) {int((saved[INCOME] == '').sum())} | mean {income.mean():,.2f} | median {income.median():,.1f}"
          f" | max {int(income.max()):,} | min {int(income.min()):,}")
    for label, pick in (("max", income.max()), ("min", income.min())):
        print(label, "income:", [f"{r.GEOID} {r.NAME}, {r.USPS}" for r in saved[income == pick].itertuples()])
    print("marked '.':", [f"{r.GEOID} {r.NAME}, {r.USPS}" for r in saved[saved[INCOME] == '.'].itertuples()])
    labor = pd.to_numeric(saved["Labor Force"], errors="coerce")
    unemployed = pd.to_numeric(saved["Unemployed"], errors="coerce")
    print(f"LAUS: counties with values {int(labor.count()):,} | blank (unmatched) {int(labor.isna().sum())}"
          f" | unemployed sum {int(unemployed.sum()):,} | labor force sum {int(labor.sum()):,}"
          f" | labor force min {int(labor.min()):,} | max {int(labor.max()):,}")
    for label, pick in (("min", labor.min()), ("max", labor.max())):
        print(label, "labor force:", [f"{r.GEOID} {r.NAME}, {r.USPS}" for r in saved[labor == pick].itertuples()])
    venues = pd.to_numeric(saved["venues_total"], errors="coerce")
    print(f"QCEW: counties with a total {int(venues.count()):,} | blank {int(venues.isna().sum())} | venues_total sum {int(venues.sum()):,}")
    print("ARKANSAS")
    print(ar.drop(columns=["GEOIDFQ", "USPS"]).to_string(index=False))
    cost = pd.to_numeric(saved["Cost Per Meal"], errors="coerce")
    for label, pick in (("highest", cost.max()), ("lowest", cost.min())):
        hit = saved[cost == pick]
        print(label, "cost per meal", pick, "| counties", len(hit), [f"{r.GEOID} {r.NAME}, {r.USPS}" for r in hit.itertuples()])


if __name__ == "__main__":
    main()
