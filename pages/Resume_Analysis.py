from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as sts
import os
import time
import streamlit as st
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
from PyPDF2 import PdfReader

from resume.resume_analyzer import analyze_resume

from database import save_resume



# =============================
# Page Config
# =============================

st.set_page_config(

    page_title="Resume Analysis",

    page_icon="📄",

    layout="wide"

)



# =============================
# Custom CSS
# =============================

st.markdown(
"""
<style>

.resume-card{

padding:20px;
border-radius:15px;
background:#f8fafc;
border:1px solid #e5e7eb;

}

</style>

""",
unsafe_allow_html=True
)



# =============================
# Login Check
# =============================

if "logged_in" not in st.session_state or not st.session_state.logged_in:


    st.warning(
        "Please Login First 🔐"
    )

    st.stop()



user = st.session_state.user




# =============================
# Header
# =============================

st.title(
    "📄 AI Resume Upload & Analysis"
)


st.write(
    f"Welcome **{user['name']}** 👋"
)


st.divider()




# =============================
# Upload Folder
# =============================

UPLOAD_FOLDER = "uploads"


if not os.path.exists(UPLOAD_FOLDER):

    os.makedirs(
        UPLOAD_FOLDER
    )




# =============================
# File Upload
# =============================

uploaded_file = st.file_uploader(

    "📤 Upload Resume PDF",

    type=["pdf"]

)



if uploaded_file:



    file_path = os.path.join(

        UPLOAD_FOLDER,

        uploaded_file.name

    )



    with open(
        file_path,
        "wb"
    ) as f:

        f.write(
            uploaded_file.getbuffer()
        )



    st.success(
        "Resume Uploaded Successfully ✅"
    )



    # =============================
    # Extract Text
    # =============================


    resume_text = ""


    try:


        pdf_reader = PdfReader(
            file_path
        )


        for page in pdf_reader.pages:


            text = page.extract_text()


            if text:

                resume_text += text



    except Exception as e:


        st.error(
            f"PDF Reading Error: {e}"
        )

        st.stop()




    # =============================
    # Preview
    # =============================


    st.subheader(
        "📃 Resume Preview"
    )


    with st.expander(
        "View Extracted Text"
    ):


        st.write(
            resume_text
        )




    st.divider()



    # =============================
    # Analyze Resume
    # =============================


    if st.button(

        "🤖 Analyze Resume",

        use_container_width=True

    ):



        if resume_text.strip()=="":


            st.warning(
                "Unable to read resume text."
            )

            st.stop()



        with st.spinner(

            "AI analyzing resume..."

        ):


            result = analyze_resume(

                resume_text

            )


            time.sleep(1)



        st.session_state.resume_result = result




        # =============================
        # Save Resume Data
        # =============================


        save_resume(

            user_id=user["id"],

            file_name=uploaded_file.name,

            resume_score=result.get(
                "score",
                0
            ),

            ats_score=result.get(
                "ats_score",
                result.get("score",0)
            ),

            skills=", ".join(

                result.get(
                    "skills",
                    []
                )

            )

        )



        st.success(
            "Resume Analysis Saved Successfully ✅"
        )




        # =============================
        # Result Display
        # =============================


        st.divider()


        st.subheader(
            "📊 Resume Report"
        )



        col1,col2,col3 = st.columns(3)



        col1.metric(

            "Resume Score",

            f"{result.get('score',0)}%"

        )



        col2.metric(

            "ATS Score",

            f"{result.get('ats_score',result.get('score',0))}%"

        )



        col3.metric(

            "Skills",

            len(
                result.get(
                    "skills",
                    []
                )
            )

        )




        st.subheader(
            "🛠 Skills Detected"
        )


        for skill in result.get(
            "skills",
            []
        ):


            st.success(
                skill
            )




        st.subheader(
            "💡 Suggestions"
        )



        score = result.get(
            "score",
            0
        )



        if score < 50:


            st.warning(

                "Improve your resume by adding projects, certifications and technical skills."

            )


        elif score < 80:


            st.info(

                "Good resume. Add more achievements and measurable results."

            )


        else:


            st.success(

                "Excellent resume profile 🚀"

            )