from app.schemas.evaluation_schema import AnswerEvaluation, DimensionScores
from app.services.groq_service import GroqService


WEIGHTS = {
    "default": {
        "relevance": 0.20,
        "technical_correctness": 0.30,
        "clarity": 0.15,
        "completeness": 0.20,
        "practical_application": 0.15,
    },
    "behavioural": {
        "relevance": 0.20,
        "technical_correctness": 0.10,
        "clarity": 0.20,
        "completeness": 0.25,
        "practical_application": 0.25,
    },
}


class EvaluationService:
    rubric_version = "v1"

    def __init__(self) -> None:
        self.groq = GroqService()

    def evaluate(self, question: dict, answer: str, role: str, profile: dict) -> dict:
        payload = {
            "question": question,
            "candidate_answer": answer,
            "target_role": role,
            "relevant_resume_context": profile,
            "rubric_version": self.rubric_version,
        }
        try:
            data = self.groq.structured_completion(self.groq._prompt("answer_evaluation.txt"), payload)
            scores = DimensionScores(**data["dimension_scores"])
            evaluation = AnswerEvaluation(
                dimension_scores=scores,
                reasoning=str(data.get("reasoning") or "Evaluation completed."),
                strengths=data.get("strengths") or [],
                missing_or_incorrect=data.get("missing_or_incorrect") or [],
                improvement_suggestion=str(data.get("improvement_suggestion") or "Add more specific evidence."),
            )
            return self._finalise(evaluation, question)
        except (RuntimeError, KeyError, TypeError, ValueError):
            return self._fallback(answer, question)

    def _fallback(self, answer: str, question: dict) -> dict:
        words = len(answer.split())
        specificity = sum(token in answer.lower() for token in ["example", "project", "because", "first", "then", "result", "data", "sql", "python"])
        relevance = 3.5 if words >= 12 else 2.0
        completeness = min(5.0, 1.5 + words / 20)
        clarity = 4.0 if 8 <= words <= 180 else 2.5
        technical = min(5.0, 2.5 + specificity * 0.35)
        practical = min(5.0, 2.5 + specificity * 0.45)
        evaluation = AnswerEvaluation(
            dimension_scores=DimensionScores(
                relevance=relevance,
                technical_correctness=technical,
                clarity=clarity,
                completeness=completeness,
                practical_application=practical,
            ),
            reasoning="This fallback estimate is based on answer length and concrete terms because the AI provider was unavailable.",
            strengths=["You provided a direct written response."],
            missing_or_incorrect=["The response may need more role-specific evidence."],
            improvement_suggestion="Use a clear structure and add one concrete example or outcome.",
        )
        return self._finalise(evaluation, question)

    def _finalise(self, evaluation: AnswerEvaluation, question: dict) -> dict:
        category = str(question.get("category", "")).lower()
        weights = WEIGHTS["behavioural"] if "behaviour" in category or "soft" in category else WEIGHTS["default"]
        scores = evaluation.dimension_scores.model_dump()
        score = sum((scores[key] / 5 * 100) * weight for key, weight in weights.items())
        data = evaluation.model_dump()
        data["answer_score"] = round(score, 1)
        return data
