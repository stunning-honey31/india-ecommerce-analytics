import streamlit as st
from services.orders import get_order_by_id, get_sample_order_ids

st.title("Order search")

samples = get_sample_order_ids()
st.caption("Not sure what to search? Try one of these order IDs:")
st.code("\n".join(samples))

order_id = st.text_input("Enter an order ID")

if order_id:
    result = get_order_by_id(order_id.strip())
    if result.empty:
        st.warning("No order found with that ID.")
    else:
        st.success(f"Found {len(result)} item(s)")
        st.dataframe(result, use_container_width=True)
        st.download_button(
            "Download CSV",
            result.to_csv(index=False).encode("utf-8"),
            file_name="order_details.csv",
            mime="text/csv",
        )