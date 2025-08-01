import streamlit as st
import pandas as pd

st.title("IAM Access Metrics Dashboard")

# Simulated data
data = pd.DataFrame({
    "Username": ["user1", "user2", "user3"],
    "Login_Failures": [3, 1, 5]
})

st.write("Login Failure Data")
st.dataframe(data)
