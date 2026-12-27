import streamlit as st

st.title("My Shop Khata")
customer = st.text_input("Customer Name")
amount = st.number_input("Amount (₹)", min_value=0)
status = st.selectbox("Status", ["Paid", "Pending"])
st.button("Save Entry")
