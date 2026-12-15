from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class InterviewResult(Base):
    __tablename__ = "interview_results"

    result_id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid4()))
    session_id: Mapped[str] = mapped_column(String, ForeignKey("interview_sessions.session_id"), nullable=False)
    overall_score: Mapped[float] = mapped_column(Float, default=0)
    category_scores: Mapped[str] = mapped_column(Text, default="{}")
    strengths: Mapped[str] = mapped_column(Text, default="[]")
    improvements: Mapped[str] = mapped_column(Text, default="[]")
    recommendations: Mapped[str] = mapped_column(Text, default="[]")
    answer_feedback: Mapped[str] = mapped_column(Text, default="[]")
    rubric_version: Mapped[str] = mapped_column(String, default="v1")
    partial: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
