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
import os
from dotenv import load_dotenv

from database import get_connection

# ==========================
# Load Environment Variables
# ==========================

load_dotenv()

ADMIN_SECURITY_PASSWORD = os.getenv("ADMIN_SECURITY_PASSWORD")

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
    "Create Admin Account for AI Interview System"
)

st.info(
    "Only authorized users can register as Admin."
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

security_password = st.text_input(
    "Admin Security Password",
    type="password",
    help="Enter the secret security password provided by the system owner."
)

# ==========================
# Register Button
# ==========================

if st.button(
    "Create Admin Account 🚀",
    use_container_width=True
):

    # Empty Fields
    if (
        not name
        or not email
        or not password
        or not confirm_password
        or not security_password
    ):

        st.warning(
            "Please fill all fields."
        )

    # Security Password Check
    elif security_password != ADMIN_SECURITY_PASSWORD:

        st.error(
            "❌ Invalid Admin Security Password.\n\n"
            "You are not authorized to create an admin account."
        )

    # Password Match
    elif password != confirm_password:

        st.error(
            "Passwords do not match."
        )

    else:

        conn = get_connection()
        cursor = conn.cursor()

        # Check Existing Email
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
                "Email already registered."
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
                "🎉 Admin account created successfully!"
            )

        conn.close()