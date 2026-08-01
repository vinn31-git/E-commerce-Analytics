import streamlit as st
import pandas as pd
import sys
import os
import plotly.express as px

# Add the project root to sys.path so we can import src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.config import PROCESSED_DATA_FILE
from src.data_loader import load_csv
from src.analysis import calculate_kpis, top_performing_regions, monthly_sales_trend

# Configure the Streamlit page
st.set_page_config(page_title="Global Superstore Analytics", page_icon="🛒", layout="wide")

st.title("🛒 E-Commerce Sales Analytics Dashboard")
st.markdown("Interactive dashboard analyzing the **Global Superstore** dataset.")

@st.cache_data
def load_data():
    """Caches the loaded dataframe to improve performance."""
    df = load_csv(PROCESSED_DATA_FILE)
    # Ensure datetime parsing for dates
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

try:
    df = load_data()
except Exception as e:
    import traceback
    st.error(f"Failed to load dataset. Error: {type(e).__name__} - {e}")
    try:
        # Check if load_csv might have returned an empty dataframe
        temp_df = load_csv(PROCESSED_DATA_FILE)
        st.write("Debug info - is temp_df empty?", temp_df.empty)
        st.write("Debug info - columns:", list(temp_df.columns))
        st.write("Debug info - file exists?", os.path.exists(PROCESSED_DATA_FILE))
    except Exception as inner_e:
        st.write("Debug info - Error reading csv again:", str(inner_e))
    st.stop()

# ----------------- FILTERS -----------------
st.sidebar.header("🔍 Filters")

region = st.sidebar.multiselect("Select Region", options=df['Region'].unique(), default=df['Region'].unique())
category = st.sidebar.multiselect("Select Category", options=df['Category'].unique(), default=df['Category'].unique())
segment = st.sidebar.multiselect("Select Segment", options=df['Segment'].unique(), default=df['Segment'].unique())
state = st.sidebar.multiselect("Select State", options=df['State'].unique(), default=[]) # Empty default means all if not specified

# Apply Filters
filtered_df = df[
    (df['Region'].isin(region)) & 
    (df['Category'].isin(category)) & 
    (df['Segment'].isin(segment))
]

if state:
    filtered_df = filtered_df[filtered_df['State'].isin(state)]

# ----------------- KPI CARDS -----------------
st.markdown("### Key Performance Indicators")
kpis = calculate_kpis(filtered_df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${kpis.get('Total Sales', 0):,.2f}")
col2.metric("Total Profit", f"${kpis.get('Total Profit', 0):,.2f}")
col3.metric("Profit Margin", f"{kpis.get('Profit Margin (%)', 0):.2f}%")
col4.metric("Avg Order Value", f"${kpis.get('Average Order Value (AOV)', 0):,.2f}")

st.divider()

# ----------------- CHARTS -----------------
colA, colB = st.columns(2)

with colA:
    st.markdown("#### Monthly Sales Trend")
    trend_df = monthly_sales_trend(filtered_df)
    fig_trend = px.line(trend_df, x='Order Date', y='Sales', markers=True, title='Sales over Time')
    st.plotly_chart(fig_trend, use_container_width=True)

with colB:
    st.markdown("#### Regional Performance")
    region_df = top_performing_regions(filtered_df).reset_index()
    fig_region = px.bar(region_df, x='Region', y='Sales', color='Profit', title='Sales and Profit by Region')
    st.plotly_chart(fig_region, use_container_width=True)

st.markdown("#### Top Categories by Profit")
profit_df = filtered_df.groupby('Category')['Profit'].sum().reset_index().sort_values(by='Profit', ascending=False)
fig_cat = px.bar(profit_df, x='Profit', y='Category', orientation='h', title='Most Profitable Categories', color='Category')
st.plotly_chart(fig_cat, use_container_width=True)

st.markdown("---")
st.markdown("*Dashboard powered by Streamlit & Python.*")
