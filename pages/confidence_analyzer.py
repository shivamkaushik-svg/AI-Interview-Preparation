import streamlit as st
import time

from ai.confidence_analyzer import analyze_confidence



# ==============================
# Page Config
# ==============================

st.set_page_config(

    page_title="AI Confidence Analyzer",

    page_icon="🎯",

    layout="wide"

)



# ==============================
# CSS
# ==============================

st.markdown(
"""
<style>


.title{

font-size:42px;
font-weight:700;

}


.card{

padding:25px;
border-radius:15px;
background:#f8fafc;
border:1px solid #ddd;

}


</style>

""",
unsafe_allow_html=True
)



# ==============================
# Header
# ==============================


st.markdown(
"<div class='title'>🎯 AI Confidence Analyzer</div>",
unsafe_allow_html=True
)


st.write(
"""
AI based facial engagement analysis for interview preparation.
The system checks camera engagement and confidence level.
"""
)



st.divider()



# ==============================
# Information
# ==============================


st.markdown(
"""
<div class="card">

<h3>How it works?</h3>

<ul>

<li>Camera will open after starting analysis</li>

<li>AI will detect face engagement</li>

<li>Confidence score will be generated</li>

<li>AI feedback will be provided</li>

</ul>

</div>

""",
unsafe_allow_html=True
)



st.write("")



# ==============================
# Start Button
# ==============================


if st.button(
    "🚀 Start AI Confidence Analysis",
    use_container_width=True
):


    st.success(
        "Camera started. Please look at the camera..."
    )



    frame_box = st.empty()



    with st.spinner(
        "AI analyzing confidence..."
    ):


        result = analyze_confidence(

            duration=20,

            display=frame_box

        )



        time.sleep(1)



    st.success(
        "Analysis Completed"
    )



    st.divider()



    # ==========================
    # Result Dashboard
    # ==========================


    col1,col2,col3 = st.columns(3)



    with col1:

        st.metric(

            "🎯 Confidence Score",

            f"{result['score']}%"

        )



    with col2:

        st.metric(

            "🙂 Face Engagement",

            f"{result['face_detection']}%"

        )



    with col3:


        if result["score"] >=85:

            status="Excellent"

        elif result["score"]>=60:

            status="Good"

        else:

            status="Practice Needed"



        st.metric(

            "Performance",

            status

        )



    st.divider()



    st.subheader(
        "🤖 AI Feedback"
    )


    st.info(
        result["message"]
    )



else:


    st.warning(
        "Click Start AI Confidence Analysis to begin."
    )