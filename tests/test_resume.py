import pytest

from app.services.resume_service import ResumeService


def test_resume_rejects_non_pdf() -> None:
    with pytest.raises(ValueError, match="readable PDF"):
        ResumeService().extract_text(b"not a pdf")


def test_resume_extracts_empty_pdf_message() -> None:
    from io import BytesIO
    from reportlab.pdfgen import canvas

    buffer = BytesIO()
    pdf_writer = canvas.Canvas(buffer)
    pdf_writer.showPage()
    pdf_writer.save()
    pdf = buffer.getvalue()
    with pytest.raises(ValueError, match="No readable text"):
        ResumeService().extract_text(pdf)
