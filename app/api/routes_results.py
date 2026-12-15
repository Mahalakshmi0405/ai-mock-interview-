import json
from io import BytesIO

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from app.database.connection import get_db
from app.database.repositories import InterviewRepository

router = APIRouter(prefix="/api/interviews", tags=["results"])


@router.get("/{session_id}/result")
def get_result(session_id: str, db=Depends(get_db)):
    repo = InterviewRepository(db)
    if not repo.get(session_id):
        raise HTTPException(status_code=404, detail="Interview session not found")
    result = repo.result(session_id)
    if not result:
        raise HTTPException(status_code=404, detail="Results not generated yet")
    return {
        "session_id": session_id,
        "overall_score": result.overall_score,
        "category_scores": json.loads(result.category_scores),
        "strengths": json.loads(result.strengths),
        "improvements": json.loads(result.improvements),
        "recommendations": json.loads(result.recommendations),
        "answer_feedback": json.loads(result.answer_feedback),
        "rubric_version": result.rubric_version,
        "partial": result.partial,
    }


@router.get("/{session_id}/report.pdf")
def download_report(session_id: str, db=Depends(get_db)):
    repo = InterviewRepository(db)
    result = repo.result(session_id)
    if not result:
        raise HTTPException(status_code=404, detail="Results not generated yet")

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 60
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "AI Interviewer Performance Report")
    y -= 35
    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, y, f"Overall score: {result.overall_score:.1f} / 100")
    y -= 24
    pdf.drawString(50, y, f"Rubric: {result.rubric_version} | Partial report: {'Yes' if result.partial else 'No'}")
    y -= 30
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Strengths")
    y -= 20
    pdf.setFont("Helvetica", 10)
    for item in json.loads(result.strengths):
        pdf.drawString(60, y, f"- {item}")
        y -= 16
    y -= 10
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Areas to improve")
    y -= 20
    pdf.setFont("Helvetica", 10)
    for item in json.loads(result.improvements):
        pdf.drawString(60, y, f"- {item}")
        y -= 16
    y -= 18
    pdf.setFont("Helvetica", 8)
    pdf.drawString(50, 40, "AI-generated coaching estimate; it is not a hiring prediction.")
    pdf.save()
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="application/pdf", headers={"Content-Disposition": f"attachment; filename=interview-{session_id}.pdf"})
