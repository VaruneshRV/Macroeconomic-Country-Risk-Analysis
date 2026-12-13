
import streamlit as st
import pandas as pd
import joblib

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

# GEMINI AI-POWERED COUNTRY INSIGHTS

st.divider()
st.header("🤖 AI-Powered Macroeconomic Insights")

st.write(
    f"Generate an AI-assisted interpretation of {selected_country}'s "
    "historical economic performance."
)

if st.button("Generate AI Country Insights"):

    try:
        from google import genai

        api_key = st.secrets["GEMINI_API_KEY"]
        client = genai.Client(api_key=api_key)

        analysis_columns = [
            "GDP_Growth",
            "Inflation",
            "Unemployment",
            "Government_Debt",
            "FDI_Inflow",
            "Exports_GDP",
            "Current_Account",
            "GDP_Per_Capita"
        ]

        available_columns = [
            col for col in analysis_columns
            if col in country_df.columns
        ]

        historical_summary = (
            country_df[available_columns]
            .describe()
            .round(2)
            .to_string()
        )

        selected_year_data = (
            country_df[country_df["Year"] == selected_year]
            [available_columns]
            .to_string(index=False)
        )

        prompt = f"""
        You are a macroeconomic data analyst.

        Analyse the supplied historical data for {selected_country}.

        Historical period: 2000–2024.
        Selected year: {selected_year}.

        Historical statistical summary:
        {historical_summary}

        Selected year indicators:
        {selected_year_data}

        Provide:
        1. Key economic observations.
        2. Potential macroeconomic stress signals.
        3. Changes and patterns in economic indicators.
        4. Three concise analytical recommendations.
        5. Important data limitations.

        Use only the supplied data.
        Do not invent statistics or claim causation.
        Distinguish observations from recommendations.
        Do not treat missing values as zero.
        Do not describe this analysis as an official credit rating.
        """

        with st.spinner("Gemini is analysing the economic data..."):

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

        st.subheader(f"AI Analysis: {selected_country}")
        st.markdown(response.text)

        st.caption(
            "AI-generated interpretation based on the supplied historical "
            "data. Verify important conclusions independently."
        )

    except Exception as e:
        st.error(f"Unable to generate AI insights: {e}")

# MACHINE LEARNING - NEXT YEAR RISK PREDICTION

st.divider()
st.header("🤖 Machine Learning Risk Prediction")

st.write(
    "Predict the next-year macroeconomic stress category "
    "using the Optuna-tuned Random Forest classifier."
)

@st.cache_resource
def load_risk_model():
    return joblib.load("MacroRisk_RandomForest_Model.joblib")

if st.button("Predict Next-Year Economic Risk"):

    try:
        risk_model = load_risk_model()

        model_features = [
            "GDP_Growth",
            "Inflation",
            "Unemployment",
            "Government_Debt",
            "Current_Account",
            "FDI_Inflow",
            "Exports_GDP",
            "GDP_Per_Capita",
            "Country"
        ]

        prediction_input = country_df[
            country_df["Year"] == selected_year
        ][model_features].copy()

        prediction = risk_model.predict(prediction_input)[0]

        st.subheader(
            f"Predicted Risk for {selected_country} — {selected_year + 1}"
        )

        st.metric(
            "Predicted Economic Stress Category",
            str(prediction)
        )

        if hasattr(risk_model, "predict_proba"):
            probabilities = risk_model.predict_proba(
                prediction_input
            )[0]

            probability_data = pd.DataFrame({
                "Risk Category": risk_model.classes_,
                "Model Probability (%)": (probabilities * 100).round(2)
            })

            st.subheader("Prediction Probability")
            st.dataframe(
                probability_data,
                use_container_width=True,
                hide_index=True
            )

        st.caption(
            "This is an experimental model prediction based on "
            "the selected year's indicators. It is not an official "
            "economic forecast or sovereign credit rating."
        )

    except Exception as e:
        st.error(f"Model prediction failed: {e}")

st.info(
    "Disclaimer: This application presents historical macroeconomic indicators "
    "and a simplified, project-defined economic stress classification. "
    "It is not an official sovereign credit rating or investment recommendation."
)
