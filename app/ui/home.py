import streamlit as st


def render(api_url: str) -> None:
    user = st.session_state.auth["user"]
    top_left, top_right = st.columns([5, 1])
    with top_left:
        st.markdown("#### ◈  AI Interviewer")
        st.caption(f"Welcome back, {user['full_name']}")
    with top_right:
        if st.button("Sign out", use_container_width=True):
            import httpx

            try:
                httpx.post(
                    f"{api_url}/api/auth/logout",
                    headers={"Authorization": f"Bearer {st.session_state.auth['session_token']}"},
                    timeout=10,
                )
            except httpx.HTTPError:
                pass
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.session_state.auth = None
            st.session_state.screen = "auth"
            st.rerun()

    hero_copy, hero_art = st.columns([1.08, 0.92], gap="large", vertical_alignment="center")
    with hero_copy:
        st.markdown(
            """
            <p class="home-eyebrow">YOUR NEXT OPPORTUNITY STARTS HERE</p>
            <h1 class="home-title">Make your next<br>interview feel familiar.</h1>
            <p class="home-description">
              A calmer way to prepare. Practise role-specific questions grounded in your own experience,
              then leave with feedback you can put to work.
            </p>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Start a new interview  →", type="primary", key="start_interview"):
            st.session_state.screen = "candidate"
            st.rerun()
        st.caption("About 10 minutes · Your choice of text or video mode")

    with hero_art:
        st.markdown(
            """
            <div class="showcase">
              <div class="showcase-glow"></div>
              <div class="showcase-photo photo-back">
                <div class="photo-orbit"></div><span class="photo-label">PRACTICE WITH PURPOSE</span>
                <div class="photo-horizon"></div>
              </div>
              <div class="showcase-photo photo-front">
                <span class="live-dot"></span><span class="card-overline">YOUR PRACTICE SESSION</span>
                <div class="avatar-illustration"><div class="avatar-head"></div><div class="avatar-body"></div></div>
                <div class="question-float">“Tell me about a project<br>you’re proud of.”</div>
              </div>
              <div class="score-float"><span class="score-ring">82</span><span><b>Looking good</b><small>Clarity · 4.2 / 5</small></span></div>
              <div class="resume-float"><span class="resume-icon">CV</span><span><b>Resume matched</b><small>Questions tailored to you</small></span><i>✓</i></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="home-section-head">
          <div><p class="home-eyebrow">A BETTER WAY TO PREPARE</p><h2>Practice that moves you forward.</h2></div>
          <p>Thoughtful preparation, without the pressure of a real interview.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    features = st.columns(3, gap="medium")
    feature_content = [
        ("01", "Built around your story", "Questions draw on your resume, your role, and the experience you bring."),
        ("02", "Feedback with direction", "See what landed well and what to strengthen before the real conversation."),
        ("03", "A space that feels safe", "Practise privately at your own pace. Text interviews never need your camera."),
    ]
    for column, (number, title, description) in zip(features, feature_content):
        with column:
            st.markdown(
                f"""
                <div class="feature-card">
                  <span>{number}</span><h3>{title}</h3><p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
