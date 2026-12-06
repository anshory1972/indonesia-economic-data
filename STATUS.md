# Data status

Generated 06 Dec 2026 from commit `d307383 2026-12-06` by `python report.py`.

| | |
|---|---|
| Series | 22,986 (42 without observations) |
| Observations | 463,303 |
| Topics | CPI, GDP, Inequality, Investment, Labour, Poverty, Wages |
| Latest source update | 02 Dec 2026 |
| Freshness | All datasets are up to date. |

## Freshness

Next release dates are estimates from usual publication lags, not an official calendar.

| Dataset | Latest period | Next period | Expected about | Status |
|---|---|---|---|---|
| CPI, monthly (national, provinces) | Nov 2026 | Dec 2026 | Jan 2027 | ✅ Up to date |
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
| Wages, annual (national by industry) | 2025 | 2026 | Apr 2027 | ✅ Up to date |
| Informal wages, annual (regencies) | 2025 | 2026 | Jun 2027 | ✅ Up to date |
| Poverty, half-yearly (Mar/Sep) | Mar 2026 | Sep 2026 | Jan 2027 | ✅ Up to date |
| Poverty, annual (regencies) | 2025 | 2026 | Jan 2027 | ✅ Up to date |
| Gini, half-yearly (Mar/Sep) | Mar 2026 | Sep 2026 | Jan 2027 | ✅ Up to date |

![Coverage by dataset](docs/coverage.png)

## How long are the series

Length is the span from a series' first to its last period. *Typical* is the median series; *Gaps* counts series with missing periods inside that span. Per-series start, end and number of observations are in `warehouse/catalog.xlsx` (`first_obs`, `last_obs`, `n_obs`).

| Dataset | Series | Earliest start | Typical length | Shortest – longest | Obs per series (typical) | ≥ 10 years | With gaps |
|---|---:|---|---:|---:|---:|---:|---:|
| CPI, monthly (national, provinces) | 516 | Jan 2022 | 3.9 yrs | 3.9 – 4.9 yrs | 47 | 0% | 12 |
| GDP, quarterly (national) | 96 | Q1 2008 | 19 yrs | 17 – 19 yrs | 75 | 100% | 0 |
| GRDP, quarterly (provinces) | 1,896 | Q1 2010 | 17 yrs | 2.8 – 17 yrs | 67 | 90% | 0 |
| GDP, annual (national) | 102 | 2008 | 18 yrs | 16 – 18 yrs | 18 | 100% | 0 |
| GRDP, annual (provinces) | 5,793 | 2010 | 16 yrs | 2.0 – 16 yrs | 16 | 90% | 41 |
| GRDP, quarterly (regencies, totals) | 798 | Q1 2022 | 4.5 yrs | 4.5 – 4.5 yrs | 18 | 0% | 0 |
| GRDP, annual (regencies and cities) | 4,313 | 2010 | 16 yrs | 6.0 – 16 yrs | 16 | 100% | 0 |
| Investment realization, quarterly | 304 | Q4 1981 | 36 yrs | 0.2 – 45 yrs | 102 | 96% | 274 |
| Investment realization, annual | 129 | 1990 | 36 yrs | 3.0 – 36 yrs | 34 | 94% | 59 |
| Labour force, half-yearly (Sakernas) | 3,297 | Aug 1986 | 1.5 yrs | 0.5 – 40 yrs | 3 | 5% | 172 |
| Labour market, annual (all levels) | 1,948 | 1984 | 9.0 yrs | 1.0 – 43 yrs | 9 | 45% | 335 |
| Unemployment rate, annual (regencies) | 502 | 2014 | 10 yrs | 1.0 – 12 yrs | 10 | 65% | 292 |
| Wages, half-yearly (Sakernas) | 39 | Feb 2008 | 19 yrs | 3.5 – 19 yrs | 38 | 90% | 0 |
| Wages, annual (national by industry) | 91 | 1991 | 11 yrs | 8.0 – 35 yrs | 11 | 99% | 4 |
| Informal wages, annual (regencies) | 912 | 2018 | 7.0 yrs | 1.0 – 8.0 yrs | 6 | 0% | 452 |
| Poverty, half-yearly (Mar/Sep) | 57 | Mar 2011 | 10 yrs | 10 – 16 yrs | 20 | 100% | 57 |
| Poverty, annual (regencies) | 2,031 | 2005 | 21 yrs | 1.0 – 21 yrs | 21 | 98% | 26 |
| Gini, half-yearly (Mar/Sep) | 116 | Mar 2011 | 16 yrs | 2.5 – 16 yrs | 30 | 90% | 104 |

