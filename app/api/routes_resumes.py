from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile

from app.config import get_settings
from app.database.connection import get_db
from app.database.repositories import CandidateRepository, ResumeRepository
from app.services.resume_service import ResumeService

router = APIRouter(prefix="/api/resumes", tags=["resumes"])


@router.post("/upload")
async def upload_resume(
    candidate_id: str = Form(...),
    file: UploadFile = File(...),
    db=Depends(get_db),
):
    if CandidateRepository(db).get(candidate_id) is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=422, detail="Only PDF resume files are supported")

    content = await file.read()
    settings = get_settings()
    if len(content) > settings.max_resume_size_mb * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"Resume exceeds the {settings.max_resume_size_mb} MB upload limit")
    if not content.startswith(b"%PDF"):
        raise HTTPException(status_code=422, detail="The file is not a valid PDF")

    try:
        extracted = ResumeService().extract_text(content)
        candidate = CandidateRepository(db).get(candidate_id)
        profile = ResumeService().profile(extracted, candidate.target_role)
        resume = ResumeRepository(db).create(candidate_id, file.filename, extracted, profile, "completed")
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

    return {
        "resume_id": resume.resume_id,
        "processing_status": resume.processing_status,
        "candidate_profile": profile,
        "extracted_summary": extracted[:1200],
    }
