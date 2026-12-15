import json

from app.config import get_settings
from app.services.groq_service import GroqService


class QuestionService:
    def __init__(self) -> None:
        self.groq = GroqService()
        self.settings = get_settings()

    def generate(self, target_role: str, experience_level: str, profile: dict) -> list[dict]:
        total = max(1, min(self.settings.max_interview_questions, 20))
        payload = {
            "target_role": target_role,
            "experience_level": experience_level,
            "profile": profile,
            "number_of_questions": total,
        }
        try:
            data = self.groq.structured_completion(self.groq._prompt("question_generation.txt"), payload)
            questions = data.get("questions", [])
            if isinstance(questions, list) and questions:
                return [self._normalise(q, i) for i, q in enumerate(questions[:total], start=1)]
        except RuntimeError:
            pass
        return self._fallback_questions(target_role, profile, total)

    def _normalise(self, question: dict, index: int) -> dict:
        return {
            "question_id": str(question.get("question_id") or f"Q{index}"),
            "question_text": str(question.get("question_text") or f"Please describe a relevant {index}."),
            "category": str(question.get("category") or "Role-specific technical"),
            "difficulty": str(question.get("difficulty") or "Medium"),
            "relevant_topic": str(question.get("relevant_skill") or question.get("relevant_topic") or ""),
            "evaluation_criteria": question.get("evaluation_criteria") or [],
        }

    def _fallback_questions(self, role: str, profile: dict, total: int) -> list[dict]:
        templates = [
            ("Resume and project discussion", f"Tell me about a project in your resume that is relevant to a {role} role."),
            ("Resume and project discussion", "Which of your projects best demonstrates your ability to solve a difficult problem?"),
            ("Role-specific technical", f"What core concept or tool is most important for a {role}, and how would you apply it?"),
            ("Problem-solving or scenario", f"Describe how you would approach a realistic problem you might encounter as a {role}."),
            ("Behavioural", "Tell me about a time you worked through disagreement or feedback."),
            ("Role-specific technical", "How do you test or validate the quality of your work?"),
            ("Behavioural", "Describe a situation where you had to learn something unfamiliar quickly."),
            ("Role-specific technical", f"What would you focus on in your first 30 days as a {role}?"),
        ]
        questions = []
        for i in range(total):
            category, text = templates[i % len(templates)]
            questions.append({
                "question_id": f"Q{i + 1}",
                "question_text": text,
                "category": category,
                "difficulty": "Medium",
                "relevant_topic": role,
                "evaluation_criteria": ["Relevance", "Clarity", "Completeness", "Practical application"],
            })
        return questions
