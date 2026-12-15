# AI Interviewer

Resume-aware mock interview web application built with FastAPI, Streamlit, SQLAlchemy, Groq, pypdf, and SQLite.

## Setup

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
```

Set `GROQ_API_KEY` in `.env`. For video, create a Beyond Presence Managed Agent, copy the iframe `src` from its Studio **Embed** menu, and set `BEYOND_PRESENCE_EMBED_URL` to that HTTPS `bey.chat` URL. The managed iframe does not require an API key. Keep provider credentials out of the frontend.

## Run

Start the backend:

```powershell
uvicorn app.main:app --reload
```

Start the Streamlit UI in a second terminal:

```powershell
streamlit run app/ui/streamlit_app.py
```

Open the UI at `http://localhost:8501`. FastAPI documentation is available at `http://localhost:8000/docs`.

## Tests

```powershell
pytest -q
```

## Environment

See `.env.example` for Groq, database, avatar, upload-size, and question-count settings.

## Video mode

Video mode embeds the configured Beyond Presence Managed Agent only after explicit user consent. The Managed Agent's conversation transcript is not yet imported into the app's evaluation workflow; use Text Interview for scored answers. No camera or microphone access is mandatory for the application.
