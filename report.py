"""Data status report: writes STATUS.md and docs/coverage.png from the warehouse.

    python report.py

Run it after every update (after `idstats.py add`), then commit STATUS.md and docs/.
Release lags are approximate BPS / BKPM publication habits, used only to flag
datasets where a newer period has probably been published.
"""
from __future__ import annotations

import datetime as dt
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import idstats

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
N_PROV = 38

# (label, filter, months between periods, days from period end to publication)
DATASETS = [
    ("CPI, monthly (national)",                  dict(topic="CPI", freq="M", level="national"),  1,   1),
    ("CPI, monthly (provinces)",                 dict(topic="CPI", freq="M", level="province"),  1,   1),
    ("CPI, monthly (cities, active series)",     dict(topic="CPI", freq="M", level="city", status="Active"), 1, 1),
    ("GDP, quarterly (national)",                dict(topic="GDP", freq="Q", level="national"),  3,  36),
    ("GRDP, quarterly (provinces)",              dict(topic="GDP", freq="Q", level="province"),  3,  36),
    ("GDP, annual (national)",                   dict(topic="GDP", freq="A", level="national"), 12,  36),
    ("GRDP, annual (provinces)",                 dict(topic="GDP", freq="A", level="province"), 12,  36),
    ("GRDP, quarterly (regencies, totals)",      dict(topic="GDP", freq="Q", level="regency"),   3, 100),
    ("GRDP, annual (regencies and cities)",      dict(topic="GDP", freq="A", level="regency"),  12, 150),
    ("Investment realization, quarterly",        dict(topic="Investment", freq="Q"),             3,  30),
    ("Investment realization, annual",           dict(topic="Investment", freq="A"),            12,  30),
    ("Labour force, half-yearly (Sakernas)",     dict(topic="Labour", freq="H"),                 6,  95),
    ("Labour market, annual (all levels)",      dict(topic="Labour", freq="A"),                12, 120),
    ("Unemployment rate, annual (regencies)",    dict(topic="Labour", freq="A", level="regency"),12, 120),
    ("Wages, half-yearly (Sakernas)",            dict(topic="Wages", freq="H"),                  6,  95),
    ("Wages, annual (national by industry)",     dict(topic="Wages", freq="A", level="national"),12, 120),
    ("Informal wages, annual (regencies)",       dict(topic="Wages", freq="A", level="regency"), 12, 180),
    ("Poverty, half-yearly (Mar/Sep)",           dict(topic="Poverty", freq="H"),                6, 107),
    ("Poverty, annual (regencies)",              dict(topic="Poverty", freq="A", level="regency"),12, 31),
    ("Gini, half-yearly (Mar/Sep)",              dict(topic="Inequality", freq="H"),             6, 107),
    ("Population (BPS projections to 2050)",     dict(topic="Population", freq="A", level="province"), 12, 180),
    ("Household spending per capita (Susenas)",  dict(topic="Spending", freq="A"),               12, 180),
    ("Regional government finance, annual",      dict(topic="Regional finance", freq="A"),      12, 270),
    ("Bank loans and deposits, monthly",         dict(topic="Banking", freq="M"),                1,  45),
    ("Exports/imports by province, monthly",     dict(topic="Trade", freq="M"),                  1,  45),
    ("Farmers' terms of trade, monthly",         dict(topic="Terms of trade", freq="M"),         1,   5),
    ("Interest and exchange rates, monthly",     dict(topic="Monetary", freq="M", status="Active"), 1, 5),
    ("Balance of payments, quarterly",           dict(topic="BoP", freq="Q"),                    3,  50),
    ("Central government budget, monthly",       dict(topic="Fiscal", freq="M", status="Active"), 1, 30),
    ("Sector output, monthly",                   dict(topic="Sector output", freq="M", status="Active"), 1, 45),
]


def _y(v: float) -> str:
    """Years: one decimal below 10, whole years above."""
    return f"{v:.1f}" if v < 10 else f"{v:.0f}"


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def period(d: pd.Timestamp, step: int) -> str:
    if step == 12:
        return str(d.year)
    if step == 3 and d.month % 3 == 0:
        return f"Q{(d.month - 1) // 3 + 1} {d.year}"
    return f"{MONTHS[d.month - 1]} {d.year}"


def month_end(d: pd.Timestamp) -> pd.Timestamp:
    return d + pd.offsets.MonthEnd(0)


def select(cat: pd.DataFrame, f: dict) -> pd.DataFrame:
    m = pd.Series(True, index=cat.index)
    for k, v in f.items():
        m &= v(cat[k]) if callable(v) else cat[k] == v
    return cat[m & (cat.n_obs > 0)]


