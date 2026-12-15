import streamlit as st
from services.resume_parser import extract_resume_text
from services.api_client import generate_questions

st.set_page_config(
    page_title="Interview Setup",
    page_icon="📝",
    layout="centered"
)

st.title("Set Up Your Interview")

st.write(
    "Upload your resume and customize your mock interview."
)

st.divider()


# Interview setup form

with st.form("interview_setup_form"):

    st.subheader("Upload Your Resume")

    resume = st.file_uploader(
        "Choose your resume in PDF format",
        type=["pdf"]
    )

    st.subheader("Interview Preferences")

    job_role = st.selectbox(
        "Target Job Role",
        [
            "Software Developer",
            "Python Developer",
            "Frontend Developer",
            "Backend Developer",
            "Full Stack Developer",
            "Data Analyst",
            "Cyber Security Analyst"
        ],
        index=None,
        placeholder="Select your job role"
    )

    interview_type = st.radio(
        "Interview Type",
        ["Technical", "HR", "Mixed"],
        horizontal=True
    )

    col1, col2 = st.columns(2)

    with col1:
        difficulty = st.selectbox(
            "Difficulty Level",
            ["Beginner", "Intermediate", "Advanced"]
        )

    with col2:
        question_count = st.selectbox(
            "Number of Questions",
            [5, 10, 15]
        )

    st.caption(
        "For testing, use an anonymized resume without "
        "personal or confidential information."
    )

    consent = st.checkbox(
        "I agree to send my resume text to Google Gemini "
        "for generating interview questions."
    )

    submitted = st.form_submit_button(
        "Start Mock Interview",
        type="primary"
    )


# Process form submission

if submitted:

    if resume is None:
        st.error("Please upload your resume.")

    elif job_role is None:
        st.error("Please select your target job role.")

    elif not consent:
        st.warning("Please provide consent to continue.")

    else:

        try:

            resume_text = extract_resume_text(
                resume.getvalue()
            )

            if not resume_text:
                st.error("No text found in the PDF.")

            else:

                settings = {
                    "resume_name": resume.name,
                    "job_role": job_role,
                    "interview_type": interview_type,
                    "difficulty": difficulty,
                    "question_count": question_count
                }

                st.success("Resume processed successfully!")

                with st.spinner(
                    "AI is generating interview questions..."
                ):

                    questions = generate_questions(
                        resume_text,
                        settings
                    )

                # Clear previous interview data

                st.session_state.pop("questions", None)
                st.session_state.pop("resume_text", None)
                st.session_state.pop("interview_settings", None)
                st.session_state.pop("current_question", None)
                st.session_state.pop("answers", None)
                st.session_state.pop("evaluations", None)
                st.session_state.pop("overall_score", None)
                st.session_state.pop("interview_saved", None)

                for key in list(st.session_state.keys()):
                    if key.startswith("answer_"):
                        del st.session_state[key]

                # Store new interview data

                st.session_state["resume_text"] = resume_text

                st.session_state["interview_settings"] = settings

                st.session_state["questions"] = questions

                st.session_state["current_question"] = 0

                st.session_state["answers"] = []

                # Navigate to mock interview

                st.switch_page("pages/2_Mock_Interview.py")

        except Exception as e:

            st.error(
                f"Unable to process the request. "
                f"Error type: {type(e).__name__}"
            )


# Navigation

st.divider()

if st.button("Back to Home"):
    st.switch_page("app.py")