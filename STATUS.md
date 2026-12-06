# Data status

Generated 06 Dec 2026 from commit `f9e4631 2026-12-06` by `python report.py`.

| | |
|---|---|
| Series | 65,267 (592 without observations) |
| Observations | 1,830,811 |
| Topics | Banking, BoP, CPI, Fiscal, GDP, Inequality, Investment, Labour, Monetary, Population, Poverty, Regional finance, Sector output, Spending, Terms of trade, Trade, Wages |
| Latest source update | 05 Dec 2026 |
| Freshness | All datasets are up to date. |

## Freshness

Next release dates are estimates from usual publication lags, not an official calendar.

| Dataset | Latest period | Next period | Expected about | Status |
|---|---|---|---|---|
| CPI, monthly (national) | Nov 2026 | Dec 2026 | Jan 2027 | ✅ Up to date |
| CPI, monthly (provinces) | Nov 2026 | Dec 2026 | Jan 2027 | ✅ Up to date |
| CPI, monthly (cities, active series) | Nov 2026 | Dec 2026 | Jan 2027 | ✅ Up to date |
| GDP, quarterly (national) | Q3 2026 | Q4 2026 | Feb 2027 | ✅ Up to date |
| GRDP, quarterly (provinces) | Q3 2026 | Q4 2026 | Feb 2027 | ✅ Up to date |
| GDP, annual (national) | 2025 | 2026 | Feb 2027 | ✅ Up to date |
| GRDP, annual (provinces) | 2025 | 2026 | Feb 2027 | ✅ Up to date |
| GRDP, quarterly (regencies, totals) | Q2 2026 | Q3 2026 | Jan 2027 | ✅ Up to date |
| GRDP, annual (regencies and cities) | 2025 | 2026 | May 2027 | ✅ Up to date |
| Investment realization, quarterly | Q3 2026 | Q4 2026 | Jan 2027 | ✅ Up to date |
| Investment realization, annual | 2025 | 2026 | Jan 2027 | ✅ Up to date |
| Labour force, half-yearly (Sakernas) | Aug 2026 | Feb 2027 | Jun 2027 | ✅ Up to date |
| Labour market, annual (all levels) | 2026 | 2027 | Apr 2028 | ✅ Up to date |
| Unemployment rate, annual (regencies) | 2026 | 2027 | Apr 2028 | ✅ Up to date |
| Wages, half-yearly (Sakernas) | Aug 2026 | Feb 2027 | Jun 2027 | ✅ Up to date |
| Wages, annual (national by industry) | 2026 | 2027 | Apr 2028 | ✅ Up to date |
| Informal wages, annual (regencies) | 2025 | 2026 | Jun 2027 | ✅ Up to date |
| Poverty, half-yearly (Mar/Sep) | Mar 2026 | Sep 2026 | Jan 2027 | ✅ Up to date |
| Poverty, annual (regencies) | 2025 | 2026 | Jan 2027 | ✅ Up to date |
| Gini, half-yearly (Mar/Sep) | Mar 2026 | Sep 2026 | Jan 2027 | ✅ Up to date |
| Population (BPS projections to 2050) | 2050 | 2051 | Jun 2052 | ✅ Up to date |
| Household spending per capita (Susenas) | 2026 | 2027 | Jun 2028 | ✅ Up to date |
| Regional government finance, annual | 2026 | 2027 | Sep 2028 | ✅ Up to date |
| Bank loans and deposits, monthly | Oct 2026 | Nov 2026 | Jan 2027 | ✅ Up to date |
| Exports/imports by province, monthly | Oct 2026 | Nov 2026 | Jan 2027 | ✅ Up to date |
| Farmers' terms of trade, monthly | Nov 2026 | Dec 2026 | Jan 2027 | ✅ Up to date |
| Interest and exchange rates, monthly | Nov 2026 | Dec 2026 | Jan 2027 | ✅ Up to date |
| Balance of payments, quarterly | Q3 2026 | Q4 2026 | Feb 2027 | ✅ Up to date |
| Central government budget, monthly | Oct 2026 | Nov 2026 | Dec 2026 | ✅ Up to date |
| Sector output, monthly | Dec 2026 | Jan 2027 | Mar 2027 | ✅ Up to date |