def lengths(c: pd.DataFrame, step: int) -> pd.DataFrame:
    """Per series: span in years (first to last period, inclusive) and whether any period is missing."""
    if step == 12:
        periods = c.last_obs.dt.year - c.first_obs.dt.year + 1
    else:
        months = (c.last_obs.dt.year - c.first_obs.dt.year) * 12 + c.last_obs.dt.month - c.first_obs.dt.month
        periods = months // step + 1
    return pd.DataFrame({"years": periods * step / 12, "periods": periods, "n_obs": c.n_obs,
                         "gaps": c.n_obs < periods}, index=c.index)


# headline series: (label, exact name, freq)
HEADLINES = [
    ("Real GDP (2010 prices), quarterly", "Gross Domestic Product: SNA 2008: 2010p", "Q"),
    ("Real GDP (2010 prices), annual", "Gross Domestic Product: SNA 2008: 2010p: Annual", "A"),
    ("Consumer price index", "Consumer Price Index", "M"),
    ("Poverty rate (March)", "Percentage of Poor People: Indonesia", "A"),
    ("Gini coefficient, half-yearly", "Gini Coefficient Index: Indonesia", "H"),
    ("Unemployment rate, half-yearly", "Unemployment Rate: Semiannually", "H"),
    ("Labour force participation rate", "Labour Force Participation Rate: Semiannually", "H"),
    ("Employment (number working), annual", "Employment", "A"),
    ("Average net wage, half-yearly", "Average Monthly Net Wage: Semiannually", "H"),
    ("Average net wage, quarterly", "Average Monthly Net Wage: Quarterly", "Q"),
    ("FDI realization (USD mn)", "Investment Realization: Foreign: USD", "Q"),
    ("Domestic investment realization (IDR bn)", "Investment Realization: Domestic: Value", "Q"),
    ("BI policy rate (month end)", "Policy Rate: Month End: Indonesia: BI-Rate", "M"),
    ("Current account (BPM6)", "Balance of Payments: IMF BPM6: Current Account", "Q"),
    ("Industrial production index (2010=100)", "Industrial Production Index (IPI): 2010=100", "M"),
    ("Foreign visitor arrivals", "Visitors Arrivals: Total", "M"),
]


def git(*args) -> str:
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""


