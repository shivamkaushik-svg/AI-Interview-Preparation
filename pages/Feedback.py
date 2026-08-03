import streamlit as st

from datetime import datetime

from utils.sidebar import show_sidebar

from database import (
    save_feedback,
    get_user_feedback
)


# =========================
# Page Configuration
# =========================

st.set_page_config(
    page_title="Feedback",
    page_icon="⭐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================
# Sidebar
# =========================

show_sidebar()



# =========================
# CSS
# =========================

st.markdown(
    """
    <style>

    .footer{
        text-align:center;
        color:gray;
    }

    </style>
    """,
    unsafe_allow_html=True
)



# =========================
# Title
# =========================

st.title("⭐ Feedback")

st.write(
    "Share your experience and help us improve."
)



# =========================
# Login Check
# =========================

if "user" not in st.session_state or st.session_state.user is None:

    st.warning(
        "Please login first."
    )

    st.stop()



user = st.session_state.user



# =========================
# Feedback Form
# =========================

st.divider()

st.subheader(
    "📝 Give Feedback"
)



rating = st.slider(
    "Rate AI Interview System",
    min_value=1,
    max_value=5,
    value=5
)



message = st.text_area(
    "Your Feedback",
    placeholder="Write your suggestions here...",
    height=150
)



if st.button(
    "🚀 Submit Feedback",
    use_container_width=True
):

    if message.strip() == "":

        st.warning(
            "Please enter feedback."
        )


    else:

        try:

            save_feedback(
                user["id"],
                rating,
                message
            )


            st.success(
                "Feedback submitted successfully ⭐"
            )


            st.rerun()


        except Exception as e:

            st.error(
                f"Database Error: {e}"
            )



# =========================
# Previous Feedback
# =========================

st.divider()

st.subheader(
    "📌 Your Previous Feedback"
)



try:

    feedbacks = get_user_feedback(
        user["id"]
    )


    if feedbacks:


        for item in feedbacks:


            created_time = item["created_at"]


            try:

                formatted_time = datetime.strptime(
                    created_time,
                    "%Y-%m-%d %H:%M:%S"
                ).strftime(
                    "%d %B %Y | %I:%M %p"
                )

            except:

                formatted_time = created_time



            st.info(
                f"""
⭐ Rating : {item['rating']}/5


💬 Feedback:

{item['message']}


🕒 Time:

{formatted_time}
"""
            )


    else:

        st.info(
            "No feedback submitted yet."
        )


except Exception as e:

    st.error(
        f"Unable to load feedback: {e}"
    )



# =========================
# Footer
# =========================

st.divider()

st.markdown(
    """
    <div class="footer">

    © 2026 AI Interview Preparation System

    </div>
    """,
    unsafe_allow_html=True
)