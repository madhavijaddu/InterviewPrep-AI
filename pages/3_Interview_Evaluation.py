import streamlit as st
from services.api_client import (
    evaluate_answers,
    save_interview
)

st.set_page_config(
    page_title="Interview Evaluation",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Interview Evaluation")


# Check interview data

if (
    not st.session_state.get("answers")
    or not st.session_state.get("questions")
    or "interview_settings" not in st.session_state
    or len(st.session_state["answers"])
    != len(st.session_state["questions"])
):

    st.warning("Please complete your mock interview first.")

    if st.button("Go to Mock Interview"):
        st.switch_page("pages/2_Mock_Interview.py")

    st.stop()


# Retrieve interview data

answers = st.session_state["answers"]
settings = st.session_state["interview_settings"]

st.write(f"**Job Role:** {settings['job_role']}")
st.write(f"**Interview Type:** {settings['interview_type']}")
st.write(f"**Difficulty:** {settings['difficulty']}")

st.divider()


# Generate AI evaluation

if "evaluations" not in st.session_state:

    st.info(
        "Generate personalized feedback for your interview answers."
    )

    st.caption(
        "Do not include personal or confidential information "
        "in your interview answers."
    )

    consent = st.checkbox(
        "I agree to send my interview answers "
        "to Google Gemini for evaluation."
    )

    if st.button(
        "Evaluate My Answers",
        type="primary",
        disabled=not consent
    ):

        try:

            with st.spinner(
                "AI is evaluating your interview answers..."
            ):

                evaluations = evaluate_answers(
                    answers,
                    settings
                )

            st.session_state["evaluations"] = evaluations

            st.rerun()

        except Exception as e:

            st.error(
                f"Unable to evaluate answers. "
                f"Error type: {type(e).__name__}"
            )


# Display evaluation results

if "evaluations" in st.session_state:

    evaluations = st.session_state["evaluations"]

    total_score = sum(
        item["score"] for item in evaluations
    )

    maximum_score = len(evaluations) * 10

    percentage = round(
        (total_score / maximum_score) * 100, 2
    )

    answered = sum(
        1 for item in evaluations
        if item["status"] == "Answered"
    )

    skipped = len(evaluations) - answered

    st.session_state["overall_score"] = percentage


    # Performance summary

    st.header("Performance Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Overall Score", f"{percentage}%")

    col2.metric("Answered", answered)

    col3.metric("Skipped", skipped)

    st.progress(percentage / 100)

    st.caption(
        f"Total Marks: {total_score}/{maximum_score}"
    )

    st.divider()


    # Question-wise performance chart

    st.header("Question-wise Performance")

    chart_data = {
        "Question": [
            f"Q{i}"
            for i in range(1, len(evaluations) + 1)
        ],
        "Score": [
            item["score"]
            for item in evaluations
        ]
    }

    st.bar_chart(
        chart_data,
        x="Question",
        y="Score"
    )

    st.divider()


    # Skill gap analysis

    st.header("Skill Gap Analysis")

    skill_scores = {}

    for item in evaluations:

        skill = item["skill"].strip().lower()

        if skill not in skill_scores:
            skill_scores[skill] = []

        if item["status"] == "Answered":
            skill_scores[skill].append(item["score"])

    for skill, scores in skill_scores.items():

        if not scores:
            st.info(f"{skill.title()} - Not Assessed")
            continue

        average = sum(scores) / len(scores)

        if average >= 8:
            st.success(f"{skill.title()} - Strong")

        elif average >= 5:
            st.warning(f"{skill.title()} - Needs Improvement")

        else:
            st.error(f"{skill.title()} - Needs More Practice")

    st.divider()


    # Personalized learning recommendations

    st.header("Personalized Learning Recommendations")

    recommendations = []

    for item in evaluations:

        if item["score"] < 8:

            recommendation = item["recommendation"]

            if recommendation not in recommendations:
                recommendations.append(recommendation)

    if recommendations:

        for i, recommendation in enumerate(
            recommendations, start=1
        ):
            st.write(f"{i}. {recommendation}")

    else:

        st.success(
            "Great performance! Continue practising "
            "more advanced interview questions."
        )

    st.divider()


    # Detailed answer feedback

    st.header("Detailed Answer Feedback")

    for i, item in enumerate(evaluations, start=1):

        with st.expander(
            f"Question {i} - Score: {item['score']}/10"
        ):

            st.subheader("Question")

            st.write(item["question"])

            st.subheader("Your Answer")

            if item["status"] == "Skipped":
                st.warning("You skipped this question.")

            else:
                st.write(item["answer"])

            st.subheader("Strengths")

            st.write(item["strengths"])

            st.subheader("Areas for Improvement")

            st.write(item["improvements"])

            st.subheader("AI Feedback")

            st.write(item["feedback"])

            st.subheader("Improved Sample Answer")

            st.info(item["sample_answer"])

    st.divider()

    st.caption(
        "AI-generated scores and feedback are approximate "
        "and intended for interview practice."
    )
        # Save interview results

    st.caption(
        "Saving stores your interview answers and feedback "
        "in the local database. Avoid confidential information."
    )

    if st.session_state.get("interview_saved"):

        st.success("Interview saved successfully!")

    else:

        if st.button(
            "Save Interview Results",
            type="primary"
        ):

            try:

                save_interview(
                    settings,
                    evaluations
                )

                st.session_state["interview_saved"] = True

                st.rerun()

            except Exception:

                st.error(
                    "Unable to save interview results."
                )

    if st.button("View Interview History"):

        st.switch_page(
            "pages/4_Interview_History.py"
        )
    if st.button("Start New Interview"):

        st.switch_page("pages/1_Interview_Setup.py")