import httpx
import streamlit as st

from api_client import friendly_http_error


def render(api_url: str) -> None:
    st.header("Candidate details")
    name = st.text_input("Candidate name")
    role = st.text_input("Target job role", placeholder="For example: Data Analyst")
    experience = st.selectbox("Experience level", ["Fresher", "0-2 years", "3+ years"])
    if st.button("Continue", type="primary"):
        if not name.strip():
            st.error("Please enter your name.")
        elif not role.strip():
            st.error("Please enter a target job role.")
        else:
            try:
                response = httpx.post(
                    f"{api_url}/api/candidates",
                    json={
                        "candidate_name": name.strip(),
                        "target_role": role.strip(),
                        "experience_level": experience,
                    },
                    timeout=20,
                )
                response.raise_for_status()
                st.session_state.candidate = response.json()
                st.session_state.screen = "resume"
                st.rerun()
            except httpx.HTTPError as exc:
                st.error(friendly_http_error(exc, "Could not save candidate details"))
