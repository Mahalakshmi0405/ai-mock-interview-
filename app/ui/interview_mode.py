import httpx
import streamlit as st

from api_client import friendly_http_error


def render(api_url: str) -> None:
    st.header("Choose interview mode")
    mode_label = st.radio(
        "Interview type",
        ["Text Interview", "Video Avatar Interview"],
        help="The video option is used only if Beyond Presence is configured.",
    )
    st.write("**Plan:** 8–10 minutes")
    st.write("**Questions:** Up to the configured interview question limit")
    if st.button("Start Interview", type="primary"):
        candidate = st.session_state.candidate
        resume = st.session_state.get("resume")
        payload = {
            "candidate_id": candidate["candidate_id"],
            "resume_id": resume["resume_id"] if resume else None,
            "interview_mode": "video" if mode_label.startswith("Video") else "text",
        }
        try:
            response = httpx.post(f"{api_url}/api/interviews", json=payload, timeout=30)
            response.raise_for_status()
            created = response.json()
            start = httpx.post(f"{api_url}/api/interviews/{created['session_id']}/start", timeout=60)
            start.raise_for_status()
            data = start.json()
            st.session_state.session_id = created["session_id"]
            used_fallback = data.get("status") == "fallback"
            if used_fallback:
                st.warning(data["message"])
                data = data["interview"]
            st.session_state.screen = (
                "text"
                if used_fallback
                else "video" if payload["interview_mode"] == "video" else "text"
            )
            st.session_state.current_question = data["question"]
            st.session_state.progress = data["progress"]
            st.rerun()
        except httpx.HTTPStatusError as exc:
            st.error(exc.response.json().get("detail", "Could not start the interview"))
        except httpx.HTTPError as exc:
            st.error(friendly_http_error(exc, "Could not reach the interview service"))
