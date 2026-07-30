import streamlit as st

from ai.confidence_analyzer import analyze_confidence



st.set_page_config(

    page_title="Confidence Analysis",

    page_icon="🎥"

)



st.title(
    "🎥 AI Confidence Analyzer"
)


st.write(
    "Analyze your eye contact and interview confidence."
)



duration = st.slider(

    "Analysis Time",

    10,

    60,

    20

)



if st.button(
    "Start Camera Analysis"
):


    frame = st.empty()


    with st.spinner(
        "Analyzing your confidence..."
    ):


        result = analyze_confidence(

            duration,

            frame

        )



    st.success(
        "Analysis Completed"
    )



    st.metric(

        "Confidence Score",

        f"{result['score']}%"

    )


    st.metric(

        "Face Visibility",

        f"{result['face_detection']}%"

    )


    st.info(
        result["message"]
    )