![Series length by dataset](docs/series_length.png)

### Headline series

| Series | Frequency | From | To | Length | Observations |
|---|---|---|---|---:|---:|
| Real GDP (2010 prices), quarterly | Quarterly | Q1 2010 | Q3 2026 | 17 yrs | 67 |
| Real GDP (2010 prices), annual | Annual | 2010 | 2025 | 16 yrs | 16 |
| Consumer price index | Monthly | Jan 2022 | Nov 2026 | 5 yrs | 59 |
| Poverty rate (March) | Annual | 1970 | 2026 | 57 yrs | 39 |
| Gini coefficient, half-yearly | Half-yearly | Mar 2011 | Mar 2026 | 16 yrs | 30 |
| Unemployment rate, half-yearly | Half-yearly | Feb 2018 | Aug 2026 | 9 yrs | 18 |
| Labour force participation rate | Half-yearly | Feb 2018 | Aug 2026 | 9 yrs | 18 |
| Employment (number working), annual | Annual | 1984 | 2026 | 43 yrs | 43 |
| Average net wage, half-yearly | Half-yearly | Feb 2008 | Aug 2026 | 19 yrs | 38 |
| Average net wage, quarterly | Quarterly | Feb 2013 | Aug 2026 | 14 yrs | 33 |
| FDI realization (USD mn) | Quarterly | Q1 1990 | Q3 2026 | 37 yrs | 147 |
| Domestic investment realization (IDR bn) | Quarterly | Q1 1990 | Q3 2026 | 37 yrs | 147 |

## Coverage

*Complete* is the share of series that reach the latest period. Lower shares usually mean discontinued breakdowns or new provinces with short histories.

| Dataset | Series | From | Provinces | Regencies/cities | Complete |
|---|---:|---|---:|---:|---:|
| CPI, monthly (national, provinces) | 516 | Jan 2022 | 38/38 | – | 100% |
| GDP, quarterly (national) | 96 | Q1 2008 | – | – | 100% |
| GRDP, quarterly (provinces) | 1,896 | Q1 2010 | 38/38 | – | 96% |
| GDP, annual (national) | 102 | 2008 | – | – | 100% |
| GRDP, annual (provinces) | 5,793 | 2010 | 38/38 | – | 98% |
| GRDP, quarterly (regencies, totals) | 798 | Q1 2022 | 38/38 | 399 | 100% |
| GRDP, annual (regencies and cities) | 4,313 | 2010 | 38/38 | 499 | 100% |
| Investment realization, quarterly | 304 | Q4 1981 | 38/38 | – | 97% |
| Investment realization, annual | 129 | 1990 | 38/38 | – | 99% |
| Labour force, half-yearly (Sakernas) | 3,297 | Aug 1986 | 38/38 | – | 1% |
| Labour market, annual (all levels) | 1,948 | 1984 | 38/38 | 501 | 11% |
| Unemployment rate, annual (regencies) | 502 | 2014 | 38/38 | 501 | 29% |
| Wages, half-yearly (Sakernas) | 39 | Feb 2008 | 38/38 | – | 100% |
| Wages, annual (national by industry) | 91 | 1991 | – | – | 100% |
| Informal wages, annual (regencies) | 912 | 2018 | 23/38 | 318 | 49% |
| Poverty, half-yearly (Mar/Sep) | 57 | Mar 2011 | – | – | 100% |
| Poverty, annual (regencies) | 2,031 | 2005 | 34/38 | 517 | 99% |
| Gini, half-yearly (Mar/Sep) | 116 | Mar 2011 | 38/38 | – | 100% |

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
| Labour force, half-yearly (Sakernas) | Labour Force: 15 Years and Over: Working | 560 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Urban: Semiannually | 272 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Rural: Semiannually | 261 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Working: Semiannually | 243 | Feb 2026 |
| Labour force, half-yearly (Sakernas) | Labour Force: Semiannually: Female | 228 | Feb 2026 |

## Series by topic

| Topic | Series | Without data | First | Last |
|---|---:|---:|---|---|
| GDP | 12,998 | 0 | 2008 | Sep 2026 |
| Labour | 5,338 | 25 | 1984 | Dec 2026 |
| Poverty | 2,333 | 0 | 1970 | Dec 2026 |
| Wages | 1,134 | 15 | 1991 | Aug 2026 |
| CPI | 516 | 0 | 2022 | Nov 2026 |
| Investment | 433 | 0 | 1981 | Sep 2026 |
| Inequality | 234 | 2 | 2005 | Dec 2026 |

