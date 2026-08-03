from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
import pandas as pd
import bcrypt

from database import (
    get_connection,
    delete_user,
    delete_resume,
    delete_interview,
    delete_feedback
)


# =========================
# Page Config
# =========================

st.set_page_config(
    page_title="Admin Panel",
    page_icon="👨‍💼",
    layout="wide"
)



# =========================
# Admin Login
# =========================

def admin_login(email, password):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email=?
        """,
        (email,)
    )


    user = cursor.fetchone()

    conn.close()


    if user:

        if user["role"] == "admin":

            if bcrypt.checkpw(
                password.encode(),
                user["password"]
            ):

                return user


    return None




# =========================
# Session
# =========================

if "admin_logged_in" not in st.session_state:

    st.session_state.admin_logged_in = False


if "user" not in st.session_state:

    st.session_state.user = None




# =========================
# Login Screen
# =========================

if not st.session_state.admin_logged_in:


    st.title("👨‍💼 Admin Login")


    email = st.text_input(
        "Admin Email"
    )


    password = st.text_input(
        "Password",
        type="password"
    )



    if st.button(
        "Login 🚀",
        use_container_width=True
    ):


        user = admin_login(
            email,
            password
        )


        if user:


            st.session_state.admin_logged_in = True


            st.session_state.user = {

                "id": user["id"],

                "name": user["full_name"],

                "email": user["email"],

                "role": user["role"]

            }


            st.success(
                "Admin Login Successful"
            )


            st.rerun()


        else:

            st.error(
                "Invalid Admin Credentials"
            )


    st.stop()




# =========================
# CSS
# =========================

st.markdown(
"""
<style>

.card{

background:#f8f9fa;
padding:20px;
border-radius:15px;
margin-bottom:20px;

}

</style>

""",
unsafe_allow_html=True
)




# =========================
# Header
# =========================

st.title(
    "👨‍💼 Admin Dashboard"
)


st.write(
    "Manage Users, Resume Analysis and Interviews"
)


st.divider()




# =========================
# Database
# =========================

conn = get_connection()




# =========================
# Statistics
# =========================

users = conn.execute(
    "SELECT COUNT(*) FROM users"
).fetchone()[0]


resumes = conn.execute(
    "SELECT COUNT(*) FROM resumes"
).fetchone()[0]


interviews = conn.execute(
    "SELECT COUNT(*) FROM interviews"
).fetchone()[0]


feedback = conn.execute(
    "SELECT COUNT(*) FROM feedback"
).fetchone()[0]



col1,col2,col3,col4 = st.columns(4)



col1.metric(
    "👥 Users",
    users
)


col2.metric(
    "📄 Resume",
    resumes
)


col3.metric(
    "🎤 Interviews",
    interviews
)


col4.metric(
    "⭐ Feedback",
    feedback
)



st.divider()




# =========================
# Users
# =========================

st.subheader(
    "👥 Registered Users"
)



users_data = pd.read_sql_query(
"""
SELECT
id,
full_name,
email,
role,
created_at

FROM users

ORDER BY id DESC

""",
conn
)


st.dataframe(
    users_data,
    use_container_width=True
)



delete_user_id = st.number_input(
    "Delete User ID",
    min_value=1
)


if st.button(
    "🗑 Delete User"
):

    delete_user(
        delete_user_id
    )

    st.success(
        "User Deleted"
    )

    st.rerun()




st.divider()




# =========================
# Resume Records
# =========================

st.subheader(
    "📄 Resume Records"
)


resume_data = pd.read_sql_query(
"""
SELECT *

FROM resumes

ORDER BY id DESC

""",
conn
)


st.dataframe(
    resume_data,
    use_container_width=True
)



resume_id = st.number_input(
    "Delete Resume ID",
    min_value=1
)



if st.button(
    "🗑 Delete Resume"
):

    delete_resume(
        resume_id
    )

    st.success(
        "Resume Deleted"
    )

    st.rerun()




st.divider()




# =========================
# Interview History
# =========================

st.subheader(
    "🤖 Interview History"
)



interview_data = pd.read_sql_query(
"""
SELECT *

FROM interviews

ORDER BY id DESC

""",
conn
)


st.dataframe(
    interview_data,
    use_container_width=True
)



interview_id = st.number_input(
    "Delete Interview ID",
    min_value=1
)



if st.button(
    "🗑 Delete Interview"
):

    delete_interview(
        interview_id
    )

    st.success(
        "Interview Deleted"
    )

    st.rerun()




st.divider()




# =========================
# Feedback
# =========================

st.subheader(
    "⭐ User Feedback"
)



feedback_data = pd.read_sql_query(
"""
SELECT *

FROM feedback

ORDER BY id DESC

""",
conn
)


st.dataframe(
    feedback_data,
    use_container_width=True
)



feedback_id = st.number_input(
    "Delete Feedback ID",
    min_value=1
)



if st.button(
    "🗑 Delete Feedback"
):

    delete_feedback(
        feedback_id
    )

    st.success(
        "Feedback Deleted"
    )

    st.rerun()



conn.close()



st.divider()



# =========================
# Logout
# =========================

if st.button(
    "Logout"
):

    st.session_state.admin_logged_in = False

    st.session_state.user = None

    st.rerun()