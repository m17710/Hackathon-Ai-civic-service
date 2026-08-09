import streamlit as st
from frontend.api_client import get_complaints

st.title("Admin Dashboard")
st.write("Complaint queue pulled from the backend database.")

try:
    complaints = get_complaints()
    if complaints:
        st.dataframe(complaints)
    else:
        st.info("No complaints found yet.")
except Exception as exc:
    st.error(f"Unable to load complaints: {exc}")
