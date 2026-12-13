-- MacroRisk Intelligence
-- 03: Macroeconomic Stress Identification
-- Purpose: Identify countries with high average inflation
-- and unemployment across the study period.

SELECT
    Country,
    ROUND(AVG(Inflation), 2) AS avg_inflation,
    ROUND(AVG(Unemployment), 2) AS avg_unemployment
FROM macro_risk_data
GROUP BY Country
HAVING AVG(Inflation) > 5
   AND AVG(Unemployment) > 5
ORDER BY avg_inflation DESC;