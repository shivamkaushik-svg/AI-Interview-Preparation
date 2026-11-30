
import streamlit as st

# =============================
# Page Configuration
# =============================

st.set_page_config(
    page_title="AI Mock Interview",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.sidebar import show_sidebar
from database import save_interview_result

from ai.interview_engine import (
    start_interview,
    start_mcq_interview,
    check_answer
)

show_sidebar()


# =============================
# CSS
# =============================

st.markdown(
    """
    <style>
    .score-box {
        font-size: 40px;
        font-weight: bold;
        text-align: center;
        padding: 20px;
        border-radius: 15px;
        background: #f0f2f6;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =============================
# Login Check
# =============================

if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()


# =============================
# Title
# =============================

st.title("🎤 AI Mock Interview")

st.write(
    "Practice interview with AI and improve your skills."
)

st.divider()


# =============================
# Session State
# =============================

defaults = {
    "question": None,
    "result": None,
    "mcq": None,
    "interview_mode": "Descriptive",
    "mcq_submitted": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =============================
# Interview Settings
# =============================

st.subheader("📚 Interview Settings")

subject = st.text_input(
    "Enter Subject / Technology",
    placeholder="Python, Machine Learning, React, DBMS"
)

topic = st.text_input(
    "Enter Specific Topic (Optional)",
    placeholder="OOP, Functions, Loops, SQL Joins"
)

level = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

mode = st.selectbox(
    "Select Interview Mode",
    ["Descriptive", "MCQ"]
)


# =============================
# Generate Question
# =============================

if st.button(
    "🎯 Generate AI Question",
    use_container_width=True
):

    if not subject.strip():

        st.warning("Please enter subject first.")

    else:

        st.session_state.question = None
        st.session_state.mcq = None
        st.session_state.result = None
        st.session_state.mcq_submitted = False
        st.session_state.interview_mode = mode

        with st.spinner("Groq AI generating question..."):

            if mode == "Descriptive":

                question = start_interview(
                    subject.strip(),
                    level,
                    topic.strip() or None
                )

                if question and not question.startswith(
                    ("Error:", "Connection Error:")
                ):

                    st.session_state.question = question

                else:

                    st.error(question or "Unable to generate question.")

            else:

                mcq = start_mcq_interview(
                    subject.strip(),
                    level,
                    topic.strip() or None
                )

                if isinstance(mcq, dict) and "error" not in mcq:

                    st.session_state.mcq = mcq

                else:

                    st.error(
                        mcq.get("error", "Unable to generate MCQ.")
                        if isinstance(mcq, dict)
                        else "Invalid MCQ response."
                    )


# =============================
# Descriptive Interview
# =============================

if (
    st.session_state.question
    and st.session_state.interview_mode == "Descriptive"
):

    st.subheader("❓ Interview Question")

    st.info(st.session_state.question)

    answer = st.text_area(
        "✍️ Your Answer",
        height=200,
        placeholder="Write your answer here...",
        key="descriptive_answer"
    )

    if st.button(
        "🚀 Evaluate Answer",
        use_container_width=True
    ):

        if not answer.strip():

            st.warning("Please write your answer.")

        else:

            with st.spinner("AI evaluating your answer..."):

                result = check_answer(
                    st.session_state.question,
                    answer,
                    subject.strip()
                )

                if not isinstance(result, dict):

                    st.error("Invalid evaluation response.")

                else:

                    st.session_state.result = result

                    history_subject = (
                        f"{subject.strip()} | {topic.strip()}"
                        if topic.strip()
                        else subject.strip()
                    )

                    save_interview_result(
                        user_id=st.session_state.user["id"],
                        subject=history_subject,
                        job_role=subject.strip(),
                        question=st.session_state.question,
                        answer=answer,
                        score=result.get("score", 0),
                        feedback=result.get("feedback", ""),
                        strengths=", ".join(result.get("strengths", [])),
                        weaknesses=", ".join(result.get("weaknesses", [])),
                        improvements=", ".join(result.get("improvements", []))
                    )

                    st.success("Interview saved successfully ✅")


# =============================
# MCQ Interview
# =============================

if st.session_state.mcq:

    mcq = st.session_state.mcq

    st.subheader("❓ MCQ Interview Question")

    st.info(mcq["question"])

    options = mcq["options"]

    selected_option = st.radio(
        "Select your answer:",
        options=["A", "B", "C", "D"],
        format_func=lambda option: (
            f"{option}. {options[option]}"
        ),
        key="mcq_answer"
    )

    if st.button(
        "🚀 Submit MCQ Answer",
        use_container_width=True
    ):

        if st.session_state.mcq_submitted:

            st.warning("You have already submitted this answer.")

        else:

            correct_answer = mcq["correct_answer"]

            is_correct = selected_option == correct_answer

            score = 100 if is_correct else 0

            st.session_state.result = {
                "score": score,
                "level": "Correct" if is_correct else "Incorrect",
                "strengths": (
                    ["Correct answer selected."]
                    if is_correct else []
                ),
                "weaknesses": (
                    []
                    if is_correct
                    else ["Incorrect answer selected."]
                ),
                "improvements": [
                    "Review the topic and understand the concept."
                ],
                "feedback": mcq.get("explanation", "")
            }

            history_subject = (
                f"{subject.strip()} | {topic.strip()}"
                if topic.strip()
                else subject.strip()
            )

            save_interview_result(
                user_id=st.session_state.user["id"],
                subject=history_subject,
                job_role=subject.strip(),
                question=mcq["question"],
                answer=f"{selected_option}. {options[selected_option]}",
                score=score,
                feedback=mcq.get("explanation", ""),
                strengths=", ".join(
                    st.session_state.result["strengths"]
                ),
                weaknesses=", ".join(
                    st.session_state.result["weaknesses"]
                ),
                improvements=", ".join(
                    st.session_state.result["improvements"]
                )
            )

            st.session_state.mcq_submitted = True

            st.success("MCQ result saved successfully ✅")

    # Show MCQ answer after submission

    if st.session_state.mcq_submitted:

        correct_answer = mcq["correct_answer"]

        st.subheader("📌 Correct Answer")

        st.success(
            f"{correct_answer}. {options[correct_answer]}"
        )

        st.subheader("💡 Explanation")

        st.info(mcq.get("explanation", "No explanation available."))


# =============================
# Show Evaluation Result
# =============================

if st.session_state.result:

    result = st.session_state.result

    st.divider()

    st.subheader("📊 AI Evaluation Result")

    st.markdown(
        f"""
        <div class="score-box">
            ⭐ Score : {result.get('score', 0)} / 100
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("🏆 Performance Level")

    performance_level = result.get("level", "Average")

    if performance_level in ["Excellent", "Correct"]:

        st.success(performance_level)

    elif performance_level == "Good":

        st.info(performance_level)

    else:

        st.warning(performance_level)

    st.subheader("✅ Strengths")

    for item in result.get("strengths", []):
        st.write("•", item)

    st.subheader("⚠️ Weaknesses")

    for item in result.get("weaknesses", []):
        st.write("•", item)

    st.subheader("💡 Improvements")

    for item in result.get("improvements", []):
        st.write("•", item)

    st.subheader("📝 Detailed Feedback")

    st.info(
        result.get("feedback", "No feedback available")
    )
