import streamlit as st
from utils.sidebar import show_sidebar

show_sidebar()
from database import create_tables
from config import APP_NAME, APP_VERSION


# ----------------------------
# Page Configuration
# ----------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ----------------------------
# Create Database
# ----------------------------

create_tables()


# ----------------------------
# Custom CSS
# ----------------------------

st.markdown(
    """
    <style>

    h1{
        font-weight:800;
    }

    .footer{
        text-align:center;
        color:gray;
        padding:20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ----------------------------
# Session State
# ----------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# ----------------------------
# Hero Section
# ----------------------------

left, right = st.columns([2,1])


with left:

    st.subheader("🚀 Welcome")


    st.write(
        """
        This platform helps students prepare for interviews using Artificial Intelligence.


        You can:

        - 📄 Analyze your Resume

        - 🎯 Check ATS Score

        - 🤖 Practice AI Mock Interviews

        - 📊 View Performance Reports

        - 💡 Get AI Suggestions

        - 📈 Track Your Progress

        """
    )



    if st.button(
        "Get Started",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Mock_Interview.py"
        )



with right:

    st.image(
        "https://img.icons8.com/color/480/artificial-intelligence.png",
        width=280
    )



# ----------------------------
# Features
# ----------------------------

st.divider()


st.subheader("✨ Features")


col1, col2, col3 = st.columns(3)



with col1:

    st.markdown(
        """
        ### 📄 Resume Analysis

        Analyze resume and get ATS score.
        """
    )



with col2:

    st.markdown(
        """
        Practice interviews with AI.
        ### 🎤 AI Mock Interview

        """
    )



with col3:

    st.markdown(
        """
        ### 📊 Performance Report

        Track your improvement.
        """
    )



# ----------------------------
# Footer
# ----------------------------

st.divider()


st.markdown(
    """
    <div class="footer">

    © 2026 AI Interview Preparation System

    <br>

    Developed using Streamlit & Python

    </div>
    """,
    unsafe_allow_html=True
)