![Coverage by dataset](docs/coverage.png)

## How long are the series

Length is the span from a series' first to its last period. *Typical* is the median series; *Gaps* counts series with missing periods inside that span. Per-series start, end and number of observations are in `warehouse/catalog.xlsx` (`first_obs`, `last_obs`, `n_obs`).

| Dataset | Series | Earliest start | Typical length | Shortest – longest | Obs per series (typical) | ≥ 10 years | With gaps |
|---|---:|---|---:|---:|---:|---:|---:|
| CPI, monthly (national) | 60 | Jan 2022 | 3.9 yrs | 3.9 – 4.9 yrs | 47 | 0% | 0 |
| CPI, monthly (provinces) | 456 | Jan 2022 | 3.9 yrs | 3.9 – 4.9 yrs | 47 | 0% | 12 |
| CPI, monthly (cities, active series) | 3,365 | Jan 2023 | 3.9 yrs | 3.9 – 3.9 yrs | 47 | 0% | 0 |
| GDP, quarterly (national) | 96 | Q1 2008 | 19 yrs | 17 – 19 yrs | 75 | 100% | 0 |
| GRDP, quarterly (provinces) | 1,896 | Q1 2010 | 17 yrs | 2.8 – 17 yrs | 67 | 90% | 0 |
| GDP, annual (national) | 102 | 2008 | 18 yrs | 16 – 18 yrs | 18 | 100% | 0 |
| GRDP, annual (provinces) | 5,793 | 2010 | 16 yrs | 2.0 – 16 yrs | 16 | 90% | 41 |
| GRDP, quarterly (regencies, totals) | 798 | Q1 2022 | 4.5 yrs | 4.5 – 4.5 yrs | 18 | 0% | 0 |
| GRDP, annual (regencies and cities) | 4,313 | 2010 | 16 yrs | 6.0 – 16 yrs | 16 | 100% | 0 |
| Investment realization, quarterly | 304 | Q4 1981 | 36 yrs | 0.2 – 45 yrs | 102 | 96% | 274 |
| Investment realization, annual | 129 | 1990 | 36 yrs | 3.0 – 36 yrs | 34 | 94% | 59 |
| Labour force, half-yearly (Sakernas) | 6,942 | Aug 1986 | 20 yrs | 0.5 – 40 yrs | 40 | 60% | 332 |
| Labour market, annual (all levels) | 2,026 | 1976 | 9.0 yrs | 1.0 – 47 yrs | 9 | 46% | 645 |
| Unemployment rate, annual (regencies) | 502 | 2000 | 16 yrs | 1.0 – 27 yrs | 16 | 65% | 397 |
| Wages, half-yearly (Sakernas) | 116 | Feb 2008 | 17 yrs | 1.5 – 19 yrs | 34 | 90% | 0 |
| Wages, annual (national by industry) | 406 | 1980 | 11 yrs | 7.0 – 36 yrs | 11 | 97% | 85 |
| Informal wages, annual (regencies) | 2,043 | 1991 | 7.0 yrs | 1.0 – 11 yrs | 7 | 0% | 606 |
| Poverty, half-yearly (Mar/Sep) | 57 | Mar 2011 | 10 yrs | 10 – 16 yrs | 20 | 100% | 57 |
| Poverty, annual (regencies) | 2,031 | 2005 | 21 yrs | 1.0 – 21 yrs | 21 | 98% | 26 |
| Gini, half-yearly (Mar/Sep) | 116 | Mar 2011 | 16 yrs | 2.5 – 16 yrs | 30 | 90% | 104 |
| Population (BPS projections to 2050) | 1,734 | 1980 | 51 yrs | 36 – 71 yrs | 51 | 100% | 0 |
| Household spending per capita (Susenas) | 3,314 | 2000 | 10 yrs | 1.0 – 26 yrs | 10 | 51% | 174 |
| Regional government finance, annual | 17,256 | 2004 | 16 yrs | 1.0 – 23 yrs | 16 | 76% | 2,345 |
| Bank loans and deposits, monthly | 1,552 | Jun 1993 | 3.8 yrs | 0.3 – 30 yrs | 45 | 40% | 311 |
| Exports/imports by province, monthly | 597 | Jan 2007 | 8.8 yrs | 0.1 – 20 yrs | 94 | 50% | 279 |
| Farmers' terms of trade, monthly | 350 | Jan 2018 | 7.9 yrs | 2.9 – 8.9 yrs | 95 | 0% | 0 |
| Interest and exchange rates, monthly | 204 | Jan 1986 | 15 yrs | 1.8 – 41 yrs | 182 | 94% | 30 |
| Balance of payments, quarterly | 183 | Q1 2010 | 17 yrs | 4.0 – 17 yrs | 67 | 97% | 11 |
| Central government budget, monthly | 110 | Jan 2014 | 9.8 yrs | 3.0 – 13 yrs | 110 | 47% | 98 |
| Sector output, monthly | 107 | Jan 1979 | 9.8 yrs | 2.0 – 48 yrs | 118 | 25% | 7 |

