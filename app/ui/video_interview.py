import httpx
import streamlit as st
import streamlit.components.v1 as components

from api_client import friendly_http_error


def render(api_url: str) -> None:
    st.header("Video avatar interview")
    st.write("Connect to your configured Beyond Presence interviewer below.")
    try:
        response = httpx.get(f"{api_url}/api/video/status", timeout=10)
        response.raise_for_status()
        status = response.json()
    except httpx.HTTPError as exc:
        st.error(friendly_http_error(exc, "Could not check video configuration"))
        status = {"available": False, "message": "Video configuration could not be checked."}

    if not status["available"]:
        st.warning("Video avatar is not configured yet.")
        st.markdown(
            """
            1. Create a Managed Agent in [Beyond Presence Studio](https://bey.studio/agents).
            2. Open the agent's **Embed** option and copy the iframe `src` URL.
            3. Add it to the project `.env` as `BEYOND_PRESENCE_EMBED_URL`.
            4. Restart the backend and Streamlit, then choose Video Interview again.

            No API key is needed for this managed iframe integration. Never paste provider secrets into the browser.
            """,
        )
    else:
        consent = st.checkbox(
            "I agree to connect to Beyond Presence. My camera and microphone may be used and audio/video may be processed by that provider.",
            key="video_provider_consent",
        )
        if consent:
            st.caption("Your browser may ask for camera and microphone permissions. You can deny access and use text mode instead.")
            components.iframe(status["embed_url"], height=650, scrolling=True)
        else:
            st.info("Confirm the provider notice above to load the avatar and allow the browser to request device access.")

        st.warning(
            "The Managed Agent runs its own conversation. Its spoken transcript is not yet synced to this app's scoring report; use text mode for evaluated answers."
        )

    st.info("Text mode remains available if the avatar, camera, or microphone does not work.")
    if st.button("Continue with text fallback", type="primary"):
        st.session_state.screen = "text"
        st.rerun()
