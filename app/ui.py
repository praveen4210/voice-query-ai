# app/ui.py

import streamlit as st
from models.text2sql_model import nl_to_sql
from app.db_utils import run_query
from models.speech_to_text import speech_to_text
import time

# -----------------------------------------------------
# PAGE CONFIG
# -----------------------------------------------------
st.set_page_config(
    page_title="VoiceQuery AI",
    page_icon="🎧",
    layout="wide"
)

# -----------------------------------------------------
# CUSTOM CSS
# -----------------------------------------------------
st.markdown("""
<style>

body {
    background-color: #f5f7fa;
}

.big-title {
    font-size: 42px;
    font-weight: 900;
    color: #2c3e50;
    text-align: center;
    margin-top: -10px;
}

.sub-title {
    font-size: 18px;
    color: #7f8c8d;
    text-align: center;
    margin-bottom: 25px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    box-shadow: 0px 3px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.run-btn {
    background-color: #4CAF50;
    color: white !important;
    padding: 12px 22px;
    font-size: 16px;
    border-radius: 8px;
}

.logo {
    display: block;
    margin-left: auto;
    margin-right: auto;
    width: 110px;
    margin-bottom: -10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------
# LOGO + BRANDING HEADER
# -----------------------------------------------------
st.markdown("<img src='app/logo.png' class='logo'/>", unsafe_allow_html=True)
st.markdown("<div class='big-title'>VoiceQuery AI</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Your voice-powered intelligent database assistant</div>", unsafe_allow_html=True)

st.write("")

# -----------------------------------------------------
# BODY LAYOUT
# -----------------------------------------------------
col1, col2 = st.columns([1, 2])

# ----------------- LEFT COLUMN -----------------
with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("⚙️ Input Mode")
    mode = st.radio(
        "Choose how you want to query:",
        ["🎤 Voice Input", "⌨️ Text Input"]
    )
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------- RIGHT COLUMN -----------------
with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("🔍 Query Panel")

    # -------------------------------------
    # VOICE MODE
    # -------------------------------------
    if mode == "🎤 Voice Input":
        if st.button("🎧 Start Listening"):
            with st.spinner("🎤 Listening… say your query"):
                text = speech_to_text()

            if text:
                st.success(f"🗣 You said: **{text}**")
                with st.spinner("🧠 Processing your query…"):
                    time.sleep(1)
                    sql_query = nl_to_sql(text)

                if sql_query:
                    st.code(sql_query, language="sql")
                    with st.spinner("📊 Fetching results…"):
                        time.sleep(1)
                        result = run_query(sql_query)
                    st.dataframe(result)
                else:
                    st.error("❌ Could not generate SQL.")
            else:
                st.warning("⚠ No speech detected.")

    # -------------------------------------
    # TEXT MODE
    # -------------------------------------
    else:
        user_text = st.text_input("Enter query:",
                                  placeholder="Example: Show employees in IT department")

        if st.button("Run Query"):
            with st.spinner("🧠 Understanding your query…"):
                time.sleep(1)
                sql_query = nl_to_sql(user_text)

            if sql_query:
                st.code(sql_query, language="sql")

                with st.spinner("📊 Fetching data…"):
                    time.sleep(1)
                    result = run_query(sql_query)

                st.dataframe(result)
            else:
                st.error("❌ Could not generate SQL.")

    st.markdown("</div>", unsafe_allow_html=True)