![Series length by dataset](docs/series_length.png)

### Headline series

| Series | Frequency | From | To | Length | Observations |
|---|---|---|---|---:|---:|
| Real GDP (2010 prices), quarterly | Quarterly | Q1 2010 | Q3 2026 | 17 yrs | 67 |
| Real GDP (2010 prices), annual | Annual | 2010 | 2025 | 16 yrs | 16 |
| Consumer price index | Monthly | Jan 2022 | Nov 2026 | 5 yrs | 59 |
| Poverty rate (March) | Annual | 1970 | 2026 | 57 yrs | 39 |
| Gini coefficient, half-yearly | Half-yearly | Mar 2011 | Mar 2026 | 16 yrs | 30 |
| Unemployment rate, half-yearly | Half-yearly | Feb 2005 | Aug 2026 | 22 yrs | 44 |
| Labour force participation rate | Half-yearly | Feb 2005 | Aug 2026 | 22 yrs | 44 |
| Employment (number working), annual | Annual | 1984 | 2026 | 43 yrs | 43 |
| Average net wage, half-yearly | Half-yearly | Feb 2008 | Aug 2026 | 19 yrs | 38 |
| Average net wage, quarterly | Quarterly | Feb 2013 | Aug 2026 | 14 yrs | 33 |
| FDI realization (USD mn) | Quarterly | Q1 1990 | Q3 2026 | 37 yrs | 147 |
| Domestic investment realization (IDR bn) | Quarterly | Q1 1990 | Q3 2026 | 37 yrs | 147 |
| BI policy rate (month end) | Monthly | Jun 2015 | Nov 2026 | 12 yrs | 138 |
| Current account (BPM6) | Quarterly | Q1 2010 | Q3 2026 | 17 yrs | 67 |
| Industrial production index (2010=100) | Monthly | Jan 2010 | Sep 2026 | 17 yrs | 201 |
| Foreign visitor arrivals | Monthly | Jan 1979 | Oct 2026 | 48 yrs | 574 |

## Coverage

*Complete* is the share of series that reach the latest period. Lower shares usually mean discontinued breakdowns or new provinces with short histories.

