import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.title("🤖 AI Interview")

        st.divider()

        st.subheader("🏠 Navigation")

        st.page_link(
            "app.py",
            label="🏠 Home"
        )


        st.divider()


        st.subheader("👤 User Account")

        st.page_link(
            "pages/Login.py",
            label="👤 User Login"
        )

        st.page_link(
            "pages/Register.py",
            label="📝 User Register"
        )


        st.divider()


        st.subheader("🎓 Interview System")


        st.page_link(
            "pages/Dashboard.py",
            label="📊 Dashboard"
        )


        st.page_link(
            "pages/Resume_Analysis.py",
            label="📄 Resume Analysis"
        )


        st.page_link(
            "pages/Mock_Interview.py",
            label="🎤 Mock Interview"
        )


        st.page_link(
            "pages/Interview_History.py",
            label="📈 Interview History"
        )


        st.page_link(
            "pages/Feedback.py",
            label="⭐ Feedback"
        )


        st.page_link(
            "pages/Profile.py",
            label="👤 Profile"
        )


        st.divider()


        st.subheader("👑 Admin Panel")


        st.page_link(
            "pages/Admin.py",
            label="👑 Admin Login"
        )


        st.page_link(
            "pages/admin_register.py",
            label="🔐 Admin Register"
        )


        st.divider()


        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.clear()
            st.rerun()