# Macroeconomic & Country Risk Analysis

An end-to-end macroeconomic intelligence project analysing economic trends and country-level risks across 12 economies using World Bank data, Python, SQL, statistical modelling, machine learning, Power BI and Generative AI.

**Live Application:** [Streamlit Dashboard](https://macroeconomic-country-risk-analysis-varunesh.streamlit.app)  
**GitHub Repository:** [Macroeconomic-Country-Risk-Analysis](https://github.com/VaruneshRV/Macroeconomic-Country-Risk-Analysis)

## Project Overview — STAR Method

### Situation
Macroeconomic indicators such as inflation, GDP growth, unemployment, foreign investment and government debt influence a country's economic stability. Analysing these indicators together can help identify economic stress and unusual patterns.

### Task
Develop an analytical solution to assess macroeconomic performance, identify potential country-level risks, examine relationships between economic indicators and explore machine learning-based risk classification.

### Action
- Collected and structured World Bank economic indicators for 12 countries covering 2000–2024.
- Cleaned, transformed and feature-engineered the dataset using Python.
- Used SQL and DuckDB to perform analytical queries and aggregations.
- Conducted descriptive statistics, correlation analysis, hypothesis testing and multiple linear regression.
- Applied Isolation Forest to identify unusual economic observations.
- Developed and evaluated Random Forest classification models to predict next-year economic stress categories.
- Used Optuna for hyperparameter tuning and compared model performance.
- Built an interactive Power BI report and deployed a Streamlit application.
- Integrated Gemini AI to generate country-level macroeconomic insights.

### Results
- Analysed **300 country-year observations** across 12 economies.
- Identified **15 unusual observations** using Isolation Forest.
- Developed an Optuna-tuned Random Forest model achieving **72.22% accuracy** and **0.645 macro F1-score** on the temporal test set.
- Classified countries using a project-defined historical risk screening framework: 2 High, 2 Moderate and 8 Low.
- Delivered a three-page Power BI dashboard and an interactive Streamlit application with AI-generated insights and ML-based risk predictions.

*Model results are experimental and should not be interpreted as official economic forecasts or sovereign credit ratings.*

## Countries Covered

Argentina, Brazil, China, India, Indonesia, Malaysia, Mexico, Poland, South Africa, Thailand, Türkiye and Vietnam.

**Period:** 2000–2024

## Key Analytical Areas

| Area | Analysis |
|---|---|
| Economic Performance | GDP growth, GDP per capita and trade indicators |
| Inflation Analysis | Inflation trends, distribution and risk categorisation |
| Employment Analysis | Unemployment trends and risk indicators |
| External Sector | FDI inflows, exports and current account |
| Fiscal Indicators | Government debt analysis where data is available |
| Statistical Analysis | Descriptive statistics, correlation and regression |
| Anomaly Detection | Isolation Forest |
| Machine Learning | Random Forest classification and Optuna tuning |
| AI Insights | Gemini-powered country analysis |
| Visualisation | Power BI and Streamlit dashboards |

## Tools & Technologies

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Database & SQL | SQL, DuckDB |
| Statistical Analysis | SciPy, Statsmodels |
| Machine Learning | Scikit-learn, Random Forest, Isolation Forest |
| Hyperparameter Tuning | Optuna |
| Generative AI | Google Gemini API |
| Visualisation | Power BI, Matplotlib |
| Application Development | Streamlit |
| Data Source | World Bank Open Data API |

## Machine Learning Model Performance

**Optuna-Tuned Random Forest**

| Metric | Result |
|---|---:|
| Accuracy | 72.22% |
| Macro F1-score | 0.645 |
| Low Risk F1-score | 0.82 |
| Moderate Risk F1-score | 0.38 |
| High Risk F1-score | 0.73 |

The model uses a time-based train-test split. Moderate-risk classification remains a limitation, and the results should be interpreted cautiously.

## Power BI Dashboard

The Power BI report contains three analytical pages:

1. **Global Economic Overview** — macroeconomic indicators and cross-country comparisons.
2. **Country Risk Assessment** — country-level economic indicators and risk classifications.
3. **Statistics and Anomalies** — statistical relationships and unusual economic observations.

## Interactive Streamlit Application

The deployed application includes:

- Country and year filters.
- Economic indicator KPIs and historical trend charts.
- Country-level risk assessment and comparison.
- Gemini AI-powered macroeconomic insights.
- Random Forest-based next-year risk classification and probability estimates.

**Access:** [Open the Live Application](https://macroeconomic-country-risk-analysis-varunesh.streamlit.app)

## Data Source

[World Bank Open Data](https://data.worldbank.org/)

The project uses World Bank macroeconomic indicators. The long-format source CSV in this repository is reconstructed from the cleaned dataset; it is not an untouched original API response.

## Limitations

- Government debt data has substantial missing observations for the selected countries and period.
- Risk categories are defined using project-specific indicator thresholds and are not official country credit ratings.
- Anomaly detection identifies statistically unusual observations, not confirmed economic crises.
- The classification model has limited recall for the Moderate-risk category.
- Machine learning predictions are experimental and should not be treated as authoritative economic forecasts.
- The analysis covers selected macroeconomic indicators and does not capture every political, financial or geopolitical risk factor.

---

**Project Focus:** Macroeconomic Analysis | Country Risk Assessment | Statistical Modelling | Machine Learning | Data Visualisation | Generative AI
