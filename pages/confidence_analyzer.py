import streamlit as st
import time
import av

from streamlit_webrtc import (
    webrtc_streamer,
    VideoProcessorBase,
    RTCConfiguration
)

from ai.confidence_analyzer import ConfidenceAnalyzer


# ----------------------------
# Page Config
# ----------------------------

st.set_page_config(
    page_title="Confidence Analyzer",
    page_icon="🎯",
    layout="wide"
)


st.title("🎯 AI Confidence Analyzer")

st.write(
    "AI based facial engagement analysis for interview preparation."
)

st.divider()



# ----------------------------
# Duration
# ----------------------------

duration = st.slider(
    "⏱ Select Analysis Time (seconds)",
    min_value=5,
    max_value=120,
    value=20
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

class VideoProcessor(VideoProcessorBase):


    def __init__(self):

        self.analyzer = ConfidenceAnalyzer()



    def recv(self, frame):

        img = frame.to_ndarray(
            format="bgr24"
        )


        processed = self.analyzer.process(
            img
        )


        return av.VideoFrame.from_ndarray(
            processed,
            format="bgr24"
        )




# ----------------------------
# WebRTC Configuration
# ----------------------------

RTC_CONFIGURATION = RTCConfiguration(
{
    "iceServers": [

        {
            "urls": [
                "stun:stun.relay.metered.ca:80"
            ]
        },

        {
            "urls": [
                "turn:global.relay.metered.ca:80"
            ],
            "username": "5ac9598d6fc732ca1f56bd38",
            "credential": "dgb7C9grxzoYZwnr"
        },

        {
            "urls": [
                "turn:global.relay.metered.ca:80?transport=tcp"
            ],
            "username": "5ac9598d6fc732ca1f56bd38",
            "credential": "dgb7C9grxzoYZwnr"
        },

        {
            "urls": [
                "turn:global.relay.metered.ca:443"
            ],
            "username": "5ac9598d6fc732ca1f56bd38",
            "credential": "dgb7C9grxzoYZwnr"
        },

        {
            "urls": [
                "turns:global.relay.metered.ca:443?transport=tcp"
            ],
            "username": "5ac9598d6fc732ca1f56bd38",
            "credential": "dgb7C9grxzoYZwnr"
        }

    ]
}
)




# ----------------------------
# Camera
# ----------------------------

st.subheader(
    "📷 Camera Preview"
)



ctx = webrtc_streamer(

    key="confidence-analysis",


    video_processor_factory=VideoProcessor,


    rtc_configuration=RTC_CONFIGURATION,


    media_stream_constraints={

        "video":{

            "width":{

                "ideal":1280

            },

            "height":{

                "ideal":720

            },

            "frameRate":{

                "ideal":30

            }

        },

        "audio":False
    },


    async_processing=True

)





# ----------------------------
# Start Analysis
# ----------------------------

if st.button(
    "🚀 Start AI Confidence Analysis",
    use_container_width=True
):


    if ctx.video_processor:


        st.success(
            "Camera Started. Please look at camera..."
        )



        progress = st.progress(0)



        for i in range(duration):

            time.sleep(1)


            progress.progress(

                int(
                    ((i+1)/duration)*100
                )

            )



        analyzer = (

            ctx
            .video_processor
            .analyzer

        )



        score = analyzer.get_score()


        metrics = analyzer.get_metrics()


        feedback = analyzer.get_feedback()




        st.divider()



        st.subheader(
            "📊 Analysis Result"
        )



        col1,col2,col3 = st.columns(3)



        with col1:

            st.metric(

                "🎯 Confidence Score",

                f"{score}%"

            )



        with col2:

            st.metric(

                "🙂 Face Engagement",

                f"{metrics['face']}%"

            )



        with col3:


            if score >=85:

                performance="Excellent"


            elif score >=65:

                performance="Good"


            else:

                performance="Practice Needed"



            st.metric(

                "Performance",

                performance

            )





        st.divider()



        st.subheader(
            "📈 AI Analysis Details"
        )



        c1,c2,c3 = st.columns(3)




        with c1:

            st.write(
                "👤 Face Visibility"
            )


            st.progress(

                int(metrics["face"])

            )


            st.write(

                f"{metrics['face']}%"

            )





        with c2:

            st.write(
                "👀 Eye Contact"
            )


            st.progress(

                int(metrics["eye"])

            )


            st.write(

                f"{metrics['eye']}%"

            )





        with c3:

            st.write(
                "🧍 Posture Stability"
            )


            st.progress(

                int(metrics["stability"])

            )


            st.write(

                f"{metrics['stability']}%"

            )





        st.divider()



        st.subheader(
            "🤖 AI Feedback"
        )


        st.info(
            feedback
        )



    else:


        st.warning(
            "Camera connection not established. Allow camera permission."
        )