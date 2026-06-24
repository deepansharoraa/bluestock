-- 1. Top 5 Fund Houses by AUM

SELECT fund_house,
MAX(aum_crore) AS max_aum
FROM "03_aum_by_fund_house"
GROUP BY fund_house
ORDER BY max_aum DESC
LIMIT 5;

-- 2. Average NAV Per Month

SELECT strftime('%Y-%m', date) AS month,
AVG(nav) AS avg_nav
FROM "02_nav_history"
GROUP BY month
ORDER BY month;

-- 3. SIP YoY Growth Trend

SELECT month,
yoy_growth_pct
FROM "04_monthly_sip_inflows"
ORDER BY month;

-- 4. Transactions by State

SELECT state,
COUNT(*) AS transaction_count
FROM "08_investor_transactions"
GROUP BY state
ORDER BY transaction_count DESC;

-- 5. Funds with Expense Ratio < 1%

SELECT scheme_name,
expense_ratio_pct
FROM "07_scheme_performance"
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;

-- 6. Top 5 Funds by 5-Year Return

SELECT scheme_name,
return_5yr_pct
FROM "07_scheme_performance"
ORDER BY return_5yr_pct DESC
LIMIT 5;

-- 7. Average Investment by Age Group

SELECT age_group,
AVG(amount_inr) AS avg_investment
FROM "08_investor_transactions"
GROUP BY age_group;

-- 8. Top Cities by Investment Volume

SELECT city,
SUM(amount_inr) AS total_investment
FROM "08_investor_transactions"
GROUP BY city
ORDER BY total_investment DESC
LIMIT 10;

-- 9. Risk Category Distribution

SELECT risk_grade,
COUNT(*) AS fund_count
FROM "07_scheme_performance"
GROUP BY risk_grade;

-- 10. Top Holdings by Portfolio Weight

SELECT stock_name,
SUM(weight_pct) AS total_weight
FROM "09_portfolio_holdings"
GROUP BY stock_name
ORDER BY total_weight DESC
LIMIT 10;
