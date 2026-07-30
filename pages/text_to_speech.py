import streamlit as st

from ai.text_to_speech import speak_text


# =============================
# Page Config
# =============================

st.set_page_config(
    page_title="Text To Speech",
    page_icon="🔊",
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

}

.card{

    padding:25px;
    border-radius:15px;
    background:#f8fafc;
    box-shadow:0 5px 15px rgba(0,0,0,0.1);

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
🔊 AI Text To Speech
</div>
""",
unsafe_allow_html=True
)


st.write(
"Convert AI interview feedback or any text into voice."
)


st.divider()



# =============================
# Text Input
# =============================

st.subheader(
"✍️ Enter Text"
)


text = st.text_area(

    "Text",

    placeholder="Enter feedback, question or answer here...",

    height=200

)



# =============================
# Generate Voice
# =============================

if st.button(
    "🔊 Convert To Voice",
    use_container_width=True
):


    if text.strip()=="":


        st.warning(
            "Please enter some text."
        )


    else:


        with st.spinner(
            "Generating voice..."
        ):


            result = speak_text(
                text
            )



        if result["success"]:


            st.success(
                result["message"]
            )


        else:


            st.error(
                result["message"]
            )



# =============================
# Quick Demo
# =============================

st.divider()


st.subheader(
"🎤 AI Interview Demo"
)


if st.button(
    "Play Demo Voice"
):


    speak_text(
        "Welcome to AI Interview Preparation System. Your interview will start now."
    )


    st.success(
        "Playing voice..."
    )