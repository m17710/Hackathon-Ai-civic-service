import sys
from pathlib import Path

import requests
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from frontend.api_client import BASE_URL, get_analytics_summary, health_check, submit_complaint


@st.cache_data(show_spinner=False)
def get_api_status():
    try:
        return health_check()
    except Exception:
        return {"status": "unavailable"}


def render_home():
    st.title("AI Smart Civic Services")
    st.write("Report civic issues, track service trends, and get AI help in one place.")

    health = get_api_status()
    st.caption(f"API status: {health.get('status', 'unknown')}")

    st.subheader("What you can do")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.info("📝 Report a complaint")
    with col2:
        st.info("📊 Review dashboard insights")
    with col3:
        st.info("🤖 Use the civic assistant")
    with col4:
        st.info("⚡ Track service updates")


def render_report_complaint():
    st.subheader("📝 Report Complaint")
    st.write("Submit a new civic complaint for the city team to review.")

    with st.form("complaint_form"):
        title = st.text_input("Title")
        description = st.text_area("Description")
        ward = st.text_input("Ward")
        location = st.text_input("Location")
        submitted = st.form_submit_button("Submit Complaint")

    if submitted:
        if title and description:
            payload = {
                "title": title,
                "description": description,
                "ward": ward or None,
                "location": location or None,
            }
            try:
                result = submit_complaint(payload)
                st.success("Complaint submitted successfully")
                st.json(result)
            except Exception as exc:
                st.error(f"Submission failed: {exc}")
        else:
            st.warning("Please provide both a title and a description.")


def render_dashboard():
    st.subheader("📊 Dashboard")
    st.write("Live analytics for civic complaints and service trends.")

    try:
        analytics = get_analytics_summary()
    except Exception as exc:
        st.error(f"Unable to load dashboard data: {exc}")
        return

    summary = analytics.get("summary", {})
    total = summary.get("total_complaints", 0)
    categories = summary.get("categories", {})
    priorities = summary.get("priorities", {})
    statuses = summary.get("statuses", {})

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Complaints", total)
    with col2:
        st.metric("Top Category", max(categories.items(), key=lambda item: item[1])[0] if categories else "None")
    with col3:
        st.metric("Open Complaints", statuses.get("open", 0))

    if categories:
        st.bar_chart(categories)

    if priorities:
        st.subheader("Priority Distribution")
        st.bar_chart(priorities)

    if statuses:
        st.subheader("Status Distribution")
        st.bar_chart(statuses)


def render_chatbot():
    st.subheader("🤖 Civic Assistant")
    st.write("Ask for help with complaints, city services, or next steps.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input("Ask the assistant")
    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        try:
            response = requests.post(
                f"{BASE_URL}/admin/chat",
                json={"message": user_input},
                timeout=20,
            )
            response.raise_for_status()
            reply = response.json().get("reply", "No response.")
        except Exception as exc:
            reply = f"Assistant is unavailable right now: {exc}"

        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)


st.set_page_config(page_title="AI Civic Services", page_icon="🏙️")

st.sidebar.title("Navigation")
pages = ["Home", "Report Complaint", "Dashboard", "Chatbot"]
selection = st.sidebar.radio("Go to", pages, index=0, key="page_selector")
st.sidebar.divider()
st.sidebar.caption("AI Smart Civic Services")

if selection == "Home":
    render_home()
elif selection == "Report Complaint":
    render_report_complaint()
elif selection == "Dashboard":
    render_dashboard()
else:
    render_chatbot()
