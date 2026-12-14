
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Analytics", page_icon="📊", layout="wide")

st.title("📊 Sales Analytics Dashboard")
st.caption("Redesigned dashboard | Sample data for demonstration")

data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [12000, 15000, 18000, 14000, 22000, 25000],
    "Orders": [120, 150, 180, 140, 220, 250]
})

# KPI cards
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{data['Sales'].sum():,}")
col2.metric("Total Orders", f"{data['Orders'].sum():,}")
col3.metric("Average Sales", f"₹{data['Sales'].mean():,.0f}")

st.divider()

# Monthly sales chart
st.subheader("Monthly Sales Performance")
fig = px.bar(
    data,
    x="Month",
    y="Sales",
    text="Sales",
    color="Sales",
    title="Monthly Sales Analysis"
)
fig.update_layout(showlegend=False)
st.plotly_chart(fig, use_container_width=True)

# Orders trend
st.subheader("Monthly Orders Trend")
st.line_chart(data.set_index("Month")["Orders"])

st.subheader("Sales Data")
st.dataframe(data, use_container_width=True)

st.success("Dashboard redesigned with clear KPIs and simple visualizations.")
