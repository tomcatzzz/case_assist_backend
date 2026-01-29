# streamlit_app.py
import streamlit as st
import pandas as pd
import requests

API_URL = "https://case-assist-backend.onrender.com/chat"

st.set_page_config(page_title="Case Assist")
st.title("EY - Case Assist and Fraud Detection")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

df_text = None
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df.head())

    # Convert dataframe to markdown (LLM friendly)
    df_text = df.head(20).to_markdown(index=False)

prompt = st.text_input("Ask a question about the data")

if st.button("Send") and prompt:
    payload = {
        "prompt": prompt,
        "dataframe": df_text
    }

    response = requests.post(API_URL, json=payload)

    if response.status_code == 200:
        st.markdown("### 🤖 Answer")
        st.write(response.json()["response"])
    else:
        st.error("Backend error")
