from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
from database import save_interview_result

from ai.interview_engine import (
    start_interview,
    check_answer
)


# =============================
# Page Configuration
# =============================

st.set_page_config(
    page_title="AI Mock Interview",
    page_icon="🎤",
    layout="wide"
)


# =============================
# CSS
# =============================

st.markdown(
"""
<style>

.score-box{

font-size:40px;
font-weight:bold;
text-align:center;
padding:20px;
border-radius:15px;
background:#f0f2f6;

}

</style>
""",
unsafe_allow_html=True
)



# =============================
# Login Check
# =============================

if "user" not in st.session_state or st.session_state.user is None:

    st.warning(
        "Please login first."
    )

    st.stop()



# =============================
# Title
# =============================

st.title(
    "🎤 AI Mock Interview"
)

st.write(
    "Practice interview with AI and improve your skills."
)



st.divider()



# =============================
# Session State
# =============================

if "question" not in st.session_state:

    st.session_state.question = None


if "result" not in st.session_state:

    st.session_state.result = None



# =============================
# Interview Settings
# =============================

st.subheader(
    "📚 Interview Settings"
)


subject = st.text_input(

    "Enter Subject / Technology",

    placeholder="Python, Machine Learning, React, DBMS"

)


level = st.selectbox(

    "Select Difficulty",

    [
        "Easy",
        "Medium",
        "Hard"
    ]

)



# =============================
# Generate Question
# =============================

if st.button(
    "🎯 Generate AI Question",
    use_container_width=True
):


    if subject.strip() == "":


        st.warning(
            "Please enter subject first."
        )


    else:


        with st.spinner(
            "Groq AI generating question..."
        ):


            question = start_interview(

                subject,

                level

            )


            st.session_state.question = question

            st.session_state.result = None



# =============================
# Show Question
# =============================

if st.session_state.question:


    st.subheader(
        "❓ Interview Question"
    )


    st.info(
        st.session_state.question
    )


    answer = st.text_area(

        "✍️ Your Answer",

        height=200,

        placeholder="Write your answer here..."

    )



    # =============================
    # Evaluate Answer
    # =============================


    if st.button(

        "🚀 Evaluate Answer",

        use_container_width=True

    ):


        if answer.strip() == "":


            st.warning(
                "Please write your answer."
            )


        else:


            with st.spinner(

                "AI evaluating your answer..."

            ):



                result = check_answer(

                    st.session_state.question,

                    answer,

                    subject

                )


                st.session_state.result = result



                # =============================
                # SAVE INTERVIEW HISTORY
                # =============================


                save_interview_result(


                    user_id=st.session_state.user["id"],


                    subject=subject,


                    job_role=subject,


                    question=st.session_state.question,


                    answer=answer,


                    score=result.get(
                        "score",
                        0
                    ),


                    feedback=result.get(
                        "feedback",
                        ""
                    ),


                    strengths=", ".join(

                        result.get(
                            "strengths",
                            []

                        )

                    ),


                    weaknesses=", ".join(

                        result.get(
                            "weaknesses",
                            []

                        )

                    ),


                    improvements=", ".join(

                        result.get(
                            "improvements",
                            []

                        )

                    )

                )



                st.success(
                    "Interview saved successfully ✅"
                )



# =============================
# Show Result
# =============================

if st.session_state.result:


    result = st.session_state.result


    st.divider()


    st.subheader(
        "📊 AI Evaluation Result"
    )



    st.markdown(

    f"""

    <div class="score-box">

    ⭐ Score : {result.get('score',0)} / 100

    </div>

    """,

    unsafe_allow_html=True

    )



    st.subheader(
        "🏆 Performance Level"
    )


    level = result.get(
        "level",
        "Average"
    )



    if level == "Excellent":


        st.success(level)



    elif level == "Good":


        st.info(level)



    else:


        st.warning(level)



    st.subheader(
        "✅ Strengths"
    )


    for item in result.get(
        "strengths",
        []
    ):

        st.write(
            "•",
            item
        )



    st.subheader(
        "⚠️ Weaknesses"
    )


    for item in result.get(
        "weaknesses",
        []
    ):

        st.write(
            "•",
            item
        )



    st.subheader(
        "💡 Improvements"
    )


    for item in result.get(
        "improvements",
        []
    ):

        st.write(
            "•",
            item
        )



    st.subheader(
        "📝 Detailed Feedback"
    )


    st.info(

        result.get(
            "feedback",
            "No feedback available"
        )

    )