import os
import sys
from pathlib import Path

import httpx
import streamlit as st

UI_DIR = Path(__file__).resolve().parent
if str(UI_DIR) not in sys.path:
    sys.path.insert(0, str(UI_DIR))

from candidate_form import render as candidate_render
from home import render as home_render
from interview_mode import render as mode_render
from resume_upload import render as resume_render
from results import render as results_render
from text_interview import render as text_render
from video_interview import render as video_render
from auth import render as auth_render


st.set_page_config(page_title="AI Interviewer", page_icon="AI", layout="wide")
api_url = os.getenv("AI_INTERVIEWER_API_URL", "http://127.0.0.1:8000").rstrip("/")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@700&display=swap');
    :html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #f4f6f8; color: #172033; }
    [data-testid="stHeader"] { background: transparent; }
    .block-container { max-width: 1180px; padding-top: 2.2rem; padding-bottom: 3rem; }
    h1, h2, h3 { color: #172033; letter-spacing: -0.03em; }
    .brand-panel { position: relative; display: flex; flex-direction: column; min-height: 650px; overflow: hidden; padding: 34px 38px 26px; border-radius: 24px; color: white; background: linear-gradient(145deg, #18233a 0%, #25436b 58%, #ba655d 150%); box-shadow: 0 24px 65px rgba(23,32,51,.18); }
    .brand-topline { display:flex; align-items:center; gap:12px; color:#dce7f2; font-size:11px; font-weight:800; letter-spacing:.12em; }
    .brand-mark { width: 42px; height: 42px; display: grid; place-items: center; border: 1px solid rgba(255,255,255,.5); border-radius: 13px; font-weight: 800; letter-spacing: .08em; }
    .eyebrow { color: #a9d6ff; font-size: 12px; letter-spacing: .18em; font-weight: 700; }
    .brand-copy { position:relative; z-index:1; margin-top:42px; }
    .brand-panel h1 { color: white; max-width: 470px; font-family: 'Playfair Display', serif; font-size: clamp(36px, 4vw, 52px); line-height: 1.04; }
    .brand-copy > p:last-child { max-width: 420px; color: #dce7f2; font-size: 15px; line-height: 1.7; }
    .brand-collage { position:relative; flex:1; min-height:230px; margin:4px 0 12px; }
    .collage-back,.collage-front { position:absolute; overflow:hidden; border-radius:19px; box-shadow:0 20px 38px rgba(7,15,28,.26); }
    .collage-back { top:20px; left:9%; width:49%; height:185px; transform:rotate(-7deg); background:linear-gradient(145deg,#e9b18f,#d77a69 48%,#394d68); }
    .collage-back span { position:absolute; top:14px; left:14px; color:white; font-size:8px; letter-spacing:.15em; font-weight:800; }
    .collage-back i { position:absolute; left:35%; top:34px; width:80px; height:80px; border-radius:50%; background:linear-gradient(145deg,#ffe3bd,#d99578); box-shadow:0 20px 40px rgba(28,32,49,.24); }
    .collage-front { top:36px; right:9%; width:48%; height:193px; transform:rotate(5deg); border:5px solid rgba(255,255,255,.9); background:linear-gradient(155deg,#eef2ed,#c0d0c8 60%,#788b8d); }
    .collage-front small { position:absolute; top:10px; left:12px; color:#64726f; font-size:7px; letter-spacing:.1em; font-weight:800; }
    .collage-person { position:absolute; left:50%; top:28px; transform:translateX(-50%); width:74px; height:110px; }
    .collage-person i { position:absolute; left:23px; top:0; width:34px; height:44px; border-radius:45%; background:linear-gradient(145deg,#80594a,#d29b7d); box-shadow:0 -8px 0 2px #332b30; }
    .collage-person:after { content:""; position:absolute; left:5px; bottom:0; width:66px; height:62px; border-radius:34px 34px 6px 6px; background:linear-gradient(120deg,#354a63,#607a85); }
    .collage-caption { position:absolute; z-index:1; left:-12px; bottom:9px; padding:10px 13px; border-radius:10px; background:white; color:#273448; font-size:9px; line-height:1.4; font-weight:700; box-shadow:0 10px 24px rgba(29,43,61,.19); }
    .collage-badge { position:absolute; z-index:2; right:2%; top:2px; display:flex; align-items:center; gap:8px; padding:9px 12px; border-radius:12px; color:#263248; background:white; box-shadow:0 12px 25px rgba(7,15,28,.2); transform:rotate(3deg); }
    .collage-badge b { display:grid; place-items:center; width:32px; height:32px; border:3px solid #5b9982; border-radius:50%; color:#366e5a; font-size:11px; }
    .collage-badge span { font-size:9px; font-weight:700; }
    .brand-foot { display:flex; justify-content:space-between; gap:8px; padding-top:16px; border-top:1px solid rgba(255,255,255,.18); color:#dce7f2; font-size:9px; }
    .auth-heading { margin:0 0 25px; }
    .auth-heading h2 { margin:0 0 8px; font-family:'Playfair Display',serif; font-size:36px; }
    .auth-heading > p:last-child { color:#778092; font-size:14px; }
    .auth-kicker { color: #d05d55; font-size: 12px; letter-spacing: .16em; font-weight: 800; }
    .stTabs [data-baseweb="tab-list"] { gap: 24px; border-bottom: 1px solid #e7ebf0; }
    .stTabs [data-baseweb="tab"] { height: 46px; padding: 0 4px; }
    .stTextInput input { border-radius: 10px !important; min-height: 48px; border: 1px solid #d9dee6; }
    .stButton button { border-radius: 10px; min-height: 48px; font-weight: 700; border: 0; }
    .stButton button[kind="primary"] { background: #d05d55; }
    .stButton button[kind="primary"]:hover { background: #b94d46; }
    [data-testid="stMetric"] { background: white; padding: 18px; border-radius: 14px; border: 1px solid #e7ebf0; }
    .home-eyebrow { color: #c65a51; font-size: 11px; font-weight: 800; letter-spacing: .16em; margin: 0 0 18px; }
    .home-title { font-family: 'Playfair Display', serif; font-size: clamp(42px, 5vw, 66px); line-height: 1.02; letter-spacing: -.04em; margin: 0 0 22px; }
    .home-description { max-width: 500px; color: #687386; font-size: 17px; line-height: 1.75; margin-bottom: 24px; }
    .showcase { position: relative; min-height: 460px; max-width: 540px; margin: 10px auto 42px; }
    .showcase-glow { position: absolute; width: 75%; height: 80%; top: 10%; left: 15%; border-radius: 50%; background: radial-gradient(circle, rgba(226,119,99,.24), rgba(90,133,164,.10) 55%, transparent 72%); filter: blur(8px); }
    .showcase-photo { position: absolute; overflow: hidden; border-radius: 26px; box-shadow: 0 28px 60px rgba(29,43,61,.19); }
    .photo-back { top: 24px; left: 7%; width: 54%; height: 310px; transform: rotate(-8deg); background: linear-gradient(155deg,#f6c6a9,#e77968 48%,#293f5d); }
    .photo-back:after { content: ""; position: absolute; inset: 45% -15% -22%; border-radius: 50% 50% 0 0; background: linear-gradient(145deg,#17263b,#3e607b); }
    .photo-orbit { position: absolute; width: 190px; height: 190px; top: 50px; left: 50%; transform: translateX(-50%); border: 1px solid rgba(255,255,255,.55); border-radius: 50%; }
    .photo-label { position: absolute; z-index: 1; top: 22px; left: 20px; color: white; font-size: 9px; font-weight: 700; letter-spacing: .15em; }
    .photo-horizon { position: absolute; z-index: 1; width: 90px; height: 90px; top: 100px; left: calc(50% - 45px); border-radius: 50%; background: linear-gradient(145deg,#ffe4c5,#f2a080); box-shadow: 0 12px 30px rgba(57,34,32,.25); }
    .photo-front { top: 70px; right: 4%; width: 54%; height: 325px; transform: rotate(5deg); background: linear-gradient(155deg,#edf2f2,#c7d9d4 57%,#d19c87); border: 7px solid rgba(255,255,255,.88); }
    .live-dot { position: absolute; top: 19px; left: 18px; width: 8px; height: 8px; border-radius: 50%; background: #d65f52; box-shadow: 0 0 0 4px rgba(214,95,82,.12); }
    .card-overline { position: absolute; top: 18px; left: 34px; font-size: 8px; color: #64726f; letter-spacing: .13em; font-weight: 800; }
    .avatar-illustration { position: absolute; left: 50%; top: 58px; transform: translateX(-50%); width: 120px; height: 150px; }
    .avatar-head { position: absolute; left: 35px; top: 0; width: 55px; height: 69px; border-radius: 45% 45% 48% 48%; background: linear-gradient(145deg,#7c5145,#d29b7d); }
    .avatar-head:before { content: ""; position: absolute; left: -3px; top: -8px; width: 62px; height: 32px; border-radius: 50% 50% 25% 25%; background: #332b30; }
    .avatar-body { position: absolute; left: 7px; bottom: 0; width: 110px; height: 82px; border-radius: 52px 52px 10px 10px; background: linear-gradient(120deg,#354a63,#607a85); }
    .question-float { position: absolute; bottom: 19px; left: -19px; padding: 15px 19px; border-radius: 14px; background: white; color: #273448; font-size: 12px; line-height: 1.45; font-weight: 700; box-shadow: 0 12px 32px rgba(29,43,61,.17); transform: rotate(-3deg); }
    .score-float,.resume-float { position: absolute; z-index: 2; display: flex; align-items: center; gap: 11px; padding: 12px 15px; border-radius: 15px; background: rgba(255,255,255,.96); box-shadow: 0 13px 35px rgba(29,43,61,.14); }
    .score-float { top: 9px; right: 0; transform: rotate(3deg); }
    .resume-float { bottom: 30px; right: 0; transform: rotate(-2deg); }
    .score-float b,.resume-float b { display: block; font-size: 11px; color: #263248; }
    .score-float small,.resume-float small { display: block; color: #788292; font-size: 9px; margin-top: 3px; }
    .score-ring { display: grid; place-items: center; width: 38px; height: 38px; border: 3px solid #5b9982; border-radius: 50%; color: #366e5a; font-weight: 800; font-size: 12px; }
    .resume-icon { display: grid; place-items: center; width: 35px; height: 39px; border-radius: 8px; background: #f7e9e4; color: #bb5b50; font-size: 10px; font-weight: 800; }
    .resume-float i { font-style: normal; color: #4b9678; font-weight: 800; }
    .home-section-head { display: flex; align-items: end; justify-content: space-between; gap: 24px; margin: 50px 0 18px; }
    .home-section-head h2 { font-family: 'Playfair Display',serif; font-size: 34px; margin: 0; }
    .home-section-head > p { max-width: 320px; color: #778092; font-size: 13px; }
    .feature-card { height: 100%; min-height: 170px; padding: 23px; border: 1px solid #e7eaf0; border-radius: 18px; background: rgba(255,255,255,.83); box-shadow: 0 8px 26px rgba(31,43,59,.04); }
    .feature-card > span { display: inline-block; margin-bottom: 18px; color: #c65a51; font-size: 11px; font-weight: 800; letter-spacing: .1em; }
    .feature-card h3 { font-family: 'DM Sans',sans-serif; font-size: 16px; margin: 0 0 9px; }
    .feature-card p { color: #778092; font-size: 12px; line-height: 1.7; margin: 0; }
    @media (max-width: 900px) {
      .brand-panel { min-height: 450px; padding: 26px; }
      .brand-copy { margin-top:24px; }
      .brand-panel h1 { font-size: 38px; }
      .brand-foot { flex-wrap:wrap; }
      .auth-heading h2 { font-size:30px; }
      .showcase { min-height: 390px; }
      .home-section-head { display: block; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

try:
    health = httpx.get(f"{api_url}/api/health", timeout=3)
    health.raise_for_status()
except (httpx.ConnectError, httpx.TimeoutException):
    st.error("Backend unavailable. Start the FastAPI server on http://127.0.0.1:8000, then refresh this page.")
    st.stop()

if "auth" not in st.session_state:
    st.session_state.auth = None
if "screen" not in st.session_state:
    st.session_state.screen = "auth"

if st.session_state.auth is None:
    auth_render(api_url)
    st.stop()

if st.session_state.screen == "auth":
    st.session_state.screen = "welcome"

screen = st.session_state.screen
if screen == "welcome":
    home_render(api_url)
elif screen == "candidate":
    candidate_render(api_url)
elif screen == "resume":
    resume_render(api_url)
elif screen == "mode":
    mode_render(api_url)
elif screen == "text":
    text_render(api_url)
elif screen == "video":
    video_render(api_url)
elif screen == "results":
    results_render(api_url)
