import streamlit as st

from ai.speech_to_text import convert_speech_to_text


# =============================
# Page Config
# =============================

st.set_page_config(
    page_title="Speech To Text",
    page_icon="🎙️",
    layout="wide"
)


# =============================
# Title
# =============================

st.title("🎙️ Speech To Text")

st.write(
    "Convert your voice answer into text for AI Interview."
)


st.divider()



# =============================
# Session State
# =============================

if "speech_text" not in st.session_state:

    st.session_state.speech_text = ""



# =============================
# Language
# =============================

language = st.selectbox(

    "Select Language",

    [
        "en-IN",
        "hi-IN"
    ]

)



# =============================
# Start Recording
# =============================

if st.button(
    "🎤 Start Recording",
    use_container_width=True
):


    with st.spinner(
        "Listening... Speak now"
    ):


        result = convert_speech_to_text(
            language
        )


    if result["success"]:


        st.session_state.speech_text = result["text"]


        st.success(
            result["message"]
        )


    else:


        st.error(
            result["message"]
        )



# =============================
# Output
# =============================

if st.session_state.speech_text:


    st.subheader(
        "📝 Converted Text"
    )


    st.text_area(

        "Your Speech",

        st.session_state.speech_text,

        height=200

    )