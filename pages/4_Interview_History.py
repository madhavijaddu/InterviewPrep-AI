import streamlit as st

from services.api_client import get_interview_history

st.set_page_config(
    page_title="Interview History",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Interview History")

st.write(
    "Review your previous interviews and track your progress."
)

st.divider()

try:

    history = get_interview_history()

except Exception:

    st.error(
        "Unable to retrieve interview history."
    )

    st.stop()

if not history:

    st.info("No saved interviews found.")

else:

    total = len(history)

    average = round(
        sum(item["overall_score"] for item in history)
        / total,
        2
    )

    best = max(
        item["overall_score"] for item in history
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Interviews", total)

    col2.metric("Average Score", f"{average}%")

    col3.metric("Best Score", f"{best}%")

    st.divider()

    # Performance trend

    st.header("Performance Trend")

    ordered_history = list(reversed(history))

    st.line_chart({
        "Score": [
            item["overall_score"]
            for item in ordered_history
        ]
    })

    st.divider()

    # Previous interviews

    st.header("Previous Interviews")

    for item in history:

        with st.expander(
            f"{item['job_role']} | "
            f"{item['overall_score']}% | "
            f"{item['created_at'][:10]}"
        ):

            st.write(
                f"**Interview Type:** {item['interview_type']}"
            )

            st.write(
                f"**Difficulty:** {item['difficulty']}"
            )

            st.write(
                f"**Total Questions:** {item['total_questions']}"
            )

            st.write(
                f"**Answered:** {item['answered_questions']}"
            )

            st.write(
                f"**Skipped:** {item['skipped_questions']}"
            )

            st.divider()

            for i, result in enumerate(
                item["evaluation_data"], start=1
            ):

                st.markdown(
                    f"**Question {i}: {result['question']}**"
                )

                st.write(
                    f"Score: {result['score']}/10"
                )

                st.write(
                    "Your Answer:",
                    result["answer"] or "Skipped"
                )

                st.write(
                    "Feedback:",
                    result["feedback"]
                )

                st.info(result["sample_answer"])

                st.divider()

if st.button("Back to Home"):

    st.switch_page("app.py")