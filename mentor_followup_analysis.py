"""Checks requested in December mentor feedback.

Usage:
    Download the original HPD Building Production CSV and place it beside this
    script, or set NYC_HPD_CSV to its location.
    Run: python mentor_followup_analysis.py

The ranked_59_districts.csv file in this repository contains the ACS-derived
ranking and the completed unit totals from the earlier notebooks.
"""
from pathlib import Path
import os
import pandas as pd

root = Path(__file__).resolve().parent
hpd_path = Path(os.environ.get("NYC_HPD_CSV", str(root / "Affordable_Housing_Production_by_Building_20261117.csv")))
ranked = pd.read_csv(root / "ranked_59_districts.csv")
hpd = pd.read_csv(hpd_path, low_memory=False)

ranked["CDTACode"] = ranked["CDTACode"].astype(str)
top18 = set(ranked.loc[ranked["rank"] <= 18, "CDTACode"])
valid = set(ranked["CDTACode"])

nc = hpd.loc[hpd["Reporting Construction Type"].astype(str).str.strip() == "New Construction"].copy()
nc["start_year"] = pd.to_datetime(nc["Project Start Date"], errors="coerce").dt.year
nc["missing_completion"] = pd.to_datetime(nc["Building Completion Date"], errors="coerce").isna()
nc["CDTACode"] = (nc["Community Board"].astype("string").str.strip().str.upper().str.replace("-", "", regex=False))
older = nc.loc[nc["start_year"].between(2014, 2022)].copy()
older["high_need_group"] = older["CDTACode"].map(lambda code: "Top 18" if code in top18 else ("Other 41" if code in valid else "Unmatched"))
if (older["high_need_group"] == "Unmatched").any():
    raise ValueError("Unmatched older records: check Community Board codes")

groups = older.groupby("high_need_group").agg(
    old_nc_records=("missing_completion", "size"),
    missing_completion=("missing_completion", "sum")
).reset_index()
groups["missing_rate_pct"] = 100 * groups["missing_completion"] / groups["old_nc_records"]
groups.to_csv(root / "mentor_older_missing_by_group.csv", index=False)

missing = older.loc[older["missing_completion"]]
bydistrict = (missing.groupby(["CDTACode", "Borough", "high_need_group"], as_index=False)
              .size().rename(columns={"size": "missing_old_buildings"})
              .sort_values(["missing_old_buildings", "CDTACode"], ascending=[False, True]))
bydistrict.to_csv(root / "mentor_older_missing_by_district.csv", index=False)

ranked["units_per_1000_renters"] = (
    ranked["completed_units"] / ranked["renter_households"] * 1000
)
median = ranked["units_per_1000_renters"].median()
print("Older New Construction records:", len(older))
print("Missing completion dates:", len(missing))
print(groups.to_string(index=False))
print("Median of 59 district rates per 1,000 renter households:", round(median, 2))
print(ranked.loc[ranked["rank"].between(13, 15),
                 ["rank", "CDTACode", "units_per_1000_renters"]].to_string(index=False))
