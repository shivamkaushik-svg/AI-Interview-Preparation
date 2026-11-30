import os

import bcrypt
import streamlit as st
from dotenv import load_dotenv

from database import get_connection
from utils.sidebar import show_sidebar


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

ADMIN_SECURITY_PASSWORD = os.getenv(
    "ADMIN_SECURITY_PASSWORD"
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Admin Register",
    page_icon="👑",
    layout="centered",
    initial_sidebar_state="expanded"
)


# ============================================================
# SIDEBAR
# ============================================================

show_sidebar()


# ============================================================
# PAGE HEADER
# ============================================================

st.title("👑 Admin Registration")

st.write(
    "Create Admin Account for AI Interview System"
)

st.info(
    "Only authorized users can register as Admin."
)


# ============================================================
# REGISTRATION FORM
# ============================================================

name = st.text_input(
    "Full Name",
    placeholder="Enter full name"
)

email = st.text_input(
    "Email Address",
    placeholder="Enter email address"
)

password = st.text_input(
    "Password",
    type="password",
    placeholder="Enter password"
)

confirm_password = st.text_input(
    "Confirm Password",
    type="password",
    placeholder="Confirm password"
)

security_password = st.text_input(
    "Admin Security Password",
    type="password",
    placeholder="Enter admin security password",
    help="Enter the secret security password provided by the system owner."
)


# ============================================================
# REGISTER BUTTON
# ============================================================

if st.button(
    "Create Admin Account 🚀",
    use_container_width=True
):

    # --------------------------------------------------------
    # CHECK EMPTY FIELDS
    # --------------------------------------------------------

    if (
        not name.strip()
        or not email.strip()
        or not password
        or not confirm_password
        or not security_password
    ):

        st.warning(
            "⚠️ Please fill all fields."
        )

        st.stop()


    # --------------------------------------------------------
    # CHECK ENVIRONMENT VARIABLE
    # --------------------------------------------------------

    if ADMIN_SECURITY_PASSWORD is None:

        st.error(
            "❌ Admin security password is not configured."
        )

        st.info(
            "Please check the ADMIN_SECURITY_PASSWORD "
            "value in your .env file."
        )

        st.stop()


    # --------------------------------------------------------
    # CHECK ADMIN SECURITY PASSWORD
    # --------------------------------------------------------

    if security_password != ADMIN_SECURITY_PASSWORD:

        st.error(
            "❌ Invalid Admin Security Password.\n\n"
            "You are not authorized to create an admin account."
        )

        st.stop()


    # --------------------------------------------------------
    # CHECK PASSWORD MATCH
    # --------------------------------------------------------

    if password != confirm_password:

        st.error(
            "❌ Passwords do not match."
        )

        st.stop()


    # --------------------------------------------------------
    # PASSWORD LENGTH
    # --------------------------------------------------------

    if len(password) < 8:

        st.error(
            "❌ Password must contain at least 8 characters."
        )

        st.stop()


    # --------------------------------------------------------
    # DATABASE CONNECTION
    # --------------------------------------------------------

    conn = get_connection()
    cursor = conn.cursor()


    try:

        # ----------------------------------------------------
        # CHECK EXISTING EMAIL
        # ----------------------------------------------------

        cursor.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (email.strip(),)
        )

        existing_user = cursor.fetchone()


        if existing_user:

            st.error(
                "❌ Email already registered."
            )

            st.stop()


        # ----------------------------------------------------
        # HASH PASSWORD
        # ----------------------------------------------------

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )


        # ----------------------------------------------------
        # CREATE ADMIN ACCOUNT
        # ----------------------------------------------------

        cursor.execute(
            """
            INSERT INTO users
            (
                full_name,
                email,
                password,
                role
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                name.strip(),
                email.strip(),
                hashed_password,
                "admin"
            )
        )


        # ----------------------------------------------------
        # SAVE DATABASE CHANGES
        # ----------------------------------------------------

        conn.commit()


        # ----------------------------------------------------
        # SUCCESS
        # ----------------------------------------------------

        st.success(
            "🎉 Admin account created successfully!"
        )

        st.info(
            f"Admin account created for: {email.strip()}"
        )


    except Exception as e:

        # ----------------------------------------------------
        # ROLLBACK IF ERROR
        # ----------------------------------------------------

        conn.rollback()

        st.error(
            f"❌ Admin registration failed: {e}"
        )


    finally:

        # ----------------------------------------------------
        # CLOSE DATABASE
        # ----------------------------------------------------

        conn.close()