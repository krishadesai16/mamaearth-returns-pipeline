import subprocess
import gradio as gr
from pathlib import Path

# Run 3-layer pipeline automatically if generated outputs are missing
if not Path("narrator/findings.json").exists() or not Path("visualizations/return_rate_by_payment.png").exists():
    subprocess.run(["python", "sql/run_sql.py"], check=True)
    subprocess.run(["python", "analysis/clean_and_eda.py"], check=True)
    subprocess.run(["python", "analysis/visualize.py"], check=True)

def generate_brief(mode):
    cmd = ["python", "narrator/generate_narrative.py"]
    if mode.startswith("Deterministic"):
        cmd.append("--offline")
    subprocess.run(cmd, check=True)
    return Path("narrator/sample_output.txt").read_text(encoding="utf-8")

with gr.Blocks(title="Mamaearth Returns & Growth Intelligence") as demo:
    gr.Markdown("# 🌿 Mamaearth Returns & Growth Intelligence Pipeline")
    gr.Markdown("**Capstone Project — Data Analytics with AI & Gen AI | E&ICT Academy, IIT Roorkee | Krisha Desai**")

    gr.Markdown(
        "### 📊 Executive KPI Summary\n"
        "- **Cleaned Revenue:** `INR 97,358.30` *(reconciled from INR 99,860.20; -INR 2,501.90 from 5 duplicates)*\n"
        "- **COD Return Rate:** `44.4%` *(vs 14.7% Card and 18.9% UPI)*\n"
        "- **Highest-Risk Cohort:** `Tier-2 COD (54.5%)` *(12 of 22 orders returned)*\n"
        "- **True Organic Peak:** `March 2026` at `INR 20,318.90` *(after isolating January bulk orders)*"
    )

    with gr.Row():
        gr.Image("visualizations/return_rate_by_payment.png", label="Return Rate by Payment Method")
        gr.Image("visualizations/monthly_revenue_trend.png", label="Apparent vs. Outlier-Corrected Revenue")

    gr.Markdown("### 🤖 GenAI Executive SCR Narrative")
    mode = gr.Radio(
        ["Deterministic Offline Verified Mode (Zero API Cost)", "Live Gemini API Mode"],
        value="Deterministic Offline Verified Mode (Zero API Cost)",
        label="Narrator Engine"
    )
    btn = gr.Button("Generate / Refresh SCR Brief")
    out = gr.Textbox(lines=14, label="Verified Executive Brief")
    btn.click(fn=generate_brief, inputs=mode, outputs=out)

demo.launch()
