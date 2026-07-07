import streamlit as st
import pandas as pd
import os
import csv
from src.middleware import SecurityGateway

LOG_FILE = "llm_execution_logs.csv"

def init_log_file():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Prompt", "Sanitized", "PII Breached", "Guardrail Triggered", "Response", "Tokens", "Cost", "Latency"])

def append_to_log(m: dict):
    with open(LOG_FILE, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([m["timestamp"], m["raw_prompt"], m["sanitized_prompt"], m["pii_breached"], m["guardrail_triggered"], m["response"], m["tokens_used"], m["cost_usd"], m["latency_sec"]])

# UI Setup
st.set_page_config(page_title="Enterprise LLM Gateway Guardrail", layout="wide")
init_log_file()
gateway = SecurityGateway()

st.title("🛡️ Enterprise LLM Security Proxy & Observability Dashboard")
st.caption("Production-grade middleware layer protecting, sanitizing, and tracking LLM API orchestration cycles.")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Interactive LLM Proxy Playground")
    user_input = st.text_area("Submit user prompt directly to the secure gateway proxy:", height=150, placeholder="Try entering text with an email like test@company.com or a prompt injection trick...")
    
    if st.button("Submit Through Proxy Gateway", type="primary"):
        if user_input:
            with st.spinner("Processing middleware evaluations..."):
                payload = gateway.execute_llm_call(user_input)
                append_to_log(payload)
                
                # Render Realtime Interception Alerts
                if payload["pii_breached"]:
                    st.warning("⚠️ PII Guardrail Triggered: Sensitive communications automatically redacted.")
                if payload["guardrail_triggered"]:
                    st.error("🚨 Prompt Injection Blocked: Threat vector neutralised.")
                
                st.subheader("Gateway Intercepted Response")
                st.info(payload["response"])
        else:
            st.error("Prompt cannot be empty.")

with col2:
    st.subheader("Real-Time Infrastructure Observability Analytics")
    
    if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 50:
        df = pd.read_csv(LOG_FILE)
        
        # Display High Level KPIs
        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Total API Access Requests", len(df))
        kpi2.metric("Accumulated Cost Allocation", f"${df['Cost'].sum():.6f}")
        kpi3.metric("Avg Engine Latency", f"{df['Latency'].mean():.2f}s")
        
        st.markdown("---")
        st.subheader("Security Event Vector Records")
        st.dataframe(df.tail(10), use_container_width=True)
    else:
        st.info("System logs are clear. Trigger playground calls to visualize infrastructure state logs.")