import httpx
import streamlit as st

from api_client import friendly_http_error


def render(api_url: str) -> None:
    st.header("Upload your resume")
    uploaded = st.file_uploader("Choose a PDF resume", type=["pdf"])
    if uploaded:
        if st.button("Process resume", type="primary"):
            with st.spinner("Extracting resume text and creating profile..."):
                try:
                    response = httpx.post(
                        f"{api_url}/api/resumes/upload",
                        data={"candidate_id": st.session_state.candidate["candidate_id"]},
                        files={"file": (uploaded.name, uploaded.getvalue(), "application/pdf")},
                        timeout=60,
                    )
                    response.raise_for_status()
                    st.session_state.resume = response.json()
                    st.success("Resume processed successfully.")
                except httpx.HTTPStatusError as exc:
                    detail = exc.response.json().get("detail", str(exc))
                    st.error(detail)
                except httpx.HTTPError as exc:
                    st.error(friendly_http_error(exc, "Resume processing failed"))

    resume = st.session_state.get("resume")
    if resume:
        st.subheader("Extracted profile")
        profile = resume["candidate_profile"]
        if profile["skills"]:
            st.write("**Skills:** " + ", ".join(profile["skills"]))
        if profile["projects"]:
            st.write("**Projects:** " + ", ".join(profile["projects"]))
        if profile["tools"]:
            st.write("**Tools:** " + ", ".join(profile["tools"]))
        st.write(profile["summary"])
        with st.expander("Extracted text preview"):
            st.write(resume["extracted_summary"])
        if st.button("Continue", type="primary"):
            st.session_state.screen = "mode"
            st.rerun()
