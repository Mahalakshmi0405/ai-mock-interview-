import httpx
import streamlit as st

from api_client import friendly_http_error


def render(api_url: str) -> None:
    brand_column, form_column = st.columns([1.05, 0.95], gap="large", vertical_alignment="center")

    with brand_column:
        st.markdown(
            """
            <section class="brand-panel">
              <div class="brand-topline"><span class="brand-mark">AI</span><span>AI INTERVIEWER</span></div>
              <div class="brand-copy">
                <p class="eyebrow">CAREER PRACTICE, REFINED</p>
                <h1>Turn preparation<br>into confidence.</h1>
                <p>Practise realistic interviews grounded in your resume, role, and experience.</p>
              </div>
              <div class="brand-collage">
                <div class="collage-back"><span>YOUR NEXT CHAPTER</span><i></i></div>
                <div class="collage-front">
                  <small>MOCK INTERVIEW · LIVE</small>
                  <div class="collage-person"><i></i></div>
                  <div class="collage-caption">Tell me about a project<br>you’re proud of.</div>
                </div>
                <div class="collage-badge"><b>82</b><span>Strong start</span></div>
              </div>
              <div class="brand-foot"><span>01 &nbsp; Resume-aware</span><span>02 &nbsp; Helpful feedback</span><span>03 &nbsp; Private practice</span></div>
            </section>
            """,
            unsafe_allow_html=True,
        )

    with form_column:
        st.markdown(
            """
            <div class="auth-heading">
              <p class="auth-kicker">YOUR PRACTICE SPACE</p>
              <h2>Welcome back</h2>
              <p>Sign in or create an account to begin.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        login_tab, signup_tab = st.tabs(["Sign in", "Create account"])

        with login_tab:
            email = st.text_input("Email address", key="login_email", placeholder="you@example.com")
            password = st.text_input("Password", key="login_password", type="password")
            if st.button("Sign in", type="primary", use_container_width=True, key="login_submit"):
                if not email.strip() or not password:
                    st.error("Enter both your email and password.")
                else:
                    try:
                        response = httpx.post(
                            f"{api_url}/api/auth/login",
                            json={"email": email.strip(), "password": password},
                            timeout=20,
                        )
                        if response.status_code == 401:
                            st.error("Incorrect email or password.")
                        else:
                            response.raise_for_status()
                            data = response.json()
                            st.session_state.auth = data
                            st.session_state.screen = "welcome"
                            st.success("Signed in successfully.")
                            st.rerun()
                    except httpx.HTTPError as exc:
                        st.error(friendly_http_error(exc, "Sign-in failed"))

        with signup_tab:
            full_name = st.text_input("Full name", key="signup_name", placeholder="Your name")
            email_new = st.text_input("Email address", key="signup_email", placeholder="you@example.com")
            password_new = st.text_input(
                "Create password",
                key="signup_password",
                type="password",
                help="Use at least 8 characters, one uppercase letter, and one number.",
            )
            if st.button("Create secure account", type="primary", use_container_width=True, key="signup_submit"):
                if len(full_name.strip()) < 2:
                    st.error("Please enter your full name.")
                elif "@" not in email_new or "." not in email_new:
                    st.error("Please enter a valid email address.")
                elif len(password_new) < 8:
                    st.error("Password must contain at least 8 characters.")
                elif not any(char.isupper() for char in password_new):
                    st.error("Password must contain an uppercase letter.")
                elif not any(char.isdigit() for char in password_new):
                    st.error("Password must contain a number.")
                else:
                    try:
                        response = httpx.post(
                            f"{api_url}/api/auth/signup",
                            json={
                                "full_name": full_name.strip(),
                                "email": email_new.strip(),
                                "password": password_new,
                            },
                            timeout=20,
                        )
                        if response.status_code == 409:
                            st.error("An account already exists with this email.")
                        else:
                            response.raise_for_status()
                            data = response.json()
                            st.session_state.auth = data
                            st.session_state.screen = "welcome"
                            st.success("Account created successfully.")
                            st.rerun()
                    except httpx.HTTPStatusError as exc:
                        detail = exc.response.json().get("detail", "Account creation failed.")
                        st.error(detail)
                    except httpx.HTTPError as exc:
                        st.error(friendly_http_error(exc, "Account creation failed"))

        st.caption("🔒 Your password is stored as a secure hash, never as plain text.")
