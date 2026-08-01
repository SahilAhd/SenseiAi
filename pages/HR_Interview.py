import streamlit as st
from agents.interview_agent import interview_agent
from utils.report import generate_report
from utils.score import evaluate_answer

# Page Configuration

st.title(" AI HR Interview")

st.write(
    "Practice a realistic HR interview with an AI interviewer."
)


# Session State

if "messages" not in st.session_state:
    st.session_state.messages = []

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

if "current_question" not in st.session_state:
    st.session_state.current_question = ""

if "scores" not in st.session_state:
    st.session_state.scores = {
        "communication": 0,
        "confidence": 0,
        "technical": 0,
        "leadership": 0,
        "feedback": ""
    }

scores = st.session_state.scores

# Interview Status

if st.session_state.interview_started:
    st.success("🟢 Interview Running")
else:
    st.info("🎙️ Click 'Start Interview' to begin.")

# Sidebar

with st.sidebar:

    st.title("📊 Live Interview Dashboard")

    if st.session_state.interview_started:
        st.success("🟢 Interview Running")
    else:
        st.warning("🔴 Interview Not Started")

    st.divider()

    st.metric("Communication", f'{scores["communication"]}/10')
    st.metric("Confidence", f'{scores["confidence"]}/10')
    st.metric("Technical", f'{scores["technical"]}/10')
    st.metric("Leadership", f'{scores["leadership"]}/10')

    st.divider()

    st.info("🤖 Powered by Agno + Groq + Llama 3.3")


# Start Interview

if not st.session_state.interview_started:

    if st.button("Start Interview", use_container_width=True):

        st.session_state.interview_started = True

        response = interview_agent.run(
            "Start the HR interview by greeting the candidate and ask only the first interview question."
        )

        st.session_state.current_question = response.content

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response.content,
            }
        )

        st.rerun()


# Display Chat
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat Input
if st.session_state.interview_started:

    user_prompt = st.chat_input("Type your answer...")

    if user_prompt:

        # Show user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_prompt,
            }
        )

        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Evaluate answer
        with st.spinner("🤖 Evaluating your answer..."):

            scores = evaluate_answer(
                st.session_state.current_question,
                user_prompt
            )

            st.session_state.scores = scores

            # Ask next interview question
            response = interview_agent.run(user_prompt)

        # Save next question
        st.session_state.current_question = response.content

        # Save AI response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response.content,
            }
        )

        st.rerun()

# ==========================================
# End Interview
# ==========================================

st.divider()

if st.session_state.interview_started:

    if st.button("🛑 End Interview"):

        with st.spinner("Preparing interview evaluation..."):

            response = interview_agent.run(
                "The candidate has ended the interview. Give the complete interview evaluation according to your instructions."
            )

        st.subheader("📊 AI Interview Evaluation")

        st.markdown(response.content)

        st.divider()

        st.subheader("📄 Performance Summary")

        report = generate_report(st.session_state.scores)

        st.markdown(report)

        st.session_state.hr_report = report

        # Reset interview
        st.session_state.messages = []
        st.session_state.interview_started = False
        st.session_state.current_question = ""