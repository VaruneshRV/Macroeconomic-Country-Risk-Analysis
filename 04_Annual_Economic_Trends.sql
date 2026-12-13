-- Annual economic trends across all countries.

SELECT
    Year,
    ROUND(AVG(GDP_Growth), 2) AS avg_gdp_growth,
    ROUND(AVG(Inflation), 2) AS avg_inflation,
    ROUND(AVG(Unemployment), 2) AS avg_unemployment
FROM macro_risk_data
GROUP BY Year
ORDER BY Year;