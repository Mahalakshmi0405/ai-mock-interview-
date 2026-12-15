from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from app.api.routes_candidates import router as candidate_router
from app.api.routes_auth import router as auth_router
from app.api.routes_interviews import router as interview_router
from app.api.routes_resumes import router as resume_router
from app.api.routes_results import router as result_router
from app.api.routes_video import router as video_router
from app.database.connection import create_tables

@asynccontextmanager
async def lifespan(_: FastAPI):
    create_tables()
    yield


app = FastAPI(
    title="AI Interviewer",
    version="1.0",
    description="Resume-aware mock interview platform",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(candidate_router)
app.include_router(auth_router)
app.include_router(resume_router)
app.include_router(interview_router)
app.include_router(result_router)
app.include_router(video_router)


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "service": "ai-interviewer"}


@app.get("/", include_in_schema=False)
def root() -> RedirectResponse:
    return RedirectResponse(url="http://127.0.0.1:8501")
