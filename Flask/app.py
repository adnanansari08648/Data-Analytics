import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("2020-2025.csv")

st.title("🌍 Global GDP Dashboard (2020–2025)")

# -------------------------------
# Top 10 Countries by Latest GDP
# -------------------------------
latest_year = "2025"

top10 = df.sort_values(by=latest_year, ascending=False).head(10)

fig1 = px.bar(
    top10,
    x="Country",
    y=latest_year,
    title="Top 10 Countries by GDP (2025)",
    template="plotly_dark"
)

st.plotly_chart(fig1)

# -------------------------------
# Country GDP Trend
# -------------------------------
country = st.selectbox("Select Country", df["Country"])

country_data = df[df["Country"] == country].iloc[:,1:].T
country_data.columns = ["GDP"]
country_data["Year"] = country_data.index

fig2 = px.line(
    country_data,
    x="Year",
    y="GDP",
    title=f"GDP Trend of {country}",
    markers=True
)

st.plotly_chart(fig2)

# -------------------------------
# GDP Growth Rate
# -------------------------------
df["Growth_%"] = ((df["2025"] - df["2020"]) / df["2020"]) * 100

growth = df.sort_values(by="Growth_%", ascending=False).head(10)

fig3 = px.bar(
    growth,
    x="Country",
    y="Growth_%",
    title="Top 10 Fastest Growing Economies (2020–2025)"
)

st.plotly_chart(fig3)

# -------------------------------
# Global GDP Trend
# -------------------------------
years = ["2020","2021","2022","2023","2024","2025"]

global_gdp = df[years].sum()

global_df = pd.DataFrame({
    "Year": years,
    "Total_GDP": global_gdp.values
})

fig4 = px.line(
    global_df,
    x="Year",
    y="Total_GDP",
    markers=True,
    title="Global GDP Trend"
)

st.plotly_chart(fig4)