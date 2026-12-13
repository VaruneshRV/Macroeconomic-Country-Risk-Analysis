-- MacroRisk Intelligence
-- 01: Dataset Overview
-- Purpose: Validate dataset size, country coverage and year range.

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT Country) AS total_countries,
    MIN(Year) AS first_year,
    MAX(Year) AS last_year
FROM macro_risk_data;