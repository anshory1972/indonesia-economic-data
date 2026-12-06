# Indonesia economic data

A compiled, analysis-ready set of about 65,000 Indonesian statistical series (GDP/GRDP, CPI,
labour force, wages, poverty, inequality, population, household spending, regional government finance,
banking, trade, investment, monetary, balance of payments, central government budget and sector output),
with a small Python library to search and reshape them.
The underlying statistics are published by **BPS (Statistics Indonesia)**, **Bank Indonesia**, the
**Ministry of Finance**, the **Financial Services Authority (OJK)** and the **Ministry of Investment (BKPM)**,
and compiled here.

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
| CPI | ~6,200 | national and province (2022=100), monthly, 2022 to Nov 2026; about 150 cities and regencies (level `city`), by expenditure group, monthly, with older bases (1996, 2002, 2007, 2012, 2018) back to 1985 where published |
| Labour | ~5,300 | Sakernas labour force survey: labour force, working, unemployed, not in labour force, participation, unemployment and employment rates, by sex, age, education, hours, industry (KBLI 2020/2025), status, urban/rural, for Indonesia and 38 provinces (half-yearly Feb/Aug from 2018, annual, some from 1984); formal/informal labour; open unemployment rate for ~500 regencies and cities (annual, 2014 to 2026); job vacancies, registered applicants and placements, overseas workers, expatriate workers, civil servants, construction workers (annual, by province) |
| Poverty | ~2,300 | poverty rate, poor people, poverty line, P1/P2; national, island groups and provinces (half-yearly Mar/Sep and annual); about 510 regencies (annual) |
| Inequality | 234 | Gini coefficient, total/urban/rural, national and 38 provinces, half-yearly (Mar/Sep) and annual, from 2005 |
| Population | ~2,400 | BPS population projections by province (1980 to 2050) and regency; density, dependency ratio, fertility, life expectancy; working-age population |
| Household spending | ~3,300 | Susenas average monthly expenditure per capita, food and non-food items, national and province, annual from 2000 |
| Regional finance | ~17,600 | realized receipts, expenditure and financing of provincial and regency/city governments, annual from 2004 |
| Banking | ~1,550 | commercial and rural bank loans, deposits and NPLs, national and by province, monthly from 1993 |
| Trade | 601 | exports and imports by province (value and volume), monthly from 2007 |
| Terms of trade | ~350 | farmers' and fishers' terms of trade (NTP/NTN) and price indices, national and province, monthly |
| Monetary | 259 | BI policy rate, BI facility rates, interbank rates, deposit, saving and lending rates, rupiah exchange rates, monthly (some daily) from 1986 |
| BoP | 478 | balance of payments (BPM6), monthly, quarterly and annual from 2010 |
| Fiscal | 326 | central government budget realization: revenue, expenditure, financing, deficit; monthly year-to-date from 2014 and annual |
| Sector output | 734 | industrial production index, electricity, paddy/maize/soybean/cassava production, foreign visitor arrivals |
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
| `topic` | GDP, CPI, Labour, Wages, Poverty, Inequality, Population, Spending, Regional finance, Banking, Trade, Terms of trade, Monetary, BoP, Fiscal, Sector output, Investment |
| `concept` | the series name with topic, geography and presentation tokens removed, so it is comparable across regions (e.g. `GFCF: Buildings`) |
| `level` / `region` / `province` / `regency` | national, island_group, province, regency, or city (CPI cities; `regency` is the regency the city lies in, see `external/cpi_cities.csv`) |
| `freq` | D, M, Q, H (half-yearly: Feb/Aug for labour, Mar/Sep for poverty and Gini), A |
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
db.search("General", topic="CPI", level="city")     # headline CPI for each city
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
  survey is in for the headline rates only. Many labour series go back to 1976 to 1986; detailed breakdowns
  (KBLI 2020 industries, new provinces) are shorter.
- Regency (kabupaten) GRDP is totals only, not by industry. A handful of regencies lack one frequency or price basis at source,
  and the regencies moved to South West Papua in 2022 appear under West Papua in the annual tables.
- City CPI exists in several base years (1996=100 to 2022=100); the base is in the `unit` column. Series under
  older bases are discontinued, so filter on `status == "Active"` for current data.
- Provincial population series are BPS projections and run to 2050.
- A few regency names in the source regional-finance tables carry the wrong province (Minahasa, Sangihe,
  Talaud, North Bolaang Mongondow, Parigi Moutong); the catalog corrects these.
- The human development index (HDI) and its components are not in this set below the national level.
- About 590 series come with no observations (mostly new Papua provinces, casual-worker splits and
  discontinued breakdowns). `n_obs = 0`.
