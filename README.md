# Indonesia economic data

A compiled, analysis-ready set of about 23,000 Indonesian statistical series (GDP/GRDP, CPI,
labour force, wages, poverty, inequality, investment), with a small Python library to search and reshape them.
The underlying statistics are published by **BPS (Statistics Indonesia)** and, for investment,
by the **Ministry of Investment (BKPM)**, and compiled here.

```
warehouse/          compiled data (committed)
  catalog.parquet   one row per series: tags + metadata
  catalog.xlsx      same catalog, filterable in Excel
  obs.parquet       long table: series_id, date, value
external/           other inputs (World Bank population)
analysis/           analysis scripts; results in analysis/out/
idstats.py          ingest + query library / CLI
report.py           writes STATUS.md and the charts in docs/
download/           raw .xlsx exports (local only, not in git)
```

| Topic | Series | Coverage |
|---|---|---|
| GDP / GRDP (SNA 2008) | ~13,000 | national + 38 provinces, annual/quarterly, current and constant 2010 prices, 2008 to Q3 2026; total GRDP for ~410 regencies (kabupaten), current and constant 2010 prices, annual 2010 to 2025 and quarterly 2022 to Q2 2026; GRDP by industry for 99 cities (kota), annual 2010 to 2025 |
| Wages | ~1,100 | national by industry/sex/area; province (half-yearly to Aug 2026); informal wages for ~310 regencies |
| CPI (2022=100) | ~500 | national and province, monthly, 2022 to Nov 2026 |
| Labour | ~5,300 | Sakernas labour force survey: labour force, working, unemployed, not in labour force, participation, unemployment and employment rates, by sex, age, education, hours, industry (KBLI 2020/2025), status, urban/rural, for Indonesia and 38 provinces (half-yearly Feb/Aug from 2018, annual, some from 1984); formal/informal labour; open unemployment rate for ~500 regencies and cities (annual, 2014 to 2026); job vacancies, registered applicants and placements, overseas workers, expatriate workers, civil servants, construction workers (annual, by province) |
| Poverty | ~2,300 | poverty rate, poor people, poverty line, P1/P2; national, island groups and provinces (half-yearly Mar/Sep and annual); about 510 regencies (annual) |
| Inequality | 234 | Gini coefficient, total/urban/rural, national and 38 provinces, half-yearly (Mar/Sep) and annual, from 2005 |
| Investment | 433 | BKPM investment realization, foreign (USD mn) and domestic (IDR bn): by sector (KBLI 2020 detail) and by province (38) and island group; quarterly to Q3 2026, annual to 2025 |

See **[STATUS.md](STATUS.md)** for what is current, what is due, and known gaps (`python report.py` regenerates it).

## Quick start
```bash
pip install -r requirements.txt
python idstats.py summary
python idstats.py search wage bali
```

## Analyses
- [`analysis/real_wage_vs_gdppc.py`](analysis/real_wage_vs_gdppc.py): real wages by sector group vs
  real GDP per capita, 2016 to 2025.
- [`analysis/real_wage_by_province.py`](analysis/real_wage_by_province.py): real wages vs real GRDP
  per capita for 32 provinces (population derived from Susenas poverty data).
- [`analysis/gdp_contrib_q3.py`](analysis/gdp_contrib_q3.py): sector contributions to year-on-year
  real GDP growth, Q3 2026.

## Adding data
Rebuilding needs the raw series exports, which are not in the repo.
1. Download the series as .xlsx and save the .xlsx into `download/`. Partial downloads that only
   cover recent periods are fine: they are merged into the existing history.
2. `python idstats.py ingest` to rebuild. This replaces `warehouse/` with what is in `download/`, so keep
   every export you want included there (it refuses to run when the folder is empty). A series found in several files is merged; where
   files disagree on a date, the more recently updated file wins.
3. Browse `warehouse/catalog.xlsx`, or search from Python or the command line.

To add one new export without the other raw files (for example on a fresh clone), use
`python idstats.py add path/to/file.xlsx`. It merges the file into the committed `warehouse/`:
new series are appended, and for a series already there the observations are combined, with
the more recently updated version winning on dates present in both.

## Catalog tags
| column | meaning |
|---|---|
| `topic` | GDP, CPI, Labour, Wages, Poverty, Inequality, Investment |
| `concept` | the series name with topic, geography and presentation tokens removed, so it is comparable across regions (e.g. `GFCF: Buildings`) |
| `level` / `region` / `province` / `regency` | national, island_group, province or regency |
| `freq` | M, Q, H (half-yearly: Feb/Aug for labour, Mar/Sep for poverty and Gini), A |
| `basis` | GDP only: `current` or `constant_2010` |

## Python
```python
import idstats
db = idstats.load()
db.summary()                                        # what is in the warehouse
db.concepts("GDP", freq="Q", level="province")      # comparable concepts
db.search("household", topic="GDP", freq="Q", level="national")
db.panel("GDP", "Gross Domestic Product", freq="A", basis="constant_2010")  # date x province
db.panel("CPI", "Health", freq="M")
db.panel("Inequality", "Gini Coefficient Index", freq="H")  # Gini, date x province
db.search("Unemployment Rate", topic="Labour", level="regency")  # open unemployment by regency
db.panel("Investment", "Foreign", freq="Q")          # FDI realization, date x province
db.get(["Monthly Average Wage"])                     # series ids or exact names -> wide
db.long(db.search(topic="CPI", level="province"))   # tidy long table + metadata
```

## Things to watch
- Units differ within a topic: quarterly provincial GDP is in **IDR mn**, but national GDP is in IDR bn.
  Check the `unit` column before you combine series.
- Investment realization covers approved (licensed) projects and excludes oil and gas upstream and the financial
  sector, so it is not the same as FDI in the balance of payments or GFCF in the national accounts.
- Dates mark the month the period ends (for example, Q1 is `2010-03-01`).
- Annual poverty and Gini series dated `2026-12-01` already hold a 2026 value, which comes from the
  March 2026 survey. Use the half-yearly (`H`) series when the survey round matters.
- The Gini coefficient is stored as a ratio (for example 0.38), although its `unit` column says `%`.
- Labour detail tables (by industry, age, education within provinces) currently end Feb 2026; the Aug 2026
  survey is in for the headline rates only. Most labour tables start in 2015 to 2018 under the current definitions.
- Regency (kabupaten) GRDP is totals only, not by industry. A handful of regencies lack one frequency or price basis at source,
  and the regencies moved to South West Papua in 2022 appear under West Papua in the annual tables.
- 42 series come with no observations (mostly new Papua provinces and casual-worker splits). `n_obs = 0`.
