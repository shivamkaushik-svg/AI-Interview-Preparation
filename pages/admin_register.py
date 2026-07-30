import streamlit as st
import bcrypt

from database import get_connection


# ==========================
# Page Config
# ==========================

st.set_page_config(
    page_title="Admin Register",
    page_icon="👑",
    layout="centered"
)



# ==========================
# Title
# ==========================

st.title("👑 Admin Registration")

st.write(
    "Create admin account for AI Interview System"
)



# ==========================
# Register Form
# ==========================

name = st.text_input(
    "Full Name"
)


email = st.text_input(
    "Email Address"
)


password = st.text_input(
    "Password",
    type="password"
)


confirm_password = st.text_input(
    "Confirm Password",
    type="password"
)



if st.button(
    "Create Admin Account 🚀",
    use_container_width=True
):


    if not name or not email or not password:


        st.warning(
            "Please fill all fields"
        )


    elif password != confirm_password:


        st.error(
            "Passwords do not match"
        )


    else:


        conn = get_connection()

        cursor = conn.cursor()


        # Check existing email

        cursor.execute(
            """
            SELECT *
            FROM users
            WHERE email=?
            """,
            (email,)
        )


        existing = cursor.fetchone()



        if existing:


            st.error(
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
                    password,
                    role
                )

                VALUES(?,?,?,?)
                """,

                (
                    name,
                    email,
                    hashed_password,
                    "admin"
                )

            )


            conn.commit()


            st.success(
                "Admin account created successfully 🎉"
            )


        conn.close()