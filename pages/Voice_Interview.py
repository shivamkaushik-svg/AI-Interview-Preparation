import streamlit as st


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



st.set_page_config(

    page_title="Voice AI Interview",

    page_icon="🎙️"

)



st.title(
    "🎙️ AI Voice Interview"
)


subject = st.text_input(

    "Enter Technology",

    placeholder="Python, Java, ML"

)



level = st.selectbox(

    "Difficulty",

    [
        "Easy",
        "Medium",
        "Hard"
    ]

)



if st.button(
    "Generate Voice Question"
):

    question = start_interview(

        subject,

        level

    )


    st.session_state.question = question


    st.info(
        question
    )


    speak_question(
        question
    )




if "question" in st.session_state:


    st.subheader(
        "🎤 Answer using Voice"
    )


    if st.button(
        "Start Recording"
    ):


        with st.spinner(
            "Listening..."
        ):


            answer = convert_speech_to_text()


            st.session_state.answer = answer



        st.success(
            answer
        )




    if st.button(
        "Evaluate Answer"
    ):


        result = check_answer(

            st.session_state.question,

            st.session_state.answer,

            subject

        )


        st.subheader(
            "📊 Result"
        )


        st.write(
            result
        )