from app.services.evaluation_service import EvaluationService


def test_fallback_evaluation_is_bounded() -> None:
    evaluation = EvaluationService()._fallback(
        "I used Python and SQL in a project to clean customer data, then measured the result.",
        {"category": "Role-specific technical"},
    )
    assert 0 <= evaluation["answer_score"] <= 100
    for score in evaluation["dimension_scores"].values():
        assert 0 <= score <= 5