## Data gaps

42 series have no observations. By topic: Labour 25, Wages 15, Inequality 2.

<details><summary>List</summary>

- Average Monthly Net Wage: Informal: Agriculture: Jakarta: Central Jakarta Municipality
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Central Mamberamo Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Jayawijaya Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Lanny Jaya Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Nduga Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Pegunungan Bintang Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Tolikara Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Yahukimo Regency
- Average Monthly Net Wage: Informal: Manufacturing: Papua Mountains: Yalimo Regency
- Average Monthly Net Wage: Informal: Manufacturing: South Papua: Asmat Regency
- Average Monthly Net Wage: Informal: Service: Papua Mountains: Central Mamberamo Regency
- Average Monthly Net Wage: Informal: Service: Papua Mountains: Lanny Jaya Regency
- Average Monthly Net Wage: Informal: Service: Papua Mountains: Nduga Regency
- Average Monthly Net Wage: Informal: Service: Papua Mountains: Yahukimo Regency
- Average Monthly Net Wage: Informal: Service: Papua Mountains: Yalimo Regency
- Gini Coefficient Index: Rural: Jakarta
- Gini Coefficient Index: Rural: Jakarta
- Labour Force: Accommodation and Food Service Activities: Casual Agricultural Worker
- Labour Force: Agriculture, Forestry, and Fishing: Casual Non-Agricultural Worker
- Labour Force: Arts, Other Service Activities, Household Activities, and Activities of International Organizations and Bodies: Casual Agricultural Worker
- Labour Force: Construction: Casual Agricultural Worker
- Labour Force: Education: Casual Agricultural Worker
- Labour Force: Electricity, Gas, Steam and Air Conditioning Supply: Casual Agricultural Worker
- Labour Force: Electricity, Gas, Steam and Air Conditioning Supply: Employer Assisted by Permanent and Paid Worker
- Labour Force: Financial and Insurance Activities: Casual Agricultural Worker
- Labour Force: Human Health and Social Work Activities: Casual Agricultural Worker
- Labour Force: Manufacturing: Casual Agricultural Worker
- Labour Force: Mining and Quarrying: Casual Agricultural Worker
- Labour Force: Professional, Scientific, Technical, Administrative, and Support Activities: Casual Agricultural Worker
- Labour Force: Public Administration and Defence; Compulsory Social Security: Casual Agricultural Worker
- Labour Force: Public Administration and Defence; Compulsory Social Security: Casual Non-Agricultural Worker
- Labour Force: Public Administration and Defence; Compulsory Social Security: Employer Assisted by Permanent and Paid Worker
- Labour Force: Public Administration and Defence; Compulsory Social Security: Employer Assisted by Temporary Worker/Family Worker/Unpaid Worker
- Labour Force: Public Administration and Defence; Compulsory Social Security: Own-Account Worker
- Labour Force: Public Administration and Defence; Compulsory Social Security: Unpaid/Contributing Family Worker
- Labour Force: Publishing and Telecommunication Activities: Casual Agricultural Worker
- Labour Force: Real Estate Activities: Casual Agricultural Worker
- Labour Force: Real Estate Activities: Unpaid/Contributing Family Worker
- Labour Force: Transportation and Storage: Casual Agricultural Worker
- Labour Force: Water Supply, Sewerage, Waste Management and Remediation Activities: Casual Agricultural Worker
- Labour Force: Water Supply, Sewerage, Waste Management and Remediation Activities: Employer Assisted by Permanent and Paid Worker
- Labour Force: Wholesale and Retail Trade: Casual Agricultural Worker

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
| 2026-12-06 | Add regency (kabupaten) GRDP totals; national 2010p expenditure GDP to Q3 2026 |
| 2026-12-06 | Status report: series length by dataset and headline series |
| 2026-12-06 | Add data status report (STATUS.md, coverage chart, report.py) |
| 2026-12-06 | Add BKPM investment realization (FDI and domestic) by sector and province |
| 2026-12-06 | Refresh CPI to Nov 2026, provincial GRDP to Q3 2026, labour and wages to Aug 2026 |
| 2026-12-06 | Add city-level GRDP, Q3 2026 GDP, and GDP contribution analysis |
| 2026-11-15 | Add Gini and extended poverty series; add `idstats.py add` |
| 2026-10-12 | Indonesia economic data warehouse |

## How to update

1. Download the stale series as .xlsx into `download/`.
2. `python idstats.py add download/<file>.xlsx` for each file.
3. Re-run the scripts in `analysis/`, then `python report.py`.
4. Commit and push.
