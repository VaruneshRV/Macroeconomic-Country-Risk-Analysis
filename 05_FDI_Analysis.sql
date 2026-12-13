SELECT
    Country,
    ROUND(AVG(FDI_Inflow), 2) AS avg_fdi_inflow
FROM macro_risk_data
GROUP BY Country
ORDER BY avg_fdi_inflow DESC;