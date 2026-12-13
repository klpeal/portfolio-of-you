"""Join 2023 County Business Patterns venue counts to the 2025 county gazetteer.

The gazetteer is the spine, without Puerto Rico. Raw files are only read.
CBP publishes a county and industry only at 3 or more establishments, so a
blank count means 0, 1 or 2. Blanks are not filled with zero.

Control totals: ALAND for the spine; the establishments (est) of the 16 venue
codes for the CBP side.
"""

import io
import pathlib
import zipfile

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
GAZ = ROOT / "data_raw" / "2025_Gaz_counties_national_2026-12-08.zip"
CBP = ROOT / "data_raw" / "cbp23co_2026-12-03.zip"
OUT = ROOT / "data_clean" / "county_spine_venues.csv"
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


def read_zipped(path, sep, **options):
    archive = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    data = io.BytesIO(archive.read(archive.namelist()[0]))
    return pd.read_csv(data, sep=sep, dtype=str, keep_default_na=False, encoding="utf-8-sig", **options)


def report(label, frame, control):
    total = int(pd.to_numeric(frame[control], errors="coerce").sum())
    print(f"{label}: rows {len(frame):,} | columns {len(frame.columns)} | {control} total {total:,}")


def main():
    gaz = read_zipped(GAZ, "|")
    gaz.columns = [name.strip() for name in gaz.columns]
    cbp = read_zipped(CBP, ",")
    report("CBP raw", cbp, "est")

    # step 1: key as a new column
    cbp["GEOID"] = cbp["fipstate"] + cbp["fipscty"]
    report("CBP step 1 add GEOID", cbp, "est")

    # step 2 (filter): drop statewide groups
    cbp = cbp[cbp["fipscty"] != "999"]
    report("CBP step 2 drop statewide", cbp, "est")
    counties_in_cbp = set(cbp["GEOID"])

    # step 3 (filter): keep the 16 venue codes
    cbp = cbp[cbp["naics"].isin(VENUES)]
    report("CBP step 3 keep 16 codes", cbp, "est")
    source_total = int(pd.to_numeric(cbp["est"]).sum())

    # step 4 (reshape): one row per county, one column per type
    wide = cbp.assign(est=cbp["est"].astype(int)).pivot(index="GEOID", columns="naics", values="est")
    wide = wide.reindex(columns=list(VENUES)).astype("Int64")
    wide.columns = [VENUES[code] for code in wide.columns]
    wide["venues_published_total"] = wide[list(VENUES.values())].sum(axis=1).astype("Int64")
    wide["venue_types_published"] = wide[list(VENUES.values())].notna().sum(axis=1).astype("Int64")
    wide = wide.reset_index()
    report("CBP step 4 one row per county", wide, "venues_published_total")

    # step 5 (filter): spine without Puerto Rico
    report("gazetteer raw", gaz, "ALAND")
    spine = gaz[gaz["USPS"] != "PR"].reset_index(drop=True)
    report("step 5 drop Puerto Rico", spine, "ALAND")

    # step 6: left join, one row per county on both sides
    joined = spine.merge(wide, on="GEOID", how="left", validate="one_to_one")
    status = pd.Series("not in CBP", index=joined.index)
    status[joined["GEOID"].isin(counties_in_cbp)] = "in CBP, none of the 16 published"
    status[joined["venue_types_published"].notna()] = "published"
    joined["venue_status"] = status
    joined.loc[status == "in CBP, none of the 16 published", "venue_types_published"] = 0
    report("step 6 join", joined, "ALAND")

    OUT.parent.mkdir(exist_ok=True)
    joined.to_csv(OUT, index=False, encoding="utf-8")

    # checks on the saved file
    saved = pd.read_csv(OUT, dtype=str, keep_default_na=False)
    report("saved file", saved, "ALAND")
    report("saved file", saved, "venues_published_total")
    print("venue total matches CBP county rows",
          int(pd.to_numeric(saved["venues_published_total"], errors="coerce").sum()) == source_total)
    print("sum of the 16 type columns", f"{int(saved[list(VENUES.values())].apply(pd.to_numeric, errors='coerce').sum().sum()):,}")
    print("gazetteer cells unchanged", saved[list(gaz.columns)].equals(spine))
    print("GEOID duplicated", int(saved["GEOID"].duplicated().sum()), "| begin with 0", int(saved["GEOID"].str.startswith("0").sum()))
    print("CBP counties without a spine match", len(set(wide["GEOID"]) - set(spine["GEOID"])))
    print("status", saved["venue_status"].value_counts().to_dict())
    print("not in CBP", saved.loc[saved["venue_status"] == "not in CBP", "GEOID"].tolist())


if __name__ == "__main__":
    main()
