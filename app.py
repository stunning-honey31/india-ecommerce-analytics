import streamlit as st
import plotly.express as px
from services.sales import get_revenue_by_month, get_kpis, get_states

st.set_page_config(page_title="India E-Commerce Analytics", layout="wide")
st.title("India E-Commerce Analytics")

# Sidebar filter
states = ["All"] + get_states()
selected = st.sidebar.selectbox("State", states)
state = None if selected == "All" else selected

# KPI cards (overall numbers)
kpi = get_kpis().iloc[0]
c1, c2, c3 = st.columns(3)
c1.metric("Total orders", f"{int(kpi['total_orders']):,}")
st.write(kpi)
c2.metric("Revenue", f"₹{kpi['total_revenue']:,.0f}")
c3.metric("Avg order value", f"₹{kpi['avg_order_value']:,.0f}")

# Monthly revenue chart, filtered by the selected state
title = "Monthly revenue" if state is None else f"Monthly revenue: {state}"
st.subheader(title)

df = get_revenue_by_month(state)
if df.empty:
    st.info("No data for this selection.")
else:
    st.plotly_chart(px.line(df, x="month", y="revenue"), use_container_width=True)