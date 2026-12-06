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
    ("CPI, monthly (national, provinces)",       dict(topic="CPI", freq="M"),                    1,   1),
    ("GDP, quarterly (national)",                dict(topic="GDP", freq="Q", level="national"),  3,  36),
    ("GRDP, quarterly (provinces)",              dict(topic="GDP", freq="Q", level="province"),  3,  36),
    ("GDP, annual (national)",                   dict(topic="GDP", freq="A", level="national"), 12,  36),
    ("GRDP, annual (provinces)",                 dict(topic="GDP", freq="A", level="province"), 12,  36),
    ("GRDP, annual (cities, kota only)",                    dict(topic="GDP", freq="A", level="regency"),  12, 150),
    ("Investment realization, quarterly",        dict(topic="Investment", freq="Q"),             3,  30),
    ("Investment realization, annual",           dict(topic="Investment", freq="A"),            12,  30),
    ("Labour force, half-yearly (Sakernas)",     dict(topic="Labour", freq="H"),                 6,  95),
    ("Wages, half-yearly (Sakernas)",            dict(topic="Wages", freq="H"),                  6,  95),
    ("Wages, annual (national by industry)",     dict(topic="Wages", freq="A", level="national"),12, 120),
    ("Informal wages, annual (regencies)",       dict(topic="Wages", freq="A", level="regency"), 12, 180),
    ("Poverty, half-yearly (Mar/Sep)",           dict(topic="Poverty", freq="H"),                6, 107),
    ("Poverty, annual (regencies)",              dict(topic="Poverty", freq="A", level="regency"),12, 31),
    ("Gini, half-yearly (Mar/Sep)",              dict(topic="Inequality", freq="H"),             6, 107),
]

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def period(d: pd.Timestamp, step: int) -> str:
    if step == 12:
        return str(d.year)
    if step == 3:
        return f"Q{(d.month - 1) // 3 + 1} {d.year}"
    return f"{MONTHS[d.month - 1]} {d.year}"


def month_end(d: pd.Timestamp) -> pd.Timestamp:
    return d + pd.offsets.MonthEnd(0)


def select(cat: pd.DataFrame, f: dict) -> pd.DataFrame:
    m = pd.Series(True, index=cat.index)
    for k, v in f.items():
        m &= cat[k] == v
    return cat[m & (cat.n_obs > 0)]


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
        rows.append(dict(label=label, n=len(c), first=c.first_obs.min(), latest=latest,
                         latest_txt=period(latest, step), next_txt=period(nxt, step), due=due,
                         stale=due <= today, at_latest=int(at.sum()), provs=provs,
                         regencies=c.regency.dropna().nunique(), behind=c[~at], step=step))
    ds = pd.DataFrame(rows)

    DOCS.mkdir(exist_ok=True)
    chart(ds, today, DOCS / "coverage.png")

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
            ax.text(start - pd.Timedelta(days=60), i, f"from {r['first']:%Y}", va="center",
                    ha="right", fontsize=7, color=ink2)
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


if __name__ == "__main__":
    main()
