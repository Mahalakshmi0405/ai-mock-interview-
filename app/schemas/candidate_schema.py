from datetime import datetime

from pydantic import BaseModel, Field


class CandidateCreate(BaseModel):
    candidate_name: str = Field(min_length=1)
    target_role: str = Field(min_length=1)
    experience_level: str = "Fresher"


class CandidateResponse(BaseModel):
    candidate_id: str
    name: str
    target_role: str
    experience_level: str
    created_at: datetime
