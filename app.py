
# Home Page


# Import Streamlit
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="SenseiPrepAI",
    page_icon="🎯",
    layout="wide"
)

# Main Title
st.title("🎯 SenseiPrepAI")

st.subheader("Your Personal AI Interview Preparation Platform")


# Welcome Section


st.markdown("""
Welcome to **SenseiPrepAI**.

This platform helps you prepare for technical and HR interviews using AI.

### Features Available

- 💬 Interview Chat
- 📄 Resume Analyzer
- 👨‍💼 HR Interview
- 📊 Performance Dashboard

---

### 📌 How to Use

1. Open the **sidebar** on the left.
2. Select any feature.
3. Start practicing interviews with AI.

👈 **Choose a page from the sidebar to begin.**
""")

# Footer
st.divider()

st.caption("Made with ❤️ using Streamlit, Agno & Groq")