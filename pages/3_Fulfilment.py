import streamlit as st
import plotly.express as px
from services.orders import get_cancellation_by_fulfilment

st.title("Fulfilment and Cancellations")

df = get_cancellation_by_fulfilment()

st.subheader("Cancellations rate by Fulfilment Type")
st.plotly_chart(
        px.bar(df, x="fulfilment", y="cancel_rate_pct", text="cancel_rate_pct"),
    use_container_width=True,
)
st.dataframe(df, use_container_width=True)

st.download_button(
    "Download CSV",
    df.to_csv(index=False).encode("utf-8"),
    file_name="cancellations.csv",
    mime="text/csv",
)