from fastapi import APIRouter
from pydantic import BaseModel

from llm.evaluator import InterviewEvaluator
from llm.feedback import FeedbackGenerator

router = APIRouter(
    prefix="/interview",
    tags=["Interview"]
)


class InterviewRequest(BaseModel):
    question: str
    answer: str
    resume_context: str = ""


@router.post("/evaluate")
async def evaluate_interview(request: InterviewRequest):

    # Step 1 - Evaluate Answer
    evaluation = InterviewEvaluator.evaluate(
        question=request.question,
        answer=request.answer,
        resume_context=request.resume_context
    )

    # Step 2 - Generate Feedback
    feedback = FeedbackGenerator.generate(
        question=request.question,
        answer=request.answer,
        evaluation=evaluation
    )

    return {
        "question": request.question,
        "answer": request.answer,
        "evaluation": evaluation,
        "feedback": feedback
    }