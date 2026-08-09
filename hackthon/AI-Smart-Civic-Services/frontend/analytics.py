import streamlit as st
from frontend.api_client import get_analytics_summary

st.title("Analytics")
st.write("Summary metrics from the backend service.")

try:
    summary = get_analytics_summary()
    st.json(summary)
except Exception as exc:
    st.error(f"Unable to load analytics: {exc}")
