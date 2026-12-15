import json
from datetime import datetime, timezone

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.repositories import InterviewRepository, ResumeRepository
from app.models.candidate import Candidate
from app.services.evaluation_service import EvaluationService
from app.services.question_service import QuestionService


class InterviewService:
    def __init__(self, db: Session) -> None:
        self.repo = InterviewRepository(db)
        self.resume_repo = ResumeRepository(db)
        self.questions = QuestionService()
        self.evaluator = EvaluationService()

    def start(self, session_id: str, candidate: Candidate) -> dict:
        session = self.repo.get(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Interview session not found")

        if not json.loads(session.question_set):
            profile = {}
            if session.resume_id:
                resume = self.resume_repo.get(session.resume_id)
                if resume:
                    profile = json.loads(resume.parsed_profile)
            question_set = self.questions.generate(candidate.target_role, candidate.experience_level, profile)
            session.question_set = json.dumps(question_set, ensure_ascii=False)
            session.status = "active"
            session.started_at = datetime.now(timezone.utc)
            self.repo.save(session)

        questions = json.loads(session.question_set)
        first = questions[0]
        return {
            "status": "active",
            "question": {
                "question_id": first["question_id"],
                "question_text": first["question_text"],
                "category": first["category"],
            },
            "progress": {"current": 1, "total": len(questions)},
        }

    def submit_answer(self, session_id: str, question_id: str, answer_text: str, candidate: Candidate) -> dict:
        session = self.repo.get(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Interview session not found")
        if session.status == "completed":
            raise HTTPException(status_code=409, detail="This interview is already completed")
        if not answer_text.strip():
            raise HTTPException(status_code=422, detail="Answer must not be blank")

        questions = json.loads(session.question_set)
        question = next((item for item in questions if item["question_id"] == question_id), None)
        if not question:
            raise HTTPException(status_code=404, detail="Question not found")
        if any(answer.question_id == question_id for answer in self.repo.answers(session_id)):
            raise HTTPException(status_code=409, detail="This question has already been answered")

        profile = {}
        if session.resume_id:
            resume = self.resume_repo.get(session.resume_id)
            if resume:
                profile = json.loads(resume.parsed_profile)
        evaluation = self.evaluator.evaluate(question, answer_text.strip(), candidate.target_role, profile)
        self.repo.add_answer(session_id, question_id, answer_text.strip(), evaluation)

        answered_ids = {item.question_id for item in self.repo.answers(session_id)}
        answered_count = len(answered_ids)
        remaining = [item for item in questions if item["question_id"] not in answered_ids]

        if not remaining:
            result = self.generate_result(session_id, partial=False)
            return {"status": "completed", "result": result, "progress": {"current": len(questions), "total": len(questions)}}

        next_question = remaining[0]
        return {
            "status": "next_question",
            "next_question": {
                "question_id": next_question["question_id"],
                "question_text": next_question["question_text"],
                "category": next_question["category"],
            },
            "progress": {"current": answered_count + 1, "total": len(questions)},
        }

    def end(self, session_id: str) -> dict:
        session = self.repo.get(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Interview session not found")
        if session.status != "completed":
            session.status = "completed"
            session.ended_at = datetime.now(timezone.utc)
            self.repo.save(session)
        return self.generate_result(session_id, partial=True)

    def generate_result(self, session_id: str, partial: bool) -> dict:
        session = self.repo.get(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Interview session not found")
        answers = self.repo.answers(session_id)
        questions = json.loads(session.question_set)
        question_map = {item["question_id"]: item for item in questions}

        category_totals: dict[str, list[float]] = {}
        feedback = []
        all_strengths = []
        all_improvements = []
        overall_values = []

        for answer in answers:
            evaluation = json.loads(answer.evaluation)
            overall_values.append(float(evaluation["answer_score"]))
            question = question_map.get(answer.question_id, {})
            category = question.get("category", "General")
            category_totals.setdefault(category, []).append(float(evaluation["answer_score"]))
            all_strengths.extend(evaluation.get("strengths", []))
            all_improvements.extend(evaluation.get("missing_or_incorrect", []))
            feedback.append({
                "question_id": answer.question_id,
                "question_text": question.get("question_text", ""),
                "answer_text": answer.answer_text,
                "answer_score": evaluation["answer_score"],
                "reasoning": evaluation["reasoning"],
                "strengths": evaluation.get("strengths", []),
                "missing_or_incorrect": evaluation.get("missing_or_incorrect", []),
                "improvement_suggestion": evaluation["improvement_suggestion"],
            })

        overall = round(sum(overall_values) / len(overall_values), 1) if overall_values else 0.0
        category_scores = {
            name: round(sum(scores) / len(scores), 1)
            for name, scores in category_totals.items()
        }
        strengths = list(dict.fromkeys(all_strengths))[:5] or ["You completed a practice interview."]
        improvements = list(dict.fromkeys(all_improvements))[:5] or ["Practise providing more concrete examples."]
        recommendations = list(dict.fromkeys(
            [item["improvement_suggestion"] for item in feedback if item["improvement_suggestion"]]
        ))[:5]

        data = {
            "overall_score": overall,
            "category_scores": category_scores,
            "strengths": strengths,
            "improvements": improvements,
            "recommendations": recommendations,
            "answer_feedback": feedback,
            "rubric_version": self.evaluator.rubric_version,
            "partial": partial,
        }
        self.repo.save_result(session_id, data)
        session.status = "completed"
        session.ended_at = datetime.now(timezone.utc)
        self.repo.save(session)
        data["session_id"] = session_id
        data["completed_questions"] = len(feedback)
        data["planned_questions"] = len(questions)
        data["score_band"] = self.score_band(overall)
        data["score_disclaimer"] = "This is an estimated AI coaching score, not a prediction of whether an employer will hire you."
        return data

    @staticmethod
    def score_band(score: float) -> str:
        if score >= 85:
            return "Strong performance"
        if score >= 70:
            return "Good performance; some improvements needed"
        if score >= 50:
            return "Developing; several areas need practice"
        return "Needs significant practice"
