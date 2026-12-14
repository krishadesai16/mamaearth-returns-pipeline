import json
import subprocess
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Mamaearth Returns & Growth Intelligence",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 Mamaearth Returns & Growth Intelligence Pipeline")
st.caption("Capstone Project — Data Analytics with AI & Gen AI | E&ICT Academy, IIT Roorkee | Krisha Desai")

# Automatically run the 3-layer pipeline if generated outputs are missing
if not Path("narrator/findings.json").exists() or not Path("visualizations/return_rate_by_payment.png").exists():
    with st.spinner("Running 3-Layer SQL → Python → Narrator Pipeline..."):
        subprocess.run(["python", "sql/run_sql.py"], check=True)
        subprocess.run(["python", "analysis/clean_and_eda.py"], check=True)
        subprocess.run(["python", "analysis/visualize.py"], check=True)

# Top KPI Cards
st.subheader("📊 Executive KPI Summary")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cleaned Revenue", "INR 97,358.30", "-INR 2,501.90 duplicates")
c2.metric("COD Return Rate", "44.4%", "vs 14.7% Card / 18.9% UPI")
c3.metric("Highest-Risk Cohort", "Tier-2 COD (54.5%)", "12 of 22 orders returned")
c4.metric("True Organic Peak", "March 2026", "INR 20,318.90 (excl. bulk)")

st.divider()

# Side-by-Side Visualizations
st.subheader("📈 Analytical Visuals")
col1, col2 = st.columns(2)
with col1:
    st.markdown("**Return Rate by Payment Method**")
    st.image("visualizations/return_rate_by_payment.png", use_container_width=True)
with col2:
    st.markdown("**Apparent vs. Outlier-Corrected Monthly Revenue**")
    st.image("visualizations/monthly_revenue_trend.png", use_container_width=True)

st.divider()

# Interactive SCR Executive Narrator
st.subheader("🤖 GenAI Executive SCR Narrative")
mode = st.radio(
    "Select Narrator Engine:",
    ["Deterministic Offline Verified Mode (Zero API Cost)", "Live Gemini API Mode"],
    horizontal=True
)

if st.button("Generate / Refresh SCR Brief"):
    cmd = ["python", "narrator/generate_narrative.py"]
    if mode.startswith("Deterministic"):
        cmd.append("--offline")
    with st.spinner("Generating SCR narrative..."):
        subprocess.run(cmd, check=True)

if Path("narrator/sample_output.txt").exists():
    st.code(Path("narrator/sample_output.txt").read_text(encoding="utf-8"), language="text")
