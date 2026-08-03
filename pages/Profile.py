from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
# =========================
# Page Config
# =========================

st.set_page_config(
    page_title="Profile",
    page_icon="👤",
    layout="wide"
)



# =========================
# CSS
# =========================

st.markdown(
"""
<style>

.profile-title{

    font-size:40px;
    font-weight:700;
    color:#2563EB;
}


.profile-card{

    background:#f8fafc;
    padding:30px;
    border-radius:15px;
    box-shadow:0 5px 20px rgba(0,0,0,0.1);

}


.info{

    font-size:20px;
    margin:15px;

}

</style>
""",
unsafe_allow_html=True
)



# =========================
# Title
# =========================

st.markdown(
"""
<div class="profile-title">
👤 My Profile
</div>
""",
unsafe_allow_html=True
)


st.write("")



# =========================
# Check Login Session
# =========================

if "user" not in st.session_state or st.session_state.user is None:

    st.warning(
        "Please login first."
    )

    st.stop()



# Get user data

user = st.session_state.user



# =========================
# Profile Layout
# =========================

col1, col2 = st.columns([1,2])



with col1:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
        width=160
    )


with col2:


    st.markdown(
    f"""

    <div class="profile-card">


    <div class="info">
    👤 Name : {user['name']}
    </div>


    <div class="info">
    📧 Email : {user['email']}
    </div>


    <div class="info">
    🆔 User ID : {user['id']}
    </div>


    <div class="info">
    🎓 Role : Candidate
    </div>


    </div>


    """,
    unsafe_allow_html=True
    )



# =========================
# Extra Profile Features
# =========================

st.divider()


st.subheader("📊 Account Status")


c1, c2, c3 = st.columns(3)


with c1:

    st.metric(
        "Profile",
        "Completed"
    )


with c2:

    st.metric(
        "Interview Attempts",
        "0"
    )


with c3:

    st.metric(
        "Resume Analysis",
        "Available"
    )