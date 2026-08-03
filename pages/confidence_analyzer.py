import streamlit as st

from utils.sidebar import show_sidebar

from ai.confidence_analyzer import analyze_confidence



# =========================
# Page Configuration
# =========================

st.set_page_config(
    page_title="Confidence Analysis",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)



# =========================
# Sidebar
# =========================

show_sidebar()



# =========================
# Title
# =========================

st.title(
    "🎥 AI Confidence Analyzer"
)


st.write(
    "Analyze your eye contact and interview confidence using AI."
)



# =========================
# Analysis Settings
# =========================

st.divider()


duration = st.slider(
    "⏱️ Analysis Time (Seconds)",
    min_value=10,
    max_value=60,
    value=20
)



# =========================
# Start Analysis
# =========================

if st.button(
    "🎥 Start Camera Analysis",
    use_container_width=True
):

    frame = st.empty()


    with st.spinner(
        "Analyzing your confidence..."
    ):


        try:

            result = analyze_confidence(
                duration,
                frame
            )


            st.success(
                "✅ Analysis Completed"
            )


            st.divider()


            col1, col2 = st.columns(2)


            with col1:

                st.metric(
                    "🎯 Confidence Score",
                    f"{result['score']}%"
                )


            with col2:

                st.metric(
                    "👤 Face Visibility",
                    f"{result['face_detection']}%"
                )



            st.divider()


            st.subheader(
                "💡 AI Feedback"
            )


            st.info(
                result["message"]
            )


        except Exception as e:

            st.error(
                f"Analysis Error: {e}"
            )