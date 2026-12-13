
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MacroRisk Intelligence",
    page_icon="🌍",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("01_Dataset/MacroRisk_App_Data.csv")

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

indicators = ["GDP_Growth", "Inflation", "Unemployment"]
available = [c for c in indicators if c in country_df.columns]

chart_data = country_df.set_index("Year")[available]
st.line_chart(chart_data)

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

st.info(
    "Disclaimer: This application presents historical macroeconomic indicators "
    "and a simplified, project-defined economic stress classification. "
    "It is not an official sovereign credit rating or investment recommendation."
)
