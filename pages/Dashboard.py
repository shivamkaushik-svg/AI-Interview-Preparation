from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st
st.set_page_config(
    page_title="Dashboard", 
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
import plotly.graph_objects as go

from database import get_connection


# -----------------------------
# Page Config
# -----------------------------

st.set_page_config(
    page_title="Dashboard | AI Interview System",
    page_icon="📊",
    layout="wide"
)


# -----------------------------
# Check Login
# -----------------------------

if "logged_in" not in st.session_state or not st.session_state.logged_in:

    st.warning("Please login first")

    st.stop()



user = st.session_state.user



# -----------------------------
# CSS
# -----------------------------

st.markdown("""
<style>

.title{

font-size:42px;
font-weight:800;
color:#2563EB;

}


.card{

background:white;
padding:25px;
border-radius:20px;
border:1px solid #e5e7eb;
box-shadow:0px 8px 25px rgba(0,0,0,0.08);

}


</style>
""",
unsafe_allow_html=True)



# -----------------------------
# Header
# -----------------------------


st.markdown(
f"<div class='title'>👋 Welcome, {user['name']}</div>",
unsafe_allow_html=True
)


st.write(
"Your AI powered interview preparation dashboard"
)



st.divider()



# -----------------------------
# User Profile
# -----------------------------


col1, col2 = st.columns([1,3])


with col1:


    st.image(
        "https://img.icons8.com/color/96/user.png",
        width=100
    )


with col2:


    st.markdown(
    f"""
    <div class="card">

    <h3>{user['name']}</h3>

    <p>
    📧 {user['email']}
    </p>

    <p>
    🎯 AI Interview Candidate
    </p>

    </div>
    """,
    unsafe_allow_html=True
    )



st.write("")



# -----------------------------
# Statistics
# -----------------------------


st.subheader("📊 Performance Overview")


a,b,c,d = st.columns(4)



with a:

    st.metric(
        "Resume Score",
        "Not Analyzed"
    )


with b:

    st.metric(
        "ATS Score",
        "0%"
    )


with c:

    st.metric(
        "Interviews",
        "0"
    )


with d:

    st.metric(
        "Performance",
        "0%"
    )



st.divider()



# -----------------------------
# Progress Chart
# -----------------------------


st.subheader(
"📈 Preparation Progress"
)



fig = go.Figure(
    go.Bar(

        x=[
            "Resume",
            "Skills",
            "Interview",
            "Communication"
        ],

        y=[
            0,
            0,
            0,
            0
        ]

    )
)



fig.update_layout(

    height=350,

    yaxis=dict(
        range=[0,100]
    )

)



st.plotly_chart(
    fig,
    use_container_width=True
)



# -----------------------------
# Quick Actions
# -----------------------------


st.subheader(
"🚀 Quick Actions"
)



x,y,z = st.columns(3)



with x:

    if st.button(
        "📄 Analyze Resume",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Resume_Analysis.py"
        )



with y:

    if st.button(
        "🤖 Start Mock Interview",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Mock_Interview.py"
        )



with z:

    if st.button(
        "📊 View Feedback",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Feedback.py"
        )



# -----------------------------
# Recent Activity
# -----------------------------


st.divider()


st.subheader(
"🕒 Recent Activity"
)



st.info(
"""
No activity available yet.

Start by uploading your resume
and taking your first AI interview.
"""
)



# -----------------------------
# Logout
# -----------------------------


st.divider()


if st.button("Logout"):

    st.session_state.logged_in = False

    st.session_state.user = None

    st.switch_page(
        "app.py"
    )