from pydantic import BaseModel, Field


class DimensionScores(BaseModel):
    relevance: float = Field(0, ge=0, le=5)
    technical_correctness: float = Field(0, ge=0, le=5)
    clarity: float = Field(0, ge=0, le=5)
    completeness: float = Field(0, ge=0, le=5)
    practical_application: float = Field(0, ge=0, le=5)


class AnswerEvaluation(BaseModel):
    dimension_scores: DimensionScores
    reasoning: str
    strengths: list[str] = []
    missing_or_incorrect: list[str] = []
    improvement_suggestion: str
    answer_score: float = Field(0, ge=0, le=100)
