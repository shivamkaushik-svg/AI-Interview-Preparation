import streamlit as st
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

# Create Database
create_tables()

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:50px;
    font-weight:bold;
    color:#2563EB;
}

.sub-title{
    text-align:center;
    font-size:20px;
    color:#6B7280;
}

.feature-box{
    background:#f8f9fa;
    border-radius:15px;
    padding:20px;
    margin-top:10px;
    border:1px solid #e5e7eb;
    text-align:center;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:50px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Sidebar
# ----------------------------
with st.sidebar:

    st.title("🤖 AI Interview")

    st.write("Version:", APP_VERSION)

    st.divider()

    st.info("""
Use the Pages menu to navigate.

• Register

• Login

• Dashboard

• Resume Analysis

• Mock Interview
""")

# ----------------------------
# Header
# ----------------------------
st.markdown(
    "<h1 class='main-title'>AI Interview Preparation System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='sub-title'>Prepare Smarter • Improve Skills • Crack Interviews</p>",
    unsafe_allow_html=True
)

st.write("")

# ----------------------------
# Hero Section
# ----------------------------
left, right = st.columns([2,1])

with left:

    st.subheader("🚀 Welcome")

    st.write("""
This platform helps students prepare for interviews using Artificial Intelligence.

You can:

- 📄 Analyze your Resume

- 🎯 Check ATS Score

- 🤖 Practice AI Mock Interviews

- 📊 View Performance Reports

- 💡 Get AI Suggestions

- 📈 Track Your Progress
""")

    if st.button("Get Started", use_container_width=True):

        st.switch_page("pages/Mock_Interview.py")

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
    st.markdown("""
<div class="feature-box">
<h3>📄 Resume Analyzer</h3>
<p>Analyze your resume and calculate ATS Score.</p>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="feature-box">
<h3>🤖 AI Interview</h3>
<p>Practice interview questions generated using AI.</p>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="feature-box">
<h3>📊 Performance Report</h3>
<p>Track interview performance and improvement.</p>
</div>
""", unsafe_allow_html=True)

# ----------------------------
# Footer
# ----------------------------
st.divider()

st.markdown(
    "<p class='footer'>© 2026 AI Interview Preparation System | Developed using Streamlit & Python</p>",
    unsafe_allow_html=True
)