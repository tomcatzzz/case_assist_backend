# streamlit_app.py
import streamlit as st
import pandas as pd
import requests

import base64

def get_base64_image(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()


logo_base64 = get_base64_image("ey-logo-black.png")


# ---------------- CONFIG ----------------
API_URL = "https://case-assist-backend.onrender.com/chat"

st.set_page_config(
    page_title="EY Case Assist",
    page_icon="🕵️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown(
    """
    <style>
        /* Animated gradient background */
        .stApp {
            background: linear-gradient(
                -45deg,
                #f5f7fb,
                #e8eefc,
                #eef2ff,
                #f1f5f9
            );
            background-size: 400% 400%;
            animation: gradientBG 18s ease infinite;
        }

        @keyframes gradientBG {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Titles */
        .main-title {
            font-size: 36px;
            font-weight: 700;
            color: #111827;
        }

        .subtitle {
            color: #4b5563;
            margin-bottom: 20px;
        }

        /* Card layout */
        .card {
            padding: 20px;
            border-radius: 14px;
            background-color: #ffffff;
            box-shadow: 0 6px 18px rgba(0,0,0,0.06);
            margin-bottom: 20px;
        }

        /* Answer highlight */
        .answer-box {
            background-color: #eef4ff;
            border-left: 6px solid #2563eb;
            padding: 16px;
            border-radius: 10px;
            color: #1f2937;
        }

        /* Buttons */
        .stButton>button {
            background-color: #2563eb;
            color: white;
            border-radius: 10px;
            padding: 0.6em 1em;
            font-weight: 600;
        }

        .stButton>button:hover {
            background-color: #1e40af;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #e5e7eb;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# ---------------- HEADER ----------------

st.markdown(
    f"""
    <div style="display:flex; align-items:center; gap:15px;">
        <img src="data:image/png;base64,{logo_base64}" width="48">
        <div class="main-title">Case Assist & Fraud Detection</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload your case data and ask intelligent investigation questions</div>',
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙️ Controls")
    uploaded_file = st.file_uploader("📂 Upload CSV file", type=["csv"])
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown(
        """
        - AI-assisted case analysis  
        - Fraud pattern detection  
        - Investigation-ready insights  
        """
    )

# ---------------- PREDEFINED QUESTIONS ----------------
PREDEFINED_QUESTIONS = [
    "Select an investigation question...",
    "Are there any suspicious or unusual patterns in the data?",
    "Which transactions look like potential fraud?",
    "Are there duplicate or repeated transactions?",
    "Which entities appear most frequently and why?",
    "Are there outliers or anomalies that need investigation?",
    "Summarize key risks present in this dataset",
    "Which cases should be prioritized for review?"
]

# ---------------- MAIN CONTENT ----------------
df_text = None

if uploaded_file:
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📊 Uploaded Data Preview")

        df = pd.read_csv(uploaded_file)
        st.dataframe(df.head(), use_container_width=True)

        df_text = df.head(20).to_markdown(index=False)
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- QUESTION INPUT ----------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("❓ Investigation Question")

    selected_question = st.selectbox(
        "Choose a predefined question",
        PREDEFINED_QUESTIONS
    )

    prompt = st.text_input(
        "Or refine / write your own question",
        value="" if selected_question.startswith("Select") else selected_question,
        placeholder="Type a custom investigation question here"
    )

    send_btn = st.button("🚀 Analyze", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- API CALL ----------------
if send_btn and prompt:
    if not df_text:
        st.warning("⚠️ Please upload a CSV file first.")
    else:
        payload = {
            "prompt": prompt,
            "dataframe": df_text
        }

        with st.spinner("🤖 Analyzing data..."):
            try:
                response = requests.post(API_URL, json=payload)

                if response.status_code == 200:
                    st.subheader("🧠 AI Findings")
                    st.markdown(
                        f"""
                        <div class="answer-box">
                            {response.json().get("response", "No response")}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    st.error("❌ Backend error. Please try again.")

            except Exception as e:
                st.error(f"🚨 Connection error: {e}")
