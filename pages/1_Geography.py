import streamlit as st
import plotly.express as px
from services.sales import get_orders_by_state

st.title("Geography")

df = get_orders_by_state()

st.subheader("Top 15 states by orders")
top = df.head(15)
st.plotly_chart(px.bar(top, x="ship_state", y="orders"), use_container_width=True)

st.subheader("All states")
st.dataframe(df, use_container_width=True)

st.download_button(
    "Download CSV",
    df.to_csv(index=False).encode("utf-8"),
    file_name="orders_by_state.csv",
    mime="text/csv",
)