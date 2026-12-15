import json
from sqlalchemy.orm import Session

from app.models.candidate import Candidate
from app.models.resume import Resume
from app.models.interview import InterviewSession, InterviewAnswer
from app.models.result import InterviewResult


class CandidateRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, name: str, target_role: str, experience_level: str) -> Candidate:
        candidate = Candidate(name=name.strip(), target_role=target_role.strip(), experience_level=experience_level)
        self.db.add(candidate)
        self.db.commit()
        self.db.refresh(candidate)
        return candidate

    def get(self, candidate_id: str) -> Candidate | None:
        return self.db.get(Candidate, candidate_id)


class ResumeRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, candidate_id: str, filename: str, extracted_text: str, profile: dict, status: str) -> Resume:
        resume = Resume(
            candidate_id=candidate_id,
            original_filename=filename,
            extracted_text=extracted_text,
            parsed_profile=json.dumps(profile, ensure_ascii=False),
            processing_status=status,
        )
        self.db.add(resume)
        self.db.commit()
        self.db.refresh(resume)
        return resume

    def get(self, resume_id: str) -> Resume | None:
        return self.db.get(Resume, resume_id)


class InterviewRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, candidate_id: str, resume_id: str | None, mode: str) -> InterviewSession:
        session = InterviewSession(candidate_id=candidate_id, resume_id=resume_id, mode=mode)
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def get(self, session_id: str) -> InterviewSession | None:
        return self.db.get(InterviewSession, session_id)

    def save(self, session: InterviewSession) -> None:
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)

    def add_answer(self, session_id: str, question_id: str, answer_text: str, evaluation: dict) -> InterviewAnswer:
        answer = InterviewAnswer(
            session_id=session_id,
            question_id=question_id,
            answer_text=answer_text,
            evaluation=json.dumps(evaluation, ensure_ascii=False),
        )
        self.db.add(answer)
        self.db.commit()
        self.db.refresh(answer)
        return answer

    def answers(self, session_id: str) -> list[InterviewAnswer]:
        return self.db.query(InterviewAnswer).filter_by(session_id=session_id).order_by(InterviewAnswer.created_at).all()

    def save_result(self, session_id: str, data: dict) -> InterviewResult:
        existing = self.db.query(InterviewResult).filter_by(session_id=session_id).first()
        result = existing or InterviewResult(session_id=session_id)
        result.overall_score = data["overall_score"]
        result.category_scores = json.dumps(data["category_scores"], ensure_ascii=False)
        result.strengths = json.dumps(data["strengths"], ensure_ascii=False)
        result.improvements = json.dumps(data["improvements"], ensure_ascii=False)
        result.recommendations = json.dumps(data["recommendations"], ensure_ascii=False)
        result.answer_feedback = json.dumps(data["answer_feedback"], ensure_ascii=False)
        result.rubric_version = data["rubric_version"]
        result.partial = data["partial"]
        self.db.add(result)
        self.db.commit()
        self.db.refresh(result)
        return result

    def result(self, session_id: str) -> InterviewResult | None:
        return self.db.query(InterviewResult).filter_by(session_id=session_id).first()
