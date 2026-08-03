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
import re

from database import get_connection


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Register | AI Interview System",
    page_icon="📝",
    layout="wide"
)



# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

.main-title{

    text-align:center;
    font-size:45px;
    font-weight:800;
    color:#2563EB;

}


.subtitle{

    text-align:center;
    color:#6B7280;
    font-size:18px;

}



.card{

    background:#ffffff;
    padding:30px;
    border-radius:20px;
    box-shadow:0px 10px 30px rgba(0,0,0,0.08);
    border:1px solid #E5E7EB;

}



.info-box{

    background:#EFF6FF;
    padding:25px;
    border-radius:15px;
    border-left:5px solid #2563EB;

}


</style>
""",
unsafe_allow_html=True
)




# -----------------------------
# Header
# -----------------------------

st.markdown(
    "<div class='main-title'>🚀 Create Your Account</div>",
    unsafe_allow_html=True
)


st.markdown(
    "<p class='subtitle'>Join AI Interview Preparation System and start your career preparation</p>",
    unsafe_allow_html=True
)



st.write("")



# -----------------------------
# Columns
# -----------------------------


left, right = st.columns(
    [1,1]
)



# -----------------------------
# Left Information Section
# -----------------------------

with left:


    st.markdown(
    """
    <div class="info-box">

    <h3>🤖 AI Interview System</h3>

    <p>
    Create your account and get access to:
    </p>

    <ul>

    <li>📄 AI Resume Analysis</li>

    <li>🎯 ATS Resume Score</li>

    <li>💻 Mock Interviews</li>

    <li>📊 Performance Analytics</li>

    <li>💡 Career Suggestions</li>

    </ul>

    </div>

    """,
    unsafe_allow_html=True
    )



# -----------------------------
# Register Form
# -----------------------------


with right:



    st.subheader("📝 Registration Form")



    full_name = st.text_input(
        "Full Name",
        placeholder="Enter your full name"
    )



    email = st.text_input(
        "Email Address",
        placeholder="example@gmail.com"
    )



    phone = st.text_input(
        "Phone Number",
        placeholder="Enter phone number"
    )



    education = st.selectbox(
        "Education",
        [
            "B.Tech",
            "M.Tech",
            "BCA",
            "MCA",
            "Other"
        ]
    )



    password = st.text_input(
        "Password",
        type="password"
    )



    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )



    # Password Strength

    if password:

        if len(password) < 6:

            st.warning(
                "Weak Password"
            )

        elif len(password) < 10:

            st.info(
                "Medium Password"
            )

        else:

            st.success(
                "Strong Password"
            )




    st.write("")



    if st.button(
        "Create Account 🚀",
        use_container_width=True
    ):



        # Validation


        if not full_name or not email or not password:


            st.error(
                "Please fill all required fields"
            )


        elif not re.match(
            r"^[\w\.-]+@[\w\.-]+\.\w+$",
            email
        ):


            st.error(
                "Invalid email format"
            )


        elif password != confirm_password:


            st.error(
                "Passwords do not match"
            )


        else:


            try:


                conn = get_connection()

                cursor = conn.cursor()



                cursor.execute(
                    """
                    SELECT email 
                    FROM users 
                    WHERE email=?
                    """,
                    (email,)
                )


                existing = cursor.fetchone()



                if existing:


                    st.warning(
                        "Email already registered"
                    )


                else:



                    hashed_password = bcrypt.hashpw(
                        password.encode(),
                        bcrypt.gensalt()
                    )



                    cursor.execute(
                    """
                    INSERT INTO users
                    (
                    full_name,
                    email,
                    password
                    )
                    VALUES
                    (?,?,?)
                    """,

                    (
                    full_name,
                    email,
                    hashed_password
                    )

                    )



                    conn.commit()



                    st.success(
                        "🎉 Account created successfully!"
                    )

                    st.balloons()



                conn.close()



            except Exception as e:


                st.error(
                    f"Database Error: {e}"
                )



    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )




# -----------------------------
# Footer
# -----------------------------


st.divider()


st.caption(
    "© 2026 AI Interview Preparation System | Secure Registration"
)