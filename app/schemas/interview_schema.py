from typing import Literal

from pydantic import BaseModel, Field


class InterviewCreate(BaseModel):
    candidate_name: str | None = None
    target_role: str | None = None
    experience_level: str = "Fresher"
    interview_mode: Literal["text", "video"] = "text"
    candidate_id: str | None = None
    resume_id: str | None = None


class InterviewSessionResponse(BaseModel):
    session_id: str
    status: str


class AnswerSubmit(BaseModel):
    question_id: str
    answer_text: str = Field(min_length=1)


class Progress(BaseModel):
    current: int
    total: int


class NextQuestion(BaseModel):
    question_id: str
    question_text: str
    category: str | None = None

