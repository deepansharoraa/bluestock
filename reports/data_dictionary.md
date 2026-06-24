# Mutual Fund Analytics Data Dictionary

## 01_fund_master.csv

**Source:** Fund Master Dataset

| Column             | Data Type | Business Definition                 |
| ------------------ | --------- | ----------------------------------- |
| amfi_code          | Integer   | Unique AMFI scheme identifier       |
| fund_house         | Text      | Asset Management Company (AMC)      |
| scheme_name        | Text      | Mutual fund scheme name             |
| category           | Text      | Broad fund category (Equity/Debt)   |
| sub_category       | Text      | Detailed scheme classification      |
| plan               | Text      | Direct or Regular plan              |
| launch_date        | Date      | Date the scheme was launched        |
| benchmark          | Text      | Benchmark index used for comparison |
| expense_ratio_pct  | Float     | Annual expense ratio (%)            |
| exit_load_pct      | Float     | Redemption charge (%)               |
| min_sip_amount     | Integer   | Minimum SIP investment amount       |
| min_lumpsum_amount | Integer   | Minimum lump-sum investment         |
| fund_manager       | Text      | Fund manager name                   |
| risk_category      | Text      | Risk classification                 |
| sebi_category_code | Text      | SEBI classification code            |

---

## 02_nav_history.csv

**Source:** Historical NAV Dataset

| Column    | Data Type | Business Definition      |
| --------- | --------- | ------------------------ |
| amfi_code | Integer   | AMFI scheme identifier   |
| date      | Date      | NAV observation date     |
| nav       | Float     | Net Asset Value per unit |

---

## 03_aum_by_fund_house.csv

**Source:** AUM Dataset

| Column         | Data Type | Business Definition                    |
| -------------- | --------- | -------------------------------------- |
| date           | Date      | Reporting date                         |
| fund_house     | Text      | Asset Management Company               |
| aum_lakh_crore | Float     | Assets Under Management (₹ lakh crore) |
| aum_crore      | Float     | Assets Under Management (₹ crore)      |
| num_schemes    | Integer   | Number of active schemes               |

---

## 04_monthly_sip_inflows.csv

**Source:** SIP Industry Dataset

| Column                    | Data Type | Business Definition              |
| ------------------------- | --------- | -------------------------------- |
| month                     | Date      | Reporting month                  |
| sip_inflow_crore          | Float     | Monthly SIP inflow amount        |
| active_sip_accounts_crore | Float     | Active SIP accounts              |
| new_sip_accounts_lakh     | Float     | Newly registered SIP accounts    |
| sip_aum_lakh_crore        | Float     | SIP Assets Under Management      |
| yoy_growth_pct            | Float     | Year-over-Year growth percentage |

---

## 05_category_inflows.csv

**Source:** Category Flow Dataset

| Column         | Data Type | Business Definition         |
| -------------- | --------- | --------------------------- |
| date           | Date      | Reporting date              |
| category       | Text      | Mutual fund category        |
| inflow_crore   | Float     | Net inflow amount           |
| outflow_crore  | Float     | Net outflow amount          |
| net_flow_crore | Float     | Net flow (Inflow − Outflow) |

---

## 06_industry_folio_count.csv

**Source:** Industry Folio Dataset

| Column           | Data Type | Business Definition               |
| ---------------- | --------- | --------------------------------- |
| date             | Date      | Reporting date                    |
| category         | Text      | Mutual fund category              |
| folio_count_lakh | Float     | Number of investor folios (lakhs) |

---

## 07_scheme_performance.csv

**Source:** Scheme Performance Dataset

| Column             | Data Type | Business Definition               |
| ------------------ | --------- | --------------------------------- |
| amfi_code          | Integer   | AMFI scheme identifier            |
| scheme_name        | Text      | Mutual fund scheme name           |
| fund_house         | Text      | Asset Management Company          |
| category           | Text      | Scheme category                   |
| plan               | Text      | Direct/Regular plan               |
| return_1yr_pct     | Float     | One-year return (%)               |
| return_3yr_pct     | Float     | Three-year return (%)             |
| return_5yr_pct     | Float     | Five-year return (%)              |
| benchmark_3yr_pct  | Float     | Benchmark three-year return (%)   |
| alpha              | Float     | Risk-adjusted excess return       |
| beta               | Float     | Market sensitivity measure        |
| sharpe_ratio       | Float     | Risk-adjusted return metric       |
| sortino_ratio      | Float     | Downside-risk-adjusted return     |
| std_dev_ann_pct    | Float     | Annualized volatility (%)         |
| max_drawdown_pct   | Float     | Maximum portfolio decline (%)     |
| aum_crore          | Float     | Assets Under Management (₹ crore) |
| expense_ratio_pct  | Float     | Annual expense ratio (%)          |
| morningstar_rating | Integer   | Morningstar fund rating           |
| risk_grade         | Text      | Fund risk classification          |

---

## 08_investor_transactions.csv

**Source:** Investor Transaction Dataset

| Column           | Data Type | Business Definition           |
| ---------------- | --------- | ----------------------------- |
| transaction_id   | Integer   | Unique transaction identifier |
| investor_id      | Integer   | Unique investor identifier    |
| transaction_date | Date      | Transaction date              |
| amfi_code        | Integer   | AMFI scheme identifier        |
| transaction_type | Text      | SIP, Lumpsum, or Redemption   |
| amount_inr       | Float     | Transaction amount (₹)        |
| state            | Text      | Investor state                |
| city             | Text      | Investor city                 |
| age_group        | Text      | Investor age category         |
| kyc_status       | Text      | KYC verification status       |

---

## 09_portfolio_holdings.csv

**Source:** Portfolio Holdings Dataset

| Column              | Data Type | Business Definition             |
| ------------------- | --------- | ------------------------------- |
| amfi_code           | Integer   | AMFI scheme identifier          |
| portfolio_date      | Date      | Portfolio disclosure date       |
| stock_name          | Text      | Holding security name           |
| sector              | Text      | Industry sector                 |
| market_cap_category | Text      | Large/Mid/Small Cap             |
| weight_pct          | Float     | Portfolio allocation percentage |

---

## 10_benchmark_indices.csv

**Source:** Benchmark Index Dataset

| Column           | Data Type | Business Definition     |
| ---------------- | --------- | ----------------------- |
| date             | Date      | Index observation date  |
| benchmark_name   | Text      | Benchmark index name    |
| index_value      | Float     | Closing index value     |
| daily_return_pct | Float     | Daily return percentage |

---

# Data Sources

| Dataset               | Source                           |
| --------------------- | -------------------------------- |
| Fund Master           | Internal Mutual Fund Master Data |
| NAV History           | Historical NAV Records           |
| AUM Data              | Industry AUM Reports             |
| SIP Inflows           | AMFI SIP Statistics              |
| Category Flows        | Industry Flow Reports            |
| Folio Count           | AMFI Industry Statistics         |
| Scheme Performance    | Fund Analytics Dataset           |
| Investor Transactions | Simulated Investor Transactions  |
| Portfolio Holdings    | Portfolio Disclosure Data        |
| Benchmark Indices     | Market Benchmark Data            |
