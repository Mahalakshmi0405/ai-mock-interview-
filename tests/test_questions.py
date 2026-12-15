from app.services.question_service import QuestionService


def test_fallback_questions_match_configured_count() -> None:
    service = QuestionService()
    questions = service._fallback_questions("Python Developer", {"skills": ["Python"]}, 8)
    assert len(questions) == 8
    assert len({q["question_id"] for q in questions}) == 8
    assert all(q["question_text"] for q in questions)
