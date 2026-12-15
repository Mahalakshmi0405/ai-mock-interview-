import json

from fastapi import APIRouter, Depends, HTTPException

from app.database.connection import get_db
from app.database.repositories import CandidateRepository, InterviewRepository
from app.schemas.interview_schema import AnswerSubmit, InterviewCreate
from app.services.interview_service import InterviewService

router = APIRouter(prefix="/api/interviews", tags=["interviews"])


@router.post("")
def create_interview(payload: InterviewCreate, db=Depends(get_db)):
    candidate_repo = CandidateRepository(db)
    candidate = candidate_repo.get(payload.candidate_id) if payload.candidate_id else None
    if candidate is None:
        if not payload.candidate_name or not payload.target_role:
            raise HTTPException(status_code=422, detail="Candidate name and target role are required")
        candidate = candidate_repo.create(payload.candidate_name, payload.target_role, payload.experience_level)
    session = InterviewRepository(db).create(candidate.candidate_id, payload.resume_id, payload.interview_mode)
    return {"session_id": session.session_id, "status": session.status, "candidate_id": candidate.candidate_id}


@router.get("/{session_id}")
def get_interview(session_id: str, db=Depends(get_db)):
    session = InterviewRepository(db).get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")
    candidate = CandidateRepository(db).get(session.candidate_id)
    return {
        "session_id": session.session_id,
        "candidate_id": session.candidate_id,
        "candidate_name": candidate.name if candidate else None,
        "target_role": candidate.target_role if candidate else None,
        "mode": session.mode,
        "status": session.status,
        "question_set": json.loads(session.question_set),
        "started_at": session.started_at,
        "ended_at": session.ended_at,
    }


@router.post("/{session_id}/start")
def start_interview(session_id: str, db=Depends(get_db)):
    repo = InterviewRepository(db)
    session = repo.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")
    candidate = CandidateRepository(db).get(session.candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return InterviewService(db).start(session_id, candidate)


@router.post("/{session_id}/answers")
def submit_answer(session_id: str, payload: AnswerSubmit, db=Depends(get_db)):
    session = InterviewRepository(db).get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")
    candidate = CandidateRepository(db).get(session.candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return InterviewService(db).submit_answer(session_id, payload.question_id, payload.answer_text, candidate)


@router.post("/{session_id}/end")
def end_interview(session_id: str, db=Depends(get_db)):
    return InterviewService(db).end(session_id)
