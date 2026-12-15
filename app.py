import streamlit as st

st.set_page_config(
    page_title="InterviewPrep AI",
    page_icon="🎯",
    layout="wide"
)
st.title("🎯 InterviewPrep AI")

st.header("Prepare Smarter. Interview Better.")

st.write(
    "An AI-powered interview preparation platform "
    "designed to help freshers improve their interview skills."
)

if st.button("Start Preparing", type="primary"):
    st.switch_page("pages/1_Interview_Setup.py")

st.divider()
st.header("Key Features")

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):
        st.subheader("📄 Resume-Based Questions")
        st.write("Generate questions based on your resume.")

    with st.container(border=True):
        st.subheader("📊 Instant Feedback")
        st.write("Evaluate your interview answers.")

with col2:

    with st.container(border=True):
        st.subheader("🤖 AI Mock Interviews")
        st.write("Practise role-specific interviews.")

    with st.container(border=True):
        st.subheader("🎯 Skill Gap Analysis")
        st.write("Identify areas for improvement.")

st.divider()
st.header("How It Works")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.subheader("1️⃣")
    st.write("Upload Resume")

with col2:
    st.subheader("2️⃣")
    st.write("Select Job Role")

with col3:
    st.subheader("3️⃣")
    st.write("Attend Interview")

with col4:
    st.subheader("4️⃣")
    st.write("Get Feedback")

st.divider()

st.caption("© 2026 InterviewPrep AI")