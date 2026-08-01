import streamlit as st
from pypdf import PdfReader

from agents.resume_agent import resume_agent


# Resume Analyzer
st.title("📄 Resume Analyzer")

st.write(
    "Upload your resume in PDF format and let AI analyze it."
)

# ------------------------------------------
# Upload PDF
# ------------------------------------------

uploaded_file = st.file_uploader(
    "Choose your Resume",
    type=["pdf"]
)

# ------------------------------------------
# Show File Details
# ------------------------------------------

if uploaded_file:

    st.success("✅ Resume uploaded successfully!")

    st.write("### File Information")

    st.write(f"**Filename:** {uploaded_file.name}")
    st.write(f"**Size:** {uploaded_file.size / 1024:.2f} KB")

    if st.button("🔍 Analyze Resume"):

        st.info("Analyzing your resume...")

        reader = PdfReader(uploaded_file)

        resume_text = ""

        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text + "\n"

        with st.spinner("🤖 AI is analyzing your resume..."):

            response = resume_agent.run(resume_text)

        st.success("✅ Resume Analysis Completed!")

        st.markdown(response.content)