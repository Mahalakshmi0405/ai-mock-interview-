from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Resume(Base):
    __tablename__ = "resumes"

    resume_id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid4()))
    candidate_id: Mapped[str] = mapped_column(String, ForeignKey("candidates.candidate_id"), nullable=False)
    original_filename: Mapped[str] = mapped_column(String, nullable=False)
    extracted_text: Mapped[str | None] = mapped_column(Text)
    parsed_profile: Mapped[str] = mapped_column(Text, default="{}")
    processing_status: Mapped[str] = mapped_column(String, default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
