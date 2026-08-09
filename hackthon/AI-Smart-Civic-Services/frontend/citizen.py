import streamlit as st
from frontend.api_client import submit_complaint

st.title("Citizen Portal")

st.write("Log your civic issue and preview the suggested category and urgency from the backend.")

with st.form("citizen_form"):
    title = st.text_input("Title")
    description = st.text_area("Describe the issue")
    submitted = st.form_submit_button("Submit issue")

if submitted and title and description:
    payload = {"title": title, "description": description}
    try:
        result = submit_complaint(payload)
        st.success("Complaint submitted")
        st.json(result)
    except Exception as exc:
        st.error(f"Submission failed: {exc}")
