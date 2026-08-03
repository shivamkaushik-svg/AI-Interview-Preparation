import streamlit as st
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

from ai.interview_engine import (
    start_interview,
    check_answer
)

from ai.speech_to_text import (
    convert_speech_to_text
)

from ai.text_to_speech import (
    speak_text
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

.title{

font-size:40px;
font-weight:700;
color:#2563EB;
text-align:center;

}


.card{

padding:20px;
border-radius:15px;
background:#f8fafc;
box-shadow:0 5px 15px rgba(0,0,0,0.1);

}


.score{

font-size:45px;
font-weight:bold;
text-align:center;

}

</style>
""",
unsafe_allow_html=True
)



# =============================
# Title
# =============================

st.markdown(
"""
<div class="title">
🎤 AI Mock Interview
</div>
""",
unsafe_allow_html=True
)


st.write(
"Powered by Groq AI + Voice Assistant"
)



# =============================
# Session State
# =============================


if "question" not in st.session_state:

    st.session_state.question = None



if "answer" not in st.session_state:

    st.session_state.answer = None



if "evaluation" not in st.session_state:

    st.session_state.evaluation = None




# =============================
# Interview Settings
# =============================


st.subheader(
"📚 Interview Settings"
)



subject = st.text_input(

    "Enter Subject / Technology",

    placeholder="Python, Java, Machine Learning, DBMS"

)



level = st.selectbox(

    "Difficulty",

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


    if subject.strip()=="":


        st.warning(
            "Please enter subject"
        )


    else:


        with st.spinner(
            "AI generating question..."
        ):


            question = start_interview(

                subject,

                level

            )


            st.session_state.question = question

            st.session_state.answer = None

            st.session_state.evaluation = None




# =============================
# Display Question
# =============================


if st.session_state.question:


    st.divider()


    st.subheader(
        "❓ Interview Question"
    )


    st.info(
        st.session_state.question
    )



    # Speak Question

    if st.button(
        "🔊 Listen Question"
    ):

        speak_text(
            st.session_state.question
        )



    st.divider()



    st.subheader(
        "✍️ Your Answer"
    )



    answer = st.text_area(

        "Type your answer",

        height=180,

        placeholder="Explain your answer..."

    )



    # Voice Answer

    if st.button(
        "🎙️ Answer Using Voice"
    ):


        with st.spinner(
            "Listening..."
        ):


            result = convert_speech_to_text()



        if result["success"]:


            st.session_state.answer = result["text"]


            st.success(
                "Voice converted successfully"
            )


        else:


            st.error(
                result["message"]
            )



    if st.session_state.answer:


        answer = st.session_state.answer



        st.text_area(

            "Voice Answer",

            answer,

            height=120

        )




    # =============================
    # Evaluate
    # =============================


    if st.button(
        "🚀 Evaluate Answer",
        use_container_width=True
    ):


        if answer.strip()=="":


            st.warning(
                "Please provide answer"
            )


        else:


            with st.spinner(
                "AI evaluating..."
            ):


                result = check_answer(

                    st.session_state.question,

                    answer,

                    subject

                )


                st.session_state.evaluation = result





# =============================
# Result
# =============================


if st.session_state.evaluation:


    result = st.session_state.evaluation


    st.divider()


    st.subheader(
        "📊 AI Evaluation Result"
    )


    st.markdown(

    f"""
    <div class="score">

    {result['score']} / 100

    </div>
    """,

    unsafe_allow_html=True

    )



    st.subheader(
        "🏆 Performance"
    )


    st.success(
        result["level"]
    )



    st.subheader(
        "✅ Strengths"
    )


    for item in result["strengths"]:

        st.write(
            "•",
            item
        )



    st.subheader(
        "⚠️ Weakness"
    )


    for item in result["weaknesses"]:

        st.write(
            "•",
            item
        )



    st.subheader(
        "💡 Improvements"
    )


    for item in result["improvements"]:

        st.write(
            "•",
            item
        )



    st.subheader(
        "📝 Detailed Feedback"
    )


    st.info(
        result["feedback"]
    )



    if st.button(
        "🔊 Listen AI Feedback"
    ):


        speak_text(
            result["feedback"]
        )