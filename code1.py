# Task 01 - Interactive Population Visualization with Streamlit
# --------------------------------------------------------------
# Author: Meghana
# Repo: meghana00006/SCT_DS_1

import pandas as pd
import streamlit as st
import plotly.express as px

# App Title
st.set_page_config(page_title="Population Dashboard", layout="wide")
st.title("🌍 Population Distribution - World Bank Dataset")

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\Users\Meghana\OneDrive\Desktop\task1\API_SP.POP.TOTL_DS2_en_csv_v2_570075\API_SP.POP.TOTL_DS2_en_csv_v2_570075.csv", skiprows=4)
    df_melted = df.melt(
        id_vars=['Country Name', 'Country Code'],
        var_name='Year',
        value_name='Population'
    )
    df_melted = df_melted[df_melted['Year'].str.isnumeric()]
    df_melted['Year'] = df_melted['Year'].astype(int)
    df_melted = df_melted.dropna(subset=['Population'])
    return df_melted

data = load_data()

# Sidebar
st.sidebar.header("Filters")
countries = st.sidebar.multiselect(
    "Select Countries",
    options=data["Country Name"].unique(),
    default=["India", "China", "United States"]
)

year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=int(data["Year"].min()),
    max_value=int(data["Year"].max()),
    value=(1960, 2022)
)

# Filter data
filtered = data[
    (data["Country Name"].isin(countries)) &
    (data["Year"].between(year_range[0], year_range[1]))
]

# Line Chart - Population over Time
st.subheader("📈 Population Growth Over Time")
line_fig = px.line(
    filtered,
    x="Year",
    y="Population",
    color="Country Name",
    labels={"Population": "Population"},
    template="plotly_white"
)
st.plotly_chart(line_fig, use_container_width=True)

# Bar Chart - Latest Year Comparison
latest_year = year_range[1]
st.subheader(f"📊 Population Comparison in {latest_year}")
latest_data = filtered[filtered["Year"] == latest_year]
bar_fig = px.bar(
    latest_data,
    x="Country Name",
    y="Population",
    color="Country Name",
    text="Population",
    template="plotly_white"
)
bar_fig.update_traces(texttemplate='%{text:.2s}', textposition="outside")
st.plotly_chart(bar_fig, use_container_width=True)

# Histogram - Distribution of Population
st.subheader("📉 Distribution of Population (Selected Countries)")
hist_fig = px.histogram(
    filtered,
    x="Population",
    color="Country Name",
    nbins=20,
    template="plotly_white"
)
st.plotly_chart(hist_fig, use_container_width=True)

st.markdown("✅ Data Source: [World Bank - Total Population](https://data.worldbank.org/indicator/SP.POP.TOTL)")
