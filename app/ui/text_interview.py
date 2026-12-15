import httpx
import streamlit as st

from api_client import friendly_http_error


def render(api_url: str) -> None:
    st.header("Text interview")
    progress = st.session_state.progress
    st.progress(progress["current"] / progress["total"])
    st.caption(f"Question {progress['current']} of {progress['total']}")
    question = st.session_state.current_question
    st.subheader(question["question_text"])

    answer = st.text_area(
        "Your answer",
        value="",
        height=180,
        key=f"answer_{question['question_id']}",
    )
    col1, col2 = st.columns([3, 1])
    with col1:
        submit = st.button("Submit Answer", type="primary")
    with col2:
        end = st.button("End Interview")

    if submit:
        if not answer.strip():
            st.error("Please enter an answer.")
        else:
            try:
                response = httpx.post(
                    f"{api_url}/api/interviews/{st.session_state.session_id}/answers",
                    json={"question_id": question["question_id"], "answer_text": answer.strip()},
                    timeout=60,
                )
                response.raise_for_status()
                data = response.json()
                if data["status"] == "completed":
                    st.session_state.result = data["result"]
                    st.session_state.screen = "results"
                    st.rerun()
                st.session_state.current_question = data["next_question"]
                st.session_state.progress = data["progress"]
                st.rerun()
            except httpx.HTTPStatusError as exc:
                st.error(exc.response.json().get("detail", "Could not submit the answer"))
            except httpx.HTTPError as exc:
                st.error(friendly_http_error(exc, "Could not submit the answer"))

    if end:
        try:
            response = httpx.post(f"{api_url}/api/interviews/{st.session_state.session_id}/end", timeout=60)
            response.raise_for_status()
            st.session_state.result = response.json()
            st.session_state.screen = "results"
            st.rerun()
        except httpx.HTTPError as exc:
            st.error(friendly_http_error(exc, "Could not end the interview"))