| Dataset | Series | From | Provinces | Regencies/cities | Complete |
|---|---:|---|---:|---:|---:|
| CPI, monthly (national) | 60 | Jan 2022 | – | – | 100% |
| CPI, monthly (provinces) | 456 | Jan 2022 | 38/38 | – | 100% |
| CPI, monthly (cities, active series) | 3,365 | Jan 2023 | 34/38 | 149 | 100% |
| GDP, quarterly (national) | 96 | Q1 2008 | – | – | 100% |
| GRDP, quarterly (provinces) | 1,896 | Q1 2010 | 38/38 | – | 96% |
| GDP, annual (national) | 102 | 2008 | – | – | 100% |
| GRDP, annual (provinces) | 5,793 | 2010 | 38/38 | – | 98% |
| GRDP, quarterly (regencies, totals) | 798 | Q1 2022 | 38/38 | 399 | 100% |
| GRDP, annual (regencies and cities) | 4,313 | 2010 | 38/38 | 499 | 100% |
| Investment realization, quarterly | 304 | Q4 1981 | 38/38 | – | 97% |
| Investment realization, annual | 129 | 1990 | 38/38 | – | 99% |
| Labour force, half-yearly (Sakernas) | 6,942 | Aug 1986 | 38/38 | – | 0% |
| Labour market, annual (all levels) | 2,026 | 1976 | 38/38 | 501 | 11% |
| Unemployment rate, annual (regencies) | 502 | 2000 | 38/38 | 501 | 29% |
| Wages, half-yearly (Sakernas) | 116 | Feb 2008 | 38/38 | – | 34% |
| Wages, annual (national by industry) | 406 | 1980 | – | – | 0% |
| Informal wages, annual (regencies) | 2,043 | 1991 | 25/38 | 379 | 64% |
| Poverty, half-yearly (Mar/Sep) | 57 | Mar 2011 | – | – | 100% |
| Poverty, annual (regencies) | 2,031 | 2005 | 34/38 | 517 | 99% |
| Gini, half-yearly (Mar/Sep) | 116 | Mar 2011 | 38/38 | – | 100% |
| Population (BPS projections to 2050) | 1,734 | 1980 | 34/38 | – | 100% |
| Household spending per capita (Susenas) | 3,314 | 2000 | 38/38 | – | 3% |
| Regional government finance, annual | 17,256 | 2004 | 34/38 | 492 | 53% |
| Bank loans and deposits, monthly | 1,552 | Jun 1993 | 34/38 | – | 0% |
| Exports/imports by province, monthly | 597 | Jan 2007 | 37/38 | – | 26% |
| Farmers' terms of trade, monthly | 350 | Jan 2018 | 38/38 | – | 100% |
| Interest and exchange rates, monthly | 204 | Jan 1986 | – | – | 71% |
| Balance of payments, quarterly | 183 | Q1 2010 | – | – | 97% |
| Central government budget, monthly | 110 | Jan 2014 | – | – | 53% |
| Sector output, monthly | 107 | Jan 1979 | 38/38 | – | 36% |

## Series behind the latest period

Sub-annual series groups that stop before their dataset's latest period, largest first. A national or provincial group one period behind means the update missed it, or the source has not yet published that breakdown.

