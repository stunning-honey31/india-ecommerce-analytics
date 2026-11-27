import streamlit as st
import plotly.express as px
from services.sales import get_top_categories, get_size_distribution

st.title("Products")

st.subheader("Top categories by revenue")
cats = get_top_categories()
st.plotly_chart(px.bar(cats, x="category", y="revenue"), use_container_width=True)

st.subheader("Units sold by size")
sizes = get_size_distribution()
st.plotly_chart(px.bar(sizes, x="size", y="units"), use_container_width=True)
