"""
Sectoral contributions to year-on-year real GDP growth, Q3 2026 (with Q2 2026 and Q3 2025 for context).

Data
  National quarterly GDP by industry, constant 2010 prices (SNA 2008), IDR bn.
  The headline GDP series has no Q3 2026 value yet, so GDP is built as
  GVA at basic prices + taxes minus subsidies on products (the BPS identity;
  it matches the published total in all earlier quarters).

Contribution of sector i to GDP growth, percentage points:
    (X_i,t - X_i,t-4) / GDP_t-4 * 100
Manufacturing subsectors are also shown as contributions to manufacturing growth.

Output -> analysis/out/gdp_contrib_q3.xlsx
"""
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import idstats  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)
QUARTERS = ["2025-09-01", "2026-06-01", "2026-09-01"]   # Q3 2025, Q2 2026, Q3 2026
LABELS = {"2025-09-01": "Q3 2025", "2026-06-01": "Q2 2026", "2026-09-01": "Q3 2026"}

PREFIX = "Gross Domestic Product: SNA 2008: 2010p: "
GVA, TAX, MFG = "Gross Value Added at Basic Price", "Taxes Minus Subsidies of Products", "Manufacturing Industry"
SECTORS = [  # the 17 BPS industries, in publication order
    "Agriculture, Forestry and Fisheries", "Mining & Quarrying", MFG, "Electricity & Gas Supply",
    "Water Supply, Sewerage, Waste & Recycling Management", "Construction",
    "Wholesales and Retail Trade, Repair of Motor Vehicles and Motorcycles", "Transportation & Storage",
    "Accommodation & Food Beverages Activity", "Information & Communication",
    "Financial & Insurance Activity", "Real Estate", "Business Services",
    "Public Administration, Defense & Compulsory Social Security", "Education Services",
    "Human Health & Social Work Activity", "Other Services",
]

db = idstats.load()
cat = db.catalog
q = cat[(cat.topic == "GDP") & (cat.freq == "Q") & (cat.level == "national") & (cat.basis == "constant_2010")]
q = q[q.name.str.startswith(PREFIX)].assign(short=lambda d: d.name.str[len(PREFIX):])
mfg_subs = sorted(s for s in q.short if s.startswith(MFG + ": "))

wide = db.get(q.series_id.tolist(), label="series_id").rename(columns=dict(zip(q.series_id, q.short)))
wide.index = pd.to_datetime(wide.index)
wide["GDP"] = wide[GVA] + wide[TAX]

# checks: sectors add to GVA, subsectors add to manufacturing (rounding only)
for t in QUARTERS:
    assert abs(wide.loc[t, SECTORS].sum() - wide.loc[t, GVA]) < 5, t
    assert abs(wide.loc[t, mfg_subs].sum() - wide.loc[t, MFG]) < 5, t

lag = wide.shift(4)                       # quarterly index: t-4 = same quarter last year
assert (lag.index[4:] - pd.DateOffset(years=1) == wide.index[:-4]).all()
growth = (wide / lag - 1) * 100
contrib = (wide - lag).div(lag["GDP"], axis=0) * 100
contrib_mfg = (wide - lag).div(lag[MFG], axis=0) * 100
share = wide.div(wide["GDP"], axis=0) * 100


def table(rows, extra_mfg=False):
    t = pd.DataFrame(index=rows)
    for d in QUARTERS:
        t[f"growth {LABELS[d]} (%)"] = growth.loc[d, rows]
    t["share of GDP Q3 2025 (%)"] = share.loc["2025-09-01", rows]
    for d in QUARTERS:
        t[f"contrib {LABELS[d]} (pp)"] = contrib.loc[d, rows]
    if extra_mfg:
        t["contrib to mfg growth Q3 2026 (pp)"] = contrib_mfg.loc["2026-09-01", rows]
    t["level Q3 2026 (IDR bn)"] = wide.loc["2026-09-01", rows]
    return t


sect = table(SECTORS + [GVA, TAX, "GDP"])
sect.index = [s.replace(" Activity", "") for s in sect.index]
mfg = table(mfg_subs + [MFG], extra_mfg=True)
mfg.index = [s.replace(MFG + ": ", "") for s in mfg.index]

# rank sectors and subsectors by Q3 2026 contribution
key = "contrib Q3 2026 (pp)"
sect = pd.concat([sect.iloc[:17].sort_values(key, ascending=False), sect.iloc[17:]])
mfg = pd.concat([mfg.iloc[:-1].sort_values(key, ascending=False), mfg.iloc[-1:]])

with pd.ExcelWriter(OUT / "gdp_contrib_q3.xlsx") as xw:
    sect.round(3).to_excel(xw, sheet_name="sectors")
    mfg.round(3).to_excel(xw, sheet_name="manufacturing")
    note = pd.DataFrame({"note": [__doc__.strip()]})
    note.to_excel(xw, sheet_name="notes", index=False)

pd.set_option("display.width", 250, "display.max_colwidth", 45)
cols = ["growth Q3 2026 (%)", "share of GDP Q3 2025 (%)", "contrib Q3 2026 (pp)",
        "contrib Q2 2026 (pp)", "contrib Q3 2025 (pp)"]
print(sect[cols].round(2).to_string())
print()
print(mfg[cols + ["contrib to mfg growth Q3 2026 (pp)"]].round(2).to_string())
print(f"\nsum of sector contribs + tax = {sect.loc[sect.index[:17], key].sum() + sect.loc[TAX, key]:.3f}"
      f"  vs GDP growth {growth.loc['2026-09-01', 'GDP']:.3f}")
print(f"written {OUT / 'gdp_contrib_q3.xlsx'}")
