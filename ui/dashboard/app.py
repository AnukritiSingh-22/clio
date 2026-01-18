import os
import json
import pandas as pd
import streamlit as st
import plotly.express as px

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="CLIO — Cognitive Load Inference System",
    layout="wide"
)

st.title("CLIO — Cognitive Load Inference System")
st.caption("Current session analysis")

# ------------------ LOAD ACTIVE SESSION ------------------
ACTIVE_SESSION_FILE = "data/processed/active_session.txt"

if not os.path.exists(ACTIVE_SESSION_FILE):
    st.warning("No active session found. Run the backend first.")
    st.stop()

with open(ACTIVE_SESSION_FILE, "r") as f:
    session_id = f.read().strip()

session_path = os.path.join("data", "processed", session_id)

if not os.path.exists(session_path):
    st.error("Active session directory not found.")
    st.stop()

# ------------------ LOAD SNAPSHOTS ------------------
snapshots = []
for file in sorted(os.listdir(session_path)):
    if file.startswith("snapshot_") and file.endswith(".json"):
        with open(os.path.join(session_path, file)) as f:
            snapshots.append(json.load(f))

if not snapshots:
    st.warning("No snapshots found for this session yet.")
    st.stop()

df = pd.DataFrame([
    {
        "time": i,
        "cli": s["cli"],
        "confidence": s["confidence"],
        "regime": s["regime"]
    }
    for i, s in enumerate(snapshots)
])

# ------------------ LOAD SUMMARY ------------------
summary_path = os.path.join(session_path, "summary.json")
summary = {}

if os.path.exists(summary_path):
    with open(summary_path) as f:
        summary = json.load(f)

# ------------------ METRICS ------------------
focused_pct = (df["regime"] == "focused").mean() * 100
strained_pct = (df["regime"] == "strained").mean() * 100
fragmented_pct = (df["regime"] == "fragmented").mean() * 100

avg_cli = df["cli"].mean()
peak_cli = df["cli"].max()

# ------------------ LAYOUT ------------------

# === ROW 1: Time-series graphs ===
col1, col2 = st.columns(2)

with col1:
    fig_cli = px.line(
        df,
        x="time",
        y="cli",
        title="Cognitive Load Over Time",
        markers=True
    )
    fig_cli.update_layout(height=350)
    st.plotly_chart(fig_cli, use_container_width=True)

with col2:
    fig_conf = px.line(
        df,
        x="time",
        y="confidence",
        title="Model Confidence Over Time",
        markers=True
    )
    fig_conf.update_layout(height=350)
    st.plotly_chart(fig_conf, use_container_width=True)

# === ROW 2: Distribution + Summary ===
col3, col4 = st.columns(2)

with col3:
    regime_counts = df["regime"].value_counts().reset_index()
    regime_counts.columns = ["regime", "count"]

    fig_regime = px.pie(
        regime_counts,
        names="regime",
        values="count",
        title="Cognitive Regime Distribution",
        hole=0.45
    )
    fig_regime.update_layout(height=320)
    st.plotly_chart(fig_regime, use_container_width=True)

with col4:
    st.subheader("Session Summary")

    st.metric("Focus %", f"{focused_pct:.1f}%")
    st.metric("Fragmentation %", f"{fragmented_pct:.1f}%")
    st.metric("Average CLI", f"{avg_cli:.2f}")
    st.metric("Peak CLI", f"{peak_cli:.2f}")

    if summary:
        st.divider()
        st.caption("Interpretation")
        for k, v in summary.items():
            st.write(f"• **{k.replace('_',' ').title()}**: {v}")