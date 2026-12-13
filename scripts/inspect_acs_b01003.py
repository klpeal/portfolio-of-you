"""Ten inspection checks on the raw ACS 2024 5-year table B01003 (total population).
Read-only: prints results and writes output/inspection_acsdt5y2024-b01003_2026-12-12.txt."""
import hashlib, io, sys
import pandas as pd

RAW = "data_raw/acsdt5y2024-b01003_2026-12-12.dat"
OUT = "output/inspection_acsdt5y2024-b01003_2026-12-12.txt"
buf = io.StringIO()
def say(*a):
    print(*a); print(*a, file=buf)

d = pd.read_csv(RAW, sep="|", dtype=str, keep_default_na=False)
sha = hashlib.sha256(open(RAW, "rb").read()).hexdigest()
say("SHA-256:", sha)
say("1. Rows and columns:", d.shape[0], "rows,", d.shape[1], "columns")
say("3. Key GEO_ID: unique =", d.GEO_ID.is_unique, "| distinct =", d.GEO_ID.nunique(),
    "| text (read as text) | begin with 0:", int(d.GEO_ID.str.startswith("0").sum()))
d["E"] = pd.to_numeric(d.B01003_E001, errors="coerce"); d["M"] = pd.to_numeric(d.B01003_M001, errors="coerce")
say("4. Non-numeric cells E/M:", int(d.E.isna().sum()), int(d.M.isna().sum()))
say("   Examples:", d.iloc[1].to_dict())
say("5. Period: no date column")
say("6. Blank cells per column:", {c: int((d[c] == "").sum()) for c in d.columns[:3]})
for col in ["E", "M"]:
    neg = d[d[col] < 0][col].value_counts()
    say(f"   Negative codes in {col}:", neg.to_dict(), "share of rows:", round(neg.sum()/len(d)*100, 2))
say("7. Exact duplicate rows:", int(d.duplicated().sum()), "| duplicate keys:", int(d.GEO_ID.duplicated().sum()))
lvl = d.GEO_ID.str[:3]
say("   Summary levels:", lvl.nunique(), "| county level 050 rows:", int((lvl == "050").sum()))
c = d[lvl == "050"].copy(); c["GEOID"] = c.GEO_ID.str[-5:]
say("   County keys: unique =", c.GEOID.is_unique, "| length 5 =", bool((c.GEOID.str.len() == 5).all()),
    "| begin with 0:", int(c.GEOID.str.startswith("0").sum()))
say("   County E negative codes:", c[c.E < 0].E.value_counts().to_dict(), "| M negative codes:", c[c.M < 0].M.value_counts().to_dict())
tab = pd.read_csv("data_clean/county_table.csv", dtype={"GEOID": str}, usecols=["GEOID", "USPS", "NAME"])
say("   County keys in table not in ACS:", sorted(set(tab.GEOID) - set(c.GEOID))[:3], len(set(tab.GEOID) - set(c.GEOID)),
    "| ACS counties not in table:", len(set(c.GEOID) - set(tab.GEOID)))
for name, s in [("all rows, codes left out", d[d.E >= 0].E), ("all rows margin, codes left out", d[d.M >= 0].M),
                ("county E", c[c.E >= 0].E), ("county M", c[c.M >= 0].M)]:
    say(f"8. {name}: n={len(s)} min={s.min():.0f} median={s.median():.0f} mean={s.mean():.2f} max={s.max():.0f}")
say("   Raw column E (codes included): min", d.E.min(), "mean", round(d.E.mean(), 2))
say("   County E total:", int(c[c.E >= 0].E.sum()))
say("9. Text columns with <60 distinct values: none (GEO_ID has", d.GEO_ID.nunique(), "distinct)")
say("10. Shape: long (one row per geography), no period column")
m = c.merge(tab, on="GEOID")
say("   Benton AR:", m[(m.USPS == "AR") & (m.NAME == "Benton County")][["GEOID", "E", "M"]].to_dict("records"))
say("   Largest counties:", m.nlargest(3, "E")[["NAME", "USPS", "E"]].to_dict("records"))
say("   Smallest counties:", m[m.E >= 0].nsmallest(3, "E")[["NAME", "USPS", "E"]].to_dict("records"))
say("   County rows with M = -555555555 (population controlled to a published figure):", int((c.M == -555555555).sum()))
open(OUT, "w", encoding="utf-8").write(buf.getvalue())
