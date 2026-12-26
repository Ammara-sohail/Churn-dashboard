import streamlit as st
from auth import show_auth_page
from dashboard import show_dashboard

st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if st.session_state["logged_in"]:
    st.sidebar.success(
        f"Welcome, {st.session_state['username']}"
    )

    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state.pop("username", None)
        st.rerun()

    show_dashboard()

else:
    show_auth_page()