| Dataset | Series group | Series | Last period |
|---|---|---:|---|
| GRDP, quarterly (provinces) | Gross Domestic Product: SNA 2008: 2010p | 36 | Q1 2026 |
| GRDP, quarterly (provinces) | Gross Domestic Product: SNA 2008: Quarterly | 36 | Q1 2026 |
| Investment realization, quarterly | Investment Realization: Foreign: Tertiary Sector | 4 | Q4 2025 |
| Investment realization, quarterly | Investment Realization: Domestic: Tertiary Sector | 2 | Q1 2020 |
| Investment realization, quarterly | Investment Realization: Domestic: Papua | 1 | Q2 2026 |
| Investment realization, quarterly | Investment Realization: Foreign: Papua | 1 | Q1 2009 |
| Labour force, half-yearly (Sakernas) | Labour Force: 15 Years and Over: Working | 1105 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Working: Semiannually | 358 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Urban: Working | 337 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Rural: Working | 328 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Urban: Semiannually | 275 | Feb 2026 |
| Wages, half-yearly (Sakernas) | Average Monthly Net Wage: Semiannually: Urban | 39 | Aug 2024 |
| Wages, half-yearly (Sakernas) | Monthly Net Wage: Semiannually: Rural | 38 | Aug 2024 |
| Bank loans and deposits, monthly | Commercial Banks: Third Party Fund: Time Deposit | 72 | Sep 2026 |
| Bank loans and deposits, monthly | Commercial Banks: Third Party Fund: Saving Deposit | 72 | Sep 2026 |
| Bank loans and deposits, monthly | Commercial Banks: Third Party Fund: Demand Deposit | 72 | Sep 2026 |
| Bank loans and deposits, monthly | Commercial Banks: Credit Interest Rate: Rupiah | 52 | Sep 2026 |
| Bank loans and deposits, monthly | Commercial Banks: Credit Interest Rate: Foreign Currency | 50 | Sep 2026 |
| Exports/imports by province, monthly | Export: Value: Non Oil and Gas | 37 | Sep 2026 |
| Exports/imports by province, monthly | Export: Volume: Non Oil and Gas | 37 | Sep 2026 |
| Exports/imports by province, monthly | Import: Value: Non Oil and Gas | 36 | Sep 2026 |
| Exports/imports by province, monthly | Import: Volume: Non Oil and Gas | 36 | Sep 2026 |
| Exports/imports by province, monthly | Import: Volume: Oil and Gas | 35 | Sep 2026 |
| Interest and exchange rates, monthly | Time Deposit Rate: Weighted Average Interest Rate: USD | 25 | Sep 2026 |
| Interest and exchange rates, monthly | Time Deposit Rate: Weighted Average Interest Rate: IDR | 25 | Oct 2026 |
| Interest and exchange rates, monthly | Base Lending Rate: Consumer's Credit: House Ownership Credit | 1 | Oct 2024 |
| Interest and exchange rates, monthly | Base Lending Rate: Retail Credit: Bank DBS Indonesia | 1 | Sep 2024 |
| Interest and exchange rates, monthly | Base Lending Rate: Retail Credit: Bank Kaltimtara | 1 | Nov 2024 |
| Balance of payments, quarterly | BoP: IMF BPM6: Financial Account | 5 | Q3 2021 |
| Balance of payments, quarterly | BoP: IMF BPM6: Current Account | 1 | Q4 2025 |
| Central government budget, monthly | Government Expenditure: Unaudited: ytd | 20 | Jan 2026 |
| Central government budget, monthly | Government Revenue: Domestic: Unaudited | 18 | Jun 2026 |
| Central government budget, monthly | Government Financing: Unaudited: ytd | 13 | May 2026 |
| Central government budget, monthly | Government Financing: Remaining Excess (Less) Budget Financing: ytd | 1 | Dec 2025 |
| Sector output, monthly | Visitors Arrivals: Main Gate: Air Gate | 21 | Oct 2026 |
| Sector output, monthly | Visitors Arrivals: Main Gate: Sea Gate | 9 | Oct 2026 |
| Sector output, monthly | Visitors Arrivals: Main Gate: Land Gate | 7 | Oct 2026 |
| Sector output, monthly | IPI: Manufacturing: Apparel | 1 | Dec 2025 |
| Sector output, monthly | IPI: Manufacturing: Beverage | 1 | Dec 2025 |

## Series by topic

| Topic | Series | Without data | First | Last |
|---|---:|---:|---|---|
| Regional finance | 17,639 | 383 | 2004 | Dec 2026 |
| GDP | 12,998 | 0 | 2008 | Sep 2026 |
| Labour | 12,170 | 29 | 1976 | Dec 2026 |
| CPI | 6,209 | 154 | 1985 | Nov 2026 |
| Spending | 3,317 | 3 | 2000 | Dec 2026 |
| Wages | 3,215 | 16 | 1980 | Dec 2027 |
| Population | 2,418 | 0 | 1950 | Jun 2100 |
| Poverty | 2,333 | 0 | 1970 | Dec 2026 |
| Banking | 1,553 | 1 | 1993 | Oct 2026 |
| Sector output | 734 | 0 | 1968 | Dec 2026 |
| Trade | 601 | 4 | 2007 | Oct 2026 |
| BoP | 478 | 0 | 2010 | Sep 2026 |
| Investment | 433 | 0 | 1981 | Sep 2026 |
| Terms of trade | 350 | 0 | 2018 | Nov 2026 |
| Fiscal | 326 | 0 | 1970 | Dec 2026 |
| Monetary | 259 | 0 | 1986 | Dec 2026 |
| Inequality | 234 | 2 | 2005 | Dec 2026 |

