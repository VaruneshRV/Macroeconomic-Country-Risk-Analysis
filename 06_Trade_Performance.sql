SELECT
    Country,
    ROUND(AVG(Exports_GDP), 2) AS avg_exports_gdp
FROM macro_risk_data
GROUP BY Country
ORDER BY avg_exports_gdp DESC;