
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MacroRisk Intelligence",
    page_icon="🌍",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("MacroRisk_App_Data.csv")

df = load_data()

st.title("🌍 MacroRisk Intelligence")
st.caption("Macroeconomic & Country Risk Analysis | 12 Economies | 2000–2024")

# Sidebar filters
st.sidebar.header("Analysis Filters")

countries = sorted(df["Country"].dropna().unique())
selected_country = st.sidebar.selectbox("Select Country", countries)

country_df = df[df["Country"] == selected_country].sort_values("Year")

years = sorted(country_df["Year"].dropna().unique())
selected_year = st.sidebar.selectbox("Select Year", years, index=len(years)-1)

row = country_df[country_df["Year"] == selected_year].iloc[0]

# Country overview
st.subheader(f"{selected_country} — {selected_year}")

col1, col2, col3, col4 = st.columns(4)

col1.metric("GDP Growth", f"{row['GDP_Growth']:.2f}%")
col2.metric("Inflation", f"{row['Inflation']:.2f}%")
col3.metric("Unemployment", f"{row['Unemployment']:.2f}%")
col4.metric(
    "Economic Stress",
    str(row.get("Economic_Stress_Category", "Not available"))
)

# Historical trends
st.subheader("Historical Economic Trends")

st.markdown("Select an indicator to explore its historical movement.")

indicator_options = {
    "GDP Growth (%)": "GDP_Growth",
    "Inflation (%)": "Inflation",
    "Unemployment (%)": "Unemployment"
}

selected_indicator = st.selectbox(
    "Choose Economic Indicator",
    list(indicator_options.keys())
)

indicator_column = indicator_options[selected_indicator]

st.line_chart(
    country_df.set_index("Year")[[indicator_column]]
)

# Additional indicators
st.subheader("Other Macroeconomic Indicators")

extra_indicators = [
    "Government_Debt",
    "FDI_Inflow",
    "Exports_GDP",
    "Current_Account",
    "GDP_Per_Capita"
]

available_extra = [c for c in extra_indicators if c in country_df.columns]

st.dataframe(
    country_df[["Year"] + available_extra],
    use_container_width=True,
    hide_index=True
)

# Country risk overview
st.subheader("Country Risk Classification")

if "Economic_Stress_Category" in country_df.columns:
    st.dataframe(
        country_df[["Year", "Economic_Stress_Score", "Economic_Stress_Category"]],
        use_container_width=True,
        hide_index=True
    )

# COUNTRY RISK COMPARISON

st.divider()
st.header("🌍 Cross-Country Risk Comparison")

st.caption(
    "Compare historical average macroeconomic indicators "
    "across all 12 economies (2000–2024)."
)

comparison = (
    df.groupby("Country")
    .agg(
        Avg_GDP_Growth=("GDP_Growth", "mean"),
        Avg_Inflation=("Inflation", "mean"),
        Avg_Unemployment=("Unemployment", "mean"),
        Avg_FDI=("FDI_Inflow", "mean"),
        Avg_Exports_GDP=("Exports_GDP", "mean")
    )
    .reset_index()
)

# Project-defined historical stress screening
comparison["Stress_Score"] = (
    (comparison["Avg_Inflation"] >= 10).astype(int)
    + (comparison["Avg_Unemployment"] >= 10).astype(int)
    + (comparison["Avg_GDP_Growth"] < 2).astype(int)
)

comparison["Risk_Category"] = comparison["Stress_Score"].map(
    lambda score: (
        "Low" if score == 0
        else "Moderate" if score == 1
        else "High"
    )
)

st.subheader("Country-Level Economic Risk")

st.dataframe(
    comparison.sort_values("Stress_Score", ascending=False),
    use_container_width=True,
    hide_index=True
)

st.subheader("Compare Economic Indicators")

comparison_indicator = st.selectbox(
    "Select indicator for country comparison",
    [
        "Avg_GDP_Growth",
        "Avg_Inflation",
        "Avg_Unemployment",
        "Avg_FDI",
        "Avg_Exports_GDP"
    ],
    key="comparison_indicator"
)

st.bar_chart(
    comparison.set_index("Country")[[comparison_indicator]]
)

st.caption(
    "Risk categories use a simplified project-defined screening method: "
    "inflation ≥10%, unemployment ≥10%, and GDP growth <2%. "
    "These categories are not official sovereign ratings."
)

st.info(
    "Disclaimer: This application presents historical macroeconomic indicators "
    "and a simplified, project-defined economic stress classification. "
    "It is not an official sovereign credit rating or investment recommendation."
)
