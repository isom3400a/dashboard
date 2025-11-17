import streamlit as st

st.title("Retail Business Dashboard")

st.header("header")
st.write("Message")

st.number_input("Enter monthly sales traget (in USD):",
                min_value=0,
                max_value=100000,
                value=50000)
