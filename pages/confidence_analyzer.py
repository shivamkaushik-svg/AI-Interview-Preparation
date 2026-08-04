import streamlit as st
import time

from streamlit_webrtc import (
    webrtc_streamer,
    VideoProcessorBase,
    RTCConfiguration
)

from ai.confidence_analyzer import (
    ConfidenceAnalyzer,
    confidence_message
)


# ----------------------------
# Page Config
# ----------------------------

st.set_page_config(
    page_title="Confidence Analyzer",
    page_icon="🎯",
    layout="wide"
)



st.title(
    "🎯 AI Confidence Analyzer"
)


st.write(
"""
AI based facial engagement analysis
for interview preparation.
"""
)



st.divider()



# ----------------------------
# Settings
# ----------------------------


duration = st.slider(
    "⏱ Select Analysis Time (seconds)",
    5,
    120,
    20
)



st.info(
f"""
Analysis Duration: {duration} seconds

Keep your face visible and look into camera.
"""
)



# ----------------------------
# Video Processor
# ----------------------------


class VideoProcessor(
    VideoProcessorBase
):

    def __init__(self):

        self.analyzer = ConfidenceAnalyzer()



    def recv(self,frame):

        img = self.analyzer.process(
            frame
        )


        return frame.from_ndarray(
            img,
            format="bgr24"
        )



# ----------------------------
# Start Button
# ----------------------------


if st.button(
    "🚀 Start AI Confidence Analysis",
    use_container_width=True
):


    st.success(
        "Camera Started. Please look at camera..."
    )


    ctx = webrtc_streamer(

        key="confidence",

        video_processor_factory=
        VideoProcessor,

        rtc_configuration=
        RTCConfiguration(
            {
                "iceServers":[
                    {
                    "urls":
                    [
                    "stun:stun.l.google.com:19302"
                    ]
                    }
                ]
            }
        )

    )


    time.sleep(duration)



    if ctx.video_processor:


        score = (
            ctx
            .video_processor
            .analyzer
            .get_score()
        )


        st.divider()


        st.subheader(
            "📊 Analysis Result"
        )


        c1,c2,c3 = st.columns(3)


        with c1:

            st.metric(
                "🎯 Confidence Score",
                f"{score}%"
            )


        with c2:

            st.metric(
                "🙂 Face Engagement",
                f"{score}%"
            )


        with c3:


            if score>=80:

                status="Excellent"

            elif score>=50:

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
            confidence_message(score)
        )


else:


    st.warning(
        "Click Start button to open camera."
    )