import streamlit as st

st.set_page_config(
    page_title="Mock Interview",
    page_icon="🎯",
    layout="centered"
)

st.title("🎯 Mock Interview")


# Check whether interview questions exist

if (
    not st.session_state.get("questions")
    or "interview_settings" not in st.session_state
):

    st.warning("Please set up your interview first.")

    if st.button("Go to Interview Setup"):
        st.switch_page("pages/1_Interview_Setup.py")

    st.stop()


# Retrieve interview data

questions = st.session_state["questions"]
settings = st.session_state["interview_settings"]

total_questions = len(questions)


# Initialize session state

if "current_question" not in st.session_state:
    st.session_state["current_question"] = 0

if "answers" not in st.session_state:
    st.session_state["answers"] = []


# Display interview details

st.write(f"**Job Role:** {settings['job_role']}")

st.write(
    f"**Interview Type:** {settings['interview_type']}"
)

st.write(f"**Difficulty:** {settings['difficulty']}")

st.divider()

current = st.session_state["current_question"]


# Interview progress

st.progress(current / total_questions)

st.caption(
    f"{current} of {total_questions} questions completed"
)


# Display current question

if current < total_questions:

    st.subheader(
        f"Question {current + 1} of {total_questions}"
    )

    with st.container(border=True):
        st.write(questions[current])

    answer = st.text_area(
        "Your Answer",
        placeholder="Type your answer here...",
        height=200,
        key=f"answer_{current}"
    )

    col1, col2 = st.columns(2)


    # Skip question

    with col1:

        if st.button(
            "Skip Question",
            use_container_width=True
        ):

            st.session_state["answers"].append({
                "question": questions[current],
                "answer": "",
                "status": "Skipped"
            })

            st.session_state["current_question"] += 1

            st.rerun()


    # Submit answer

    with col2:

        button_label = (
            "Finish Interview"
            if current == total_questions - 1
            else "Next Question"
        )

        if st.button(
            button_label,
            type="primary",
            use_container_width=True
        ):

            if not answer.strip():

                st.warning(
                    "Please enter an answer or skip the question."
                )

            else:

                st.session_state["answers"].append({
                    "question": questions[current],
                    "answer": answer.strip(),
                    "status": "Answered"
                })

                st.session_state["current_question"] += 1

                st.rerun()


# Interview completion

else:

    st.success("Interview completed successfully!")

    st.balloons()

    answered = sum(
        1 for item in st.session_state["answers"]
        if item["status"] == "Answered"
    )

    skipped = total_questions - answered

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Questions", total_questions)

    col2.metric("Answered", answered)

    col3.metric("Skipped", skipped)

    if st.button(
    "Get AI Feedback",
    type="primary"
     ):

     st.switch_page(
        "pages/3_Interview_Evaluation.py"
    )

    if st.button("Start New Interview"):
        st.switch_page("pages/1_Interview_Setup.py")