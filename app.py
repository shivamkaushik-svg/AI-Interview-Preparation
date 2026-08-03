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
# Sidebar
# ----------------------------

with st.sidebar:

    st.title("🤖 AI Interview")

    st.write(
        "Version:",
        APP_VERSION
    )


    st.divider()


    # ----------------------------
    # Home
    # ----------------------------

    st.subheader("🏠 Navigation")


    st.page_link(
        "app.py",
        label="🏠 Home"
    )


    st.divider()



    # ----------------------------
    # User
    # ----------------------------

    st.subheader("👤 User Account")


    st.page_link(
        "pages/Login.py",
        label="👤 User Login"
    )


    st.page_link(
        "pages/Register.py",
        label="📝 User Register"
    )



    st.divider()



    # ----------------------------
    # Interview System
    # ----------------------------

    st.subheader("🎓 Interview System")


    st.page_link(
        "pages/Dashboard.py",
        label="📊 Dashboard"
    )


    st.page_link(
        "pages/Resume_Analysis.py",
        label="📄 Resume Analysis"
    )


    st.page_link(
        "pages/Mock_Interview.py",
        label="🎤 Mock Interview"
    )


    st.page_link(
        "pages/Interview_History.py",
        label="📈 Interview History"
    )


    st.page_link(
        "pages/Feedback.py",
        label="⭐ Feedback"
    )


    st.page_link(
        "pages/Profile.py",
        label="👤 Profile"
    )



    st.divider()



    # ----------------------------
    # Admin Panel
    # ----------------------------

    st.subheader("👑 Admin Panel")


    st.page_link(
        "pages/Admin.py",
        label="👑 Admin Login"
    )


    st.page_link(
        "pages/admin_register.py",
        label="🔐 Admin Register"
    )



    st.divider()



# ----------------------------
# Header
# ----------------------------

st.markdown(
    "# 🤖 AI Interview Preparation System"
)


st.markdown(
    "### Prepare Smarter • Improve Skills • Crack Interviews"
)


st.write("")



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
        ### 🎤 AI Mock Interview

        Practice interviews with AI.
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