## Data gaps

592 series have no observations. By topic: Regional finance 383, CPI 154, Labour 29, Wages 16, Trade 4, Spending 3, Inequality 2, Banking 1.

<details><summary>List</summary>

- (DC)Actual Expenditure: East Java: Bangkalan: IE: Subsidies
- (DC)Actual Expenditure: East Java: Banyuwangi: IE: Subsidies
- (DC)Actual Expenditure: East Java: Batu: IE: Subsidies
- (DC)Actual Expenditure: East Java: Gresik: IE: Subsidies
- (DC)Actual Expenditure: East Java: Jombang: IE: Subsidies
- (DC)Actual Expenditure: East Java: Malang: IE: Subsidies
- (DC)Actual Expenditure: East Java: Nganjuk: IE: Subsidies
- (DC)Actual Expenditure: East Java: Ngawi: IE: Subsidies
- (DC)Actual Expenditure: East Java: Pacitan Regency: Indirect Expenditure: Interest
- (DC)Actual Expenditure: East Java: Pacitan Regency: Indirect Expenditure: Subsidies
- (DC)Actual Expenditure: East Java: Pamekasan: IE: Subsidies
- (DC)Actual Expenditure: East Java: Sampang: IE: Subsidies
- (DC)Actual Expenditure: East Java: Trenggalek: IE: Interest
- (DC)Actual Expenditure: East Java: Tulungagung: IE: Subsidies
- (DC)Actual Expenditure: West Java: Bogor Regency: Indirect Expenditure: Interest
- (DC)Actual Expenditure: West Java: Sukabumi Regency: Indirect Expenditure: Interest
- (DC)Labour Force: Urban: Unemployment: Ever Worked: Semiannually: PSB
- (DC)Not in Labour Force: Urban: House Keeping: Semiannually: PSB
- (DC)Not in Labour Force: Urban: Others: Semiannually: PSB
- (DC)Not in Labour Force: Urban: Schooling: Semiannually: PSB
- Actual Expenditure: Aceh: Aceh Tamiang Regency: Indirect Expenditure: Interest
- Actual Expenditure: Aceh: Pidie Regency: Indirect Expenditure: Interest
- Actual Expenditure: Bengkulu: Central Bengkulu Regency: IE: Interest
- Actual Expenditure: Bengkulu: Central Bengkulu Regency: IE: Subsidies
- Actual Expenditure: Central Java: Brebes Regency: Indirect Expenditure: Subsidy
- Actual Expenditure: Central Kalimantan: West Kotawaringin Regency: LGE: Operating Expenditure: Subsidy
- Actual Expenditure: East Java: Bangkalan: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Banyuwangi: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Batu: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Batu: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Blitar: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Blitar: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Bojonegoro: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Bondowoso: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Gresik: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Jember: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Jombang: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Kediri: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Kediri: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Lamongan: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Lumajang: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Madiun: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Magetan: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Malang: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Mojokerto: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Nganjuk: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Nganjuk: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Ngawi: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Ngawi: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Pacitan: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Pacitan: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Pamekasan: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Pamekasan: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Pasuruan: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Pasuruan: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Sampang: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Sumenep: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Surabaya: LGE: Transfer Expenditure: Financial Assistance Expenditure
- Actual Expenditure: East Java: Tuban: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Tuban: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Java: Tulungagung: LGE: Operating Expenditure: Interest Expenditure
- Actual Expenditure: East Java: Tulungagung: LGE: Operating Expenditure: Subsidy Expenditure
- Actual Expenditure: East Kalimantan: Samarinda Municipality: LGE: Transfer Expenditure
- Actual Expenditure: East Nusa Tenggara: Kupang Municipality: LGE: Transfer Expenditure
- Actual Expenditure: East Nusa Tenggara: West Manggarai Regency: LGE: Operating Expenditure: Subsidy
- Actual Expenditure: Lampung: Pringsewu Regency: IE: Interest
- Actual Expenditure: Lampung: West Pesisir Regency: IE: Interest
- Actual Expenditure: Lampung: West Pesisir Regency: IE: Subsidies
- Actual Expenditure: Lampung: West Tulang Bawang Regency: IE: Subsidies
- Actual Expenditure: Maluku: South West Maluku Regency: LGE: Operating Expenditure: Subsidies
- Actual Expenditure: North Maluku: Taliabu Island Regency: LGE: Operating Expenditure: Subsidies
- Actual Expenditure: North Maluku: Ternate Municipality: LGE: Transfer Expenditure
- Actual Expenditure: North Sulawesi: Bitung Municipality: LGE: Transfer Expenditure
- Actual Expenditure: North Sumatera: Binjai Municipality: Indirect Expenditure: Sharing Fund
- Actual Expenditure: North Sumatera: Medan Municipality: Indirect Expenditure: Sharing Fund
- Actual Expenditure: North Sumatera: Pematang Siantar Municipality: Indirect Expenditure: Sharing Fund
- Actual Expenditure: North Sumatera: Sibolga Municipality: Indirect Expenditure: Sharing Fund
- Actual Expenditure: North Sumatera: Tebing Tinggi Municipality: Indirect Expenditure: Sharing Fund
- Actual Expenditure: South East Sulawesi: Bau Bau Municipality: LGE: Transfer Expenditure
- Actual Expenditure: South Papua: Local Government Expenditure: Operating Expenditure: Subsidy
- Actual Expenditure: South Sulawesi: Jeneponto Regency: LGE: Operating Expenditure: Interest
- Actual Expenditure: South Sulawesi: Palopo Municipality: LGE: Transfer Expenditure
- Actual Expenditure: South Sulawesi: Pare Pare Municipality: LGE: Transfer Expenditure
- Actual Expenditure: West Nusa Tenggara: Bima Municipality: LGE: Transfer Expenditure
- Actual Expenditure: West Nusa Tenggara: Mataram Municipality: LGE: Operating Expenditure: Subsidy
- Actual Expenditure: West Papua: Arfak Mountains Regency: LGE: Transfer Expenditure: Revenue Sharing
- Actual Expenditure: West Sulawesi: Central Mamuju Regency: LGE: Operating Expenditure: Subsidies
- Actual Expenditure: West Sumatera: Solok Regency: Indirect Expenditure: Subsidies
- Actual Financing: Maluku: South West Maluku Regency: Local Government Financing: Regional Financing Expenditures: Other Financing Expenditures in Accordance with Laws and Regulations
- Actual Financing: South Papua: Local Government Financing
- Actual Receipt: Bali: Badung Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Bangli Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Buleleng Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Buleleng Regency: LGR: OLR: Grant Revenue
- Actual Receipt: Bali: Denpasar Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Gianyar Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Jembrana Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Jembrana Regency: LGR: OLR: Grant Revenue
- Actual Receipt: Bali: Karangasem Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Klungkung Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Bali: Tabanan Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Java: Banyumas: Revenue: Other Legal Revenue: Emergency Fund
- Actual Receipt: Central Kalimantan: East Barito Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: East Kotawaringin Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Gunung Mas Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Kapuas Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Katingan Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Lamandau Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Murung Raya Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: North Barito Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Palangkaraya Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Pulau Pisang Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Pulau Pisang Regency: LGR: OLR: Grant Revenue
- Actual Receipt: Central Kalimantan: Seruyan Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: South Barito Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: Sukamara Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Kalimantan: West Kotawaringin Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Banggai Islands Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Banggai Laut Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Banggai Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Buol Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Donggala Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Morowali Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: North Morowali Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Palu Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Poso Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Sigi Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Tojo Una Una Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Central Sulawesi: Toli Toli Regency: LGR: OLR: Emergency Fund
- Actual Receipt: DI Yogyakarta: Bantul: LGR: OLR: Emergency Fund
- Actual Receipt: DI Yogyakarta: Gunung Kidul: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Bangkalan: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Banyuwangi: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Batu: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Blitar: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Bojonegoro: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Bondowoso: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Gresik: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Jember: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Jombang: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Kediri: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Lumajang: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Madiun: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Madiun: LGR: OLR: Other
- Actual Receipt: East Java: Magetan: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Malang: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Mojokerto: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Mojokerto: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Mojokerto: LGR: OLR: Grant Revenue
- Actual Receipt: East Java: Mojokerto: LGR: OLR: Other
- Actual Receipt: East Java: Nganjuk: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Ngawi: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Pacitan: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Pamekasan: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Pasuruan: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Ponorogo: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Probolinggo: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Sampang: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Sidoarjo: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Situbondo: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Sumenep: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Surabaya: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Trenggalek: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Tuban: LGR: OLR: Emergency Fund
- Actual Receipt: East Java: Tulungagung: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Balikpapan Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Berau Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Bontang Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: East Kutai Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Kutai Kartanegara Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Mahakam Ulu Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Mahakam Ulu Regency: LGR: OLR: Grant Revenue
- Actual Receipt: East Kalimantan: North Penajam Paser Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Paser Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: Samarinda Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: East Kalimantan: West Kutai Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Alor Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Belu Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: East Flores Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: East Sumba Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: East Sumba Regency: LGR: OLR: Grant Revenue
- Actual Receipt: East Nusa Tenggara: Ende Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Ende Regency: LGR: OLR: Grant Revenue
- Actual Receipt: East Nusa Tenggara: Kupang Municipality: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Kupang Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Lembata Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Manggarai Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Ngada Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Ngada Regency: LGR: OLR: Grant Revenue
- Actual Receipt: East Nusa Tenggara: Rote Ndao Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: Sikka Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: South-Central Timor Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: South-Central Timor Regency: LGR: OLR: Grant Revenue
- Actual Receipt: East Nusa Tenggara: West Manggarai Regency: LGR: OLR: Emergency Fund
- Actual Receipt: East Nusa Tenggara: West Sumba Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Gorontalo: Boalemo Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Gorontalo: Bone Bolango Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Gorontalo: Gorontalo City: LGR: OLR: Emergency Fund
- Actual Receipt: Gorontalo: Gorontalo Regency: LGR: OLR: Emergency Fund
- Actual Receipt: Gorontalo: Gorontalo Utara: BB: Provincial Tax Share and Financial Aids

