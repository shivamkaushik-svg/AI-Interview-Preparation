from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
import bcrypt

from database import get_connection


# =============================
# Page Configuration
# =============================

st.set_page_config(
    page_title="Login | AI Interview System",
    page_icon="🔐",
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

    padding:30px;
    border-radius:15px;
    background:#f8fafc;
    box-shadow:0 5px 15px rgba(0,0,0,0.1);

}

</style>
""",
unsafe_allow_html=True
)



# =============================
# Session State
# =============================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


if "user" not in st.session_state:
    st.session_state.user = None



# =============================
# Header
# =============================

st.markdown(
"""
<div class="title">
🔐 Welcome Back
</div>
""",
unsafe_allow_html=True
)


st.write(
"Login to continue your AI interview preparation journey"
)



left, right = st.columns([1,1])



# =============================
# Info Section
# =============================

with left:

    st.markdown(
    """
    <div class="card">

    <h3>🤖 AI Interview System</h3>

    <p>After login you can access:</p>

    <ul>
    <li>📊 Personal Dashboard</li>
    <li>📄 Resume Analysis</li>
    <li>🎤 AI Mock Interview</li>
    <li>📈 Performance Report</li>
    <li>💡 Career Suggestions</li>
    </ul>

    </div>
    """,
    unsafe_allow_html=True
    )



# =============================
# Login Form
# =============================

with right:

    st.subheader("Login Account")


    email = st.text_input(
        "Email Address"
    )


    password = st.text_input(
        "Password",
        type="password"
    )


    if st.button(
        "Login 🚀",
        use_container_width=True
    ):


        if email.strip()=="" or password.strip()=="":

            st.warning(
                "Enter email and password"
            )


        else:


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


                stored_password = user["password"]


                if bcrypt.checkpw(
                    password.encode("utf-8"),
                    stored_password
                ):


                    # Save Session

                    st.session_state.logged_in = True


                    st.session_state.user = {

                        "id": user["id"],

                        "name": user["full_name"],

                        "email": user["email"]

                    }



                    st.success(
                        "Login Successful 🎉"
                    )


                    st.switch_page(
                        "pages/Dashboard.py"
                    )



                else:

                    st.error(
                        "Incorrect Password"
                    )



            else:

                st.warning(
                    "Account not found"
                )



# =============================
# Footer
# =============================

st.divider()


st.caption(
"© 2026 AI Interview Preparation System | Secure Login"
)