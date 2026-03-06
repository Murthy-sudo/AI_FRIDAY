import streamlit as st
import json
import random
import datetime
import pandas as pd
import altair as alt
from openai import OpenAI

# --- Helper Functions ---
def generate_incident():
    incidents = [
        {"service":"API Gateway","issue":"High latency","resolution":"Scale up nodes","severity":"High"},
        {"service":"Database","issue":"Connection timeout","resolution":"Restart DB cluster","severity":"Critical"},
        {"service":"Cache","issue":"Memory leak","resolution":"Flush cache & patch","severity":"Medium"},
        {"service":"Auth Service","issue":"Token expiry mismatch","resolution":"Sync clock & refresh tokens","severity":"Low"}
    ]
    incident = random.choice(incidents)
    return {
        "incident_id": random.randint(1000,9999),
        "timestamp": datetime.datetime.now().isoformat(),
        "service": incident["service"],
        "issue": incident["issue"],
        "resolution_hint": incident["resolution"],
        "severity": incident["severity"]
    }

def summarize_incident(incident_text, api_key):
    client = OpenAI(api_key=api_key)
    prompt = f"""
    Incident details: {incident_text}
    Task: Summarize the incident in 3 lines and suggest 2 resolution steps.
    """
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content

# --- Streamlit UI ---
st.set_page_config(page_title="Incident AI Assistant", layout="wide")
st.title("🚨 Incident AI Assistant")

api_key = st.sidebar.text_input("Enter API Key", type="password")

tab1, tab2, tab3 = st.tabs(["📥 Ingestion", "🤖 AI Assistant", "📊 Analytics"])

# --- Tab 1: Ingestion ---
with tab1:
    st.header("Upload or Generate Incident Logs")
    uploaded_file = st.file_uploader("Upload JSON/Text Incident Log")
    if uploaded_file:
        if uploaded_file.name.endswith(".json"):
            incident = json.load(uploaded_file)
        else:
            incident = uploaded_file.read().decode("utf-8")
        st.json(incident)
    if st.button("Generate Synthetic Incident"):
        incident = generate_incident()
        st.session_state.setdefault("incidents", []).append(incident)
        st.json(incident)

# --- Tab 2: AI Assistant ---
with tab2:
    st.header("Summarize & Recommend")
    if api_key:
        incident_text = st.text_area("Paste incident details here")
        if st.button("Analyze Incident"):
            summary = summarize_incident(incident_text, api_key)
            st.write("### Summary & Recommendations")
            st.write(summary)
    else:
        st.warning("Please enter your API key in the sidebar.")

# --- Tab 3: Analytics ---
with tab3:
    st.header("Incident Analytics Dashboard")
    if "incidents" in st.session_state and st.session_state["incidents"]:
        df = pd.DataFrame(st.session_state["incidents"])

        # Severity distribution
        severity_chart = alt.Chart(df).mark_arc().encode(
            theta="count():Q",
            color="severity:N"
        ).properties(title="Severity Distribution")

        # Incident frequency by service
        service_chart = alt.Chart(df).mark_bar().encode(
            x="service:N",
            y="count():Q",
            color="service:N"
        ).properties(title="Incidents by Service")

        # Resolution recommendation counts
        resolution_chart = alt.Chart(df).mark_bar().encode(
            x="resolution_hint:N",
            y="count():Q",
            color="resolution_hint:N"
        ).properties(title="Resolution Recommendations")

        st.altair_chart(severity_chart, use_container_width=True)
        st.altair_chart(service_chart, use_container_width=True)
        st.altair_chart(resolution_chart, use_container_width=True)
    else:
        st.info("No incidents yet. Generate or upload incidents in Tab 1.")
