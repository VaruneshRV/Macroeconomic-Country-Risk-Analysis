-- MacroRisk Intelligence
-- 02: Country-wise Economic Performance
-- Purpose: Compare key economic indicators across countries.

SELECT
    Country,
    ROUND(AVG(GDP_Growth), 2) AS avg_gdp_growth,
    ROUND(AVG(Inflation), 2) AS avg_inflation,
    ROUND(AVG(Unemployment), 2) AS avg_unemployment
FROM macro_risk_data
GROUP BY Country
ORDER BY avg_gdp_growth DESC;