def main(today: dt.date | None = None) -> None:
    today = pd.Timestamp(today or dt.date.today())
    db = idstats.load()
    cat = db.catalog

    rows = []
    for label, f, step, lag in DATASETS:
        c = select(cat, f)
        latest = c.last_obs.max()
        nxt = latest + pd.DateOffset(months=step)
        due = month_end(nxt) + pd.Timedelta(days=lag)
        # annual series are dated inconsistently (Aug or Dec of the same year): compare years
        at = (c.last_obs.dt.year == latest.year) if step == 12 else (c.last_obs == latest)
        provs = c.province.dropna().nunique()
        ln = lengths(c, step)
        rows.append(dict(label=label, n=len(c), first=c.first_obs.min(), latest=latest, len=ln,
                         latest_txt=period(latest, step), next_txt=period(nxt, step), due=due,
                         stale=due <= today, at_latest=int(at.sum()), provs=provs,
                         regencies=c.regency.dropna().nunique(), behind=c[~at], step=step))
    ds = pd.DataFrame(rows)

    DOCS.mkdir(exist_ok=True)
    chart(ds, today, DOCS / "coverage.png")
    length_chart(ds, DOCS / "series_length.png")

    # ------------------------------------------------------------------ markdown
    n_due = int(ds.stale.sum())
    head = git("log", "-1", "--format=%h %ad", "--date=short")
    L = []
    L.append("# Data status\n")
    L.append(f"Generated {today:%d %b %Y} from commit `{head}` by `python report.py`.\n")
    L.append("| | |\n|---|---|")
    L.append(f"| Series | {len(cat):,} ({(cat.n_obs == 0).sum()} without observations) |")
    L.append(f"| Observations | {len(db.obs):,} |")
    L.append(f"| Topics | {', '.join(sorted(cat.topic.unique()))} |")
    L.append(f"| Latest source update | {cat.last_update.max():%d %b %Y} |")
    verdict = ("All datasets are up to date." if n_due == 0 else
               f"**{n_due} dataset(s) probably have a newer period published** (marked below).")
    L.append(f"| Freshness | {verdict} |\n")

    L.append("## Freshness\n")
    L.append("Next release dates are estimates from usual publication lags, not an official calendar.\n")
    L.append("| Dataset | Latest period | Next period | Expected about | Status |")
    L.append("|---|---|---|---|---|")
    for r in ds.itertuples():
        status = "⚠️ Probably out, update" if r.stale else "✅ Up to date"
        L.append(f"| {r.label} | {r.latest_txt} | {r.next_txt} | {r.due:%b %Y} | {status} |")
    L.append("\n![Coverage by dataset](docs/coverage.png)\n")

    L.append("## How long are the series\n")
    L.append("Length is the span from a series' first to its last period. *Typical* is the median series; "
             "*Gaps* counts series with missing periods inside that span. Per-series start, end and "
             "number of observations are in `warehouse/catalog.xlsx` (`first_obs`, `last_obs`, `n_obs`).\n")
    L.append("| Dataset | Series | Earliest start | Typical length | Shortest – longest | "
             "Obs per series (typical) | ≥ 10 years | With gaps |")
    L.append("|---|---:|---|---:|---:|---:|---:|---:|")
    for r in ds.itertuples():
        ln, c = r.len, select(cat, next(f for lab, f, _, _ in DATASETS if lab == r.label))
        med = ln.years.median()
        span = period(c.first_obs.min(), r.step)
        L.append(f"| {r.label} | {r.n:,} | {span} | {_y(med)} yrs | "
                 f"{_y(ln.years.min())} – {_y(ln.years.max())} yrs | {ln.n_obs.median():.0f} | "
                 f"{(ln.years >= 10).mean():.0%} | {int(ln.gaps.sum()):,} |")
    L.append("\n![Series length by dataset](docs/series_length.png)\n")

    L.append("### Headline series\n")
    L.append("| Series | Frequency | From | To | Length | Observations |\n|---|---|---|---|---:|---:|")
    fq = {"M": ("Monthly", 1), "Q": ("Quarterly", 3), "H": ("Half-yearly", 6), "A": ("Annual", 12)}
    for lab, name, f in HEADLINES:
        x = cat[(cat.name == name) & (cat.freq == f) & (cat.n_obs > 0)]
        if x.empty:
            continue
        fname, step = fq[f]
        yrs = lengths(x.iloc[:1], step).years.iloc[0]
        x = x.iloc[0]
        L.append(f"| {lab} | {fname} | {period(x.first_obs, step)} | {period(x.last_obs, step)} | "
                 f"{yrs:.0f} yrs | {x.n_obs} |")
    L.append("")

    L.append("## Coverage\n")
    L.append("*Complete* is the share of series that reach the latest period. "
             "Lower shares usually mean discontinued breakdowns or new provinces with short histories.\n")
    L.append("| Dataset | Series | From | Provinces | Regencies/cities | Complete |")
    L.append("|---|---:|---|---:|---:|---:|")
    for r in ds.itertuples():
        pv = f"{r.provs}/{N_PROV}" if r.provs else "–"
        rg = f"{r.regencies:,}" if r.regencies else "–"
        L.append(f"| {r.label} | {r.n:,} | {period(r.first, r.step)} | {pv} | {rg} | "
                 f"{r.at_latest / r.n:.0%} |")

    L.append("\n## Series behind the latest period\n")
    L.append("Sub-annual series groups that stop before their dataset's latest period, largest first. "
             "A national or provincial group one period behind means the update missed it, or the "
             "source has not yet published that breakdown.\n")
    L.append("| Dataset | Series group | Series | Last period |\n|---|---|---:|---|")
    for r in ds.itertuples():
        b = r.behind
        if r.step == 12 or b.empty:
            continue
        g = (b.assign(g=b.name.str.replace(r"^\(DC\)\s*", "", regex=True).str.split(":").str[:3]
                      .str.join(":").str.strip())
             .groupby("g").agg(n=("series_id", "size"), last=("last_obs", "max"))
             .sort_values("n", ascending=False).head(5))
        for k, gr in g.iterrows():
            L.append(f"| {r.label} | {k} | {gr.n} | {period(gr['last'], r.step)} |")

    L.append("\n## Series by topic\n")
    t = (cat.groupby("topic").agg(series=("series_id", "size"), first=("first_obs", "min"),
                                  last=("last_obs", "max"))
         .sort_values("series", ascending=False))
    t["empty"] = (cat.n_obs == 0).groupby(cat.topic).sum().reindex(t.index).astype(int)
    L.append("| Topic | Series | Without data | First | Last |\n|---|---:|---:|---|---|")
    for k, r in t.iterrows():
        L.append(f"| {k} | {r.series:,} | {r['empty']} | {r['first']:%Y} | {r['last']:%b %Y} |")

    empty = cat[cat.n_obs == 0]
    if len(empty):
        L.append("\n## Data gaps\n")
        L.append(f"{len(empty)} series have no observations. By topic: "
                 + ", ".join(f"{k} {v}" for k, v in empty.topic.value_counts().items()) + ".\n")
        L.append("<details><summary>List</summary>\n")
        for n in sorted(empty.name)[:200]:
            L.append(f"- {n}")
        L.append("\n</details>\n")

    L.append("## Analyses\n")
    L.append("| Script | Output last written |\n|---|---|")
    for s in sorted((ROOT / "analysis").glob("*.py")):
        outs = list((ROOT / "analysis" / "out").glob(s.stem + ".*"))
        when = max(dt.datetime.fromtimestamp(o.stat().st_mtime) for o in outs) if outs else None
        L.append(f"| [`{s.name}`](analysis/{s.name}) | {when:%d %b %Y} |" if when else
                 f"| [`{s.name}`](analysis/{s.name}) | not run |")

    log = git("log", "-8", "--format=%ad|%s", "--date=short")
    if log:
        L.append("\n## Recent changes\n")
        L.append("| Date | Change |\n|---|---|")
        for line in log.splitlines():
            d, s = line.split("|", 1)
            L.append(f"| {d} | {s} |")

    L.append("\n## How to update\n")
    L.append("1. Download the stale series as .xlsx into `download/`.\n"
             "2. `python idstats.py add download/<file>.xlsx` for each file.\n"
             "3. Re-run the scripts in `analysis/`, then `python report.py`.\n"
             "4. Commit and push.")
    (ROOT / "STATUS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"STATUS.md written: {len(ds)} datasets, {n_due} probably due for update")


def chart(ds: pd.DataFrame, today: pd.Timestamp, path: Path) -> None:
    ink, ink2, grid = "#191919", "#666666", "#e6e6e6"
    blue, warn = "#257de0", "#f18a59"  # series-1; status 'serious' for stale rows
    d = ds.iloc[::-1].reset_index(drop=True)
    start = pd.Timestamp("2000-01-01")
    fig, ax = plt.subplots(figsize=(10, 0.42 * len(d) + 1.3), dpi=150)
    for i, r in d.iterrows():
        x0 = max(r["first"], start)
        ax.barh(i, (r.latest - x0).days, left=x0, height=0.45,
                color=warn if r.stale else blue, edgecolor="none")
        ax.text(max(r.latest, today) + pd.Timedelta(days=80), i, r.latest_txt + ("  update due" if r.stale else ""),
                va="center", fontsize=8, color=ink2)
        if r["first"] < start:
            ax.text(start + pd.Timedelta(days=60), i, f"from {r['first']:%Y}", va="center",
                    ha="left", fontsize=7, color="white")
    ax.axvline(today, color=ink, lw=1)
    ax.text(today, len(d) - 0.4, " today", fontsize=8, color=ink, va="bottom")
    ax.set_yticks(range(len(d)), d.label, fontsize=8.5, color=ink)
    ax.set_xlim(start - pd.Timedelta(days=1100), today + pd.Timedelta(days=1500))
    ax.set_ylim(-0.6, len(d) - 0.1)
    ax.grid(axis="x", color=grid, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(grid)
    ax.tick_params(axis="x", colors=ink2, labelsize=8)
    ax.tick_params(axis="y", length=0)
    ax.set_title("Coverage by dataset: first to latest period", loc="left", fontsize=11, color=ink)
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def length_chart(ds: pd.DataFrame, path: Path) -> None:
    """Range of series lengths per dataset: thin line min-max, bar 25th-75th percentile, tick median."""
    ink, ink2, grid, blue, pale = "#191919", "#666666", "#e6e6e6", "#257de0", "#9dc8f7"
    d = ds.iloc[::-1].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(10, 0.42 * len(d) + 1.5), dpi=150)
    for i, r in d.iterrows():
        y = r.len.years
        q1, med, q3 = y.quantile([0.25, 0.5, 0.75])
        ax.plot([y.min(), y.max()], [i, i], color=pale, lw=2, solid_capstyle="round", zorder=1)
        ax.barh(i, max(q3 - q1, 0.15), left=q1, height=0.45, color=blue, edgecolor="none", zorder=2)
        ax.plot([med, med], [i - 0.3, i + 0.3], color=ink, lw=2, zorder=3)
        ax.text(y.max() + 0.6, i, f"median {_y(med)} yrs", va="center", fontsize=8, color=ink2)
    ax.set_yticks(range(len(d)), d.label, fontsize=8.5, color=ink)
    ax.set_xlabel("Series length, years", fontsize=8.5, color=ink2)
    ax.set_xlim(0, max(r.len.years.max() for r in d.itertuples()) + 9)
    ax.set_ylim(-0.6, len(d) - 0.4)
    ax.grid(axis="x", color=grid, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(grid)
    ax.tick_params(axis="x", colors=ink2, labelsize=8)
    ax.tick_params(axis="y", length=0)
    ax.set_title("How long the series are: range (light), middle half of series (bar), median (tick)",
                 loc="left", fontsize=10.5, color=ink)
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
