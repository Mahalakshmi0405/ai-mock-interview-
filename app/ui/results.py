import httpx
import streamlit as st

from api_client import friendly_http_error


def render(api_url: str) -> None:
    st.header("Interview results")
    result = st.session_state.result
    st.metric("Overall score", f"{result['overall_score']:.1f} / 100")
    st.write(f"**{result.get('score_band', 'Coaching estimate')}**")
    st.caption(result["score_disclaimer"])
    if result.get("partial"):
        st.warning(
            f"This is a partial report: {result.get('completed_questions', 0)} of "
            f"{result.get('planned_questions', 0)} planned questions were answered."
        )

    st.subheader("Category performance")
    for name, score in result["category_scores"].items():
        st.write(name)
        st.progress(min(score, 100) / 100)
        st.caption(f"{score:.1f} / 100")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Strengths")
        for item in result["strengths"]:
            st.write(f"- {item}")
    with col2:
        st.subheader("Areas to improve")
        for item in result["improvements"]:
            st.write(f"- {item}")

    st.subheader("Question-by-question feedback")
    for feedback in result["answer_feedback"]:
        with st.expander(f"{feedback['question_id']} — {feedback['answer_score']:.1f}/100"):
            st.write(f"**Question:** {feedback['question_text']}")
            st.write(f"**Answer:** {feedback['answer_text']}")
            st.write(f"**Reasoning:** {feedback['reasoning']}")
            st.write(f"**Improve:** {feedback['improvement_suggestion']}")

    st.subheader("Suggested practice topics")
    for item in result["recommendations"]:
        st.write(f"- {item}")

    if st.button("Download PDF report"):
        try:
            response = httpx.get(
                f"{api_url}/api/interviews/{st.session_state.session_id}/report.pdf",
                timeout=30,
            )
            response.raise_for_status()
            st.download_button(
                "Save interview report",
                data=response.content,
                file_name=f"interview-{st.session_state.session_id}.pdf",
                mime="application/pdf",
            )
        except httpx.HTTPError as exc:
            st.error(friendly_http_error(exc, "Could not generate the PDF"))

    if st.button("Start New Interview", type="primary"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.session_state.screen = "welcome"
        st.rerun()