</details>

## Analyses

| Script | Output last written |
|---|---|
| [`gdp_contrib_q3.py`](analysis/gdp_contrib_q3.py) | 06 Dec 2026 |
| [`real_wage_by_province.py`](analysis/real_wage_by_province.py) | 06 Dec 2026 |
| [`real_wage_vs_gdppc.py`](analysis/real_wage_vs_gdppc.py) | 06 Dec 2026 |

## Recent changes

| Date | Change |
|---|---|
| 2026-12-06 | Add full labour market (employment) data: ~4,800 new series |
| 2026-12-06 | Add regency (kabupaten) GRDP totals; national 2010p expenditure GDP to Q3 2026 |
| 2026-12-06 | Status report: series length by dataset and headline series |
| 2026-12-06 | Add data status report (STATUS.md, coverage chart, report.py) |
| 2026-12-06 | Add BKPM investment realization (FDI and domestic) by sector and province |
| 2026-12-06 | Refresh CPI to Nov 2026, provincial GRDP to Q3 2026, labour and wages to Aug 2026 |
| 2026-12-06 | Add city-level GRDP, Q3 2026 GDP, and GDP contribution analysis |
| 2026-11-15 | Add Gini and extended poverty series; add `idstats.py add` |

## How to update

1. Download the stale series as .xlsx into `download/`.
2. `python idstats.py add download/<file>.xlsx` for each file.
3. Re-run the scripts in `analysis/`, then `python report.py`.
4. Commit and push.
