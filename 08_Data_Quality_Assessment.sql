-- MacroRisk Intelligence
-- 08: Data Quality Assessment

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT Country) AS total_countries,
    COUNT(DISTINCT Year) AS total_years,
    SUM(CASE WHEN GDP_Growth IS NULL THEN 1 ELSE 0 END) AS missing_gdp,
    SUM(CASE WHEN Inflation IS NULL THEN 1 ELSE 0 END) AS missing_inflation,
    SUM(CASE WHEN Unemployment IS NULL THEN 1 ELSE 0 END) AS missing_unemployment,
    SUM(CASE WHEN Government_Debt IS NULL THEN 1 ELSE 0 END) AS missing_debt,
    SUM(CASE WHEN FDI_Inflow IS NULL THEN 1 ELSE 0 END) AS missing_fdi
FROM macro_risk_data;