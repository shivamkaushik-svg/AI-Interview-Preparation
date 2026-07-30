import streamlit as st
from datetime import datetime, timedelta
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
    layout="wide"
)



# =========================
# CSS
# =========================

st.markdown(
"""
<style>

.title{

    font-size:40px;
    font-weight:700;
    color:#2563EB;
    text-align:center;

}


.feedback-card{

    background:#f8fafc;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 5px 15px rgba(0,0,0,0.1);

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
<div class="title">
⭐ AI Interview Feedback
</div>
""",
unsafe_allow_html=True
)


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



# Debug (remove after testing)
# st.write(user)



# =========================
# Feedback Form
# =========================

st.markdown(
"""
<div class="feedback-card">
""",
unsafe_allow_html=True
)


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



st.markdown(
"""
</div>
""",
unsafe_allow_html=True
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


            st.info(

f"""
⭐ Rating : {item['rating']}/5


💬 Feedback:

{item['message']}


utc_time = datetime.strptime(
    item["created_at"],
    "%Y-%m-%d %H:%M:%S"
)


india_time = utc_time + timedelta(
    hours=5,
    minutes=30
)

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