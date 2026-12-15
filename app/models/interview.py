from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    session_id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid4()))
    candidate_id: Mapped[str] = mapped_column(String, ForeignKey("candidates.candidate_id"), nullable=False)
    resume_id: Mapped[str | None] = mapped_column(String, ForeignKey("resumes.resume_id"))
    mode: Mapped[str] = mapped_column(String, default="text")
    status: Mapped[str] = mapped_column(String, default="created")
    question_set: Mapped[str] = mapped_column(Text, default="[]")
    started_at: Mapped[datetime | None] = mapped_column(DateTime)
    ended_at: Mapped[datetime | None] = mapped_column(DateTime)


class InterviewAnswer(Base):
    __tablename__ = "interview_answers"

    answer_id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid4()))
    session_id: Mapped[str] = mapped_column(String, ForeignKey("interview_sessions.session_id"), nullable=False)
    question_id: Mapped[str] = mapped_column(String, nullable=False)
    answer_text: Mapped[str] = mapped_column(Text, nullable=False)
    evaluation: Mapped[str] = mapped_column(Text, default="{}")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
