from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
from database import get_connection


# ==========================
# Page Config
# ==========================

st.set_page_config(
    page_title="Interview History",
    page_icon="📜",
    layout="wide"
)



# ==========================
# CSS
# ==========================

st.markdown(
"""
<style>

.main-title{

font-size:42px;
font-weight:800;
text-align:center;
margin-bottom:20px;

}


.history-card{

background:#ffffff;
padding:25px;
border-radius:18px;
box-shadow:0px 5px 20px rgba(0,0,0,0.12);
margin-bottom:20px;

}


.score{

font-size:28px;
font-weight:bold;

}


</style>
""",
unsafe_allow_html=True
)



# ==========================
# Title
# ==========================

st.markdown(
"""
<div class="main-title">

📜 Interview History

</div>
""",
unsafe_allow_html=True
)


st.caption(
"Track your AI mock interview performance and improvement."
)



# ==========================
# Login Check
# ==========================

if "user" not in st.session_state or st.session_state.user is None:

    st.warning(
        "Please login first."
    )

    st.stop()



user_id = st.session_state.user["id"]



# ==========================
# Database Fetch
# ==========================

conn = get_connection()

cursor = conn.cursor()


cursor.execute(
"""
SELECT *

FROM interviews

WHERE user_id=?

ORDER BY id DESC

""",
(user_id,)
)


interviews = cursor.fetchall()


conn.close()



# ==========================
# Statistics
# ==========================

if interviews:


    total = len(interviews)


    scores = [

        i["score"]

        for i in interviews

        if i["score"] is not None

    ]


    average = sum(scores)/len(scores) if scores else 0



    col1,col2,col3 = st.columns(3)


    with col1:

        st.metric(
            "Total Interviews",
            total
        )


    with col2:

        st.metric(
            "Average Score",
            f"{average:.1f}%"
        )


    with col3:

        best = max(scores) if scores else 0

        st.metric(
            "Best Score",
            f"{best}%"
        )



    st.divider()



# ==========================
# Display History
# ==========================


if not interviews:


    st.info(
        "No interview history available. Start your AI Mock Interview 🚀"
    )



else:


    for index,item in enumerate(interviews,1):


        score = item["score"] or 0


        with st.expander(
            f"🎤 Interview {index} | Score {score}%"
        ):


            st.markdown(
            """
            <div class="history-card">
            """,
            unsafe_allow_html=True
            )


            st.subheader(
                f"💼 {item['job_role']}"
            )


            st.write(
                f"📚 Subject: {item['subject']}"
            )


            st.progress(
                score/100
            )


            st.markdown(
                f"""
                <div class="score">

                ⭐ Score : {score}%

                </div>

                """,
                unsafe_allow_html=True
            )


            st.write(
                "❓ Question"
            )

            st.info(
                item["question"]
            )


            st.write(
                "💬 Your Answer"
            )

            st.success(
                item["answer"]
            )


            st.write(
                "🤖 AI Feedback"
            )

            st.write(
                item["feedback"]
            )


            col1,col2,col3 = st.columns(3)


            with col1:

                st.write(
                    "✅ Strengths"
                )

                st.write(
                    item["strengths"]
                )


            with col2:

                st.write(
                    "⚠️ Weakness"
                )

                st.write(
                    item["weaknesses"]
                )


            with col3:

                st.write(
                    "🚀 Improvements"
                )

                st.write(
                    item["improvements"]
                )


            st.caption(
                f"📅 Date: {item['interview_date']}"
            )


            st.markdown(
            "</div>",
            unsafe_allow_html=True
            )