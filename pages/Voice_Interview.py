import streamlit as st
from utils.sidebar import show_sidebar  
from ai.interview_engine import (
    start_interview,
    check_answer
)

from ai.speech_to_text import (
    convert_speech_to_text
)

from ai.voice_interviewer import (
    speak_question
)


# ==================================
# Page Configuration
# ==================================

st.set_page_config(
    page_title="Voice AI Interview",
    page_icon="🎙️"
)


# ==================================
# Title
# ==================================

st.title("🎙️ AI Voice Interview")


# ==================================
# Input Section
# ==================================

subject = st.text_input(
    "Enter Technology",
    placeholder="Python, Java, Machine Learning"
)


level = st.selectbox(
    "Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)


# ==================================
# Generate Question
# ==================================

if st.button("Generate Voice Question"):


    if not subject:

        st.warning(
            "Please enter technology first"
        )

    else:

        question = start_interview(
            subject,
            level
        )


        st.session_state.question = question


        st.info(question)


        # Generate AI Voice
        audio_file = speak_question(
            question
        )


        if audio_file:

            st.audio(
                audio_file,
                format="audio/mp3"
            )



# ==================================
# Answer Section
# ==================================

if "question" in st.session_state:


    st.subheader(
        "🎤 Answer using Voice"
    )


    st.write(
        "Upload your recorded answer audio"
    )


    audio_file = st.file_uploader(
        "Upload Audio",
        type=[
            "wav"
        ]
    )


    if audio_file:


        if st.button(
            "Convert Voice To Text"
        ):


            with st.spinner(
                "Converting speech..."
            ):


                result = convert_speech_to_text(
                    audio_file
                )


            if result["success"]:


                st.session_state.answer = result["text"]


                st.success(
                    result["text"]
                )


            else:

                st.error(
                    result["message"]
                )



# ==================================
# Evaluate Answer
# ==================================

if "answer" in st.session_state:


    st.subheader(
        "📊 Interview Result"
    )


    if st.button(
        "Evaluate Answer"
    ):


        result = check_answer(

            st.session_state.question,

            st.session_state.answer,

            subject

        )


        st.write(
            result
        )