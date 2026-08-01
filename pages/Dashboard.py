import streamlit as st

st.title("📊 AI Performance Dashboard")

st.divider()

st.subheader("📄 Resume Analysis")

if "resume_report" in st.session_state:
    st.markdown(st.session_state.resume_report)
else:
    st.info("No Resume Analysis Available")

st.divider()

st.subheader("🎤 HR Interview")

if "hr_report" in st.session_state:
    st.markdown(st.session_state.hr_report)
else:
    st.info("No HR Interview Completed")

st.divider()

st.subheader("💻 Coding Interview")

if "coding_report" in st.session_state:
    st.markdown(st.session_state.coding_report)
else:
    st.info("No Coding Interview Completed")