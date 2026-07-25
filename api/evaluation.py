from fastapi import APIRouter
from pydantic import BaseModel
from litellm import completion
import config
import json

router = APIRouter(
    prefix="/evaluation",
    tags=["Evaluation"]
)


class EvaluationRequest(BaseModel):
    question: str
    answer: str
    resume_context: str = ""


@router.post("/")
async def evaluate_answer(request: EvaluationRequest):

    prompt = f"""
You are a Senior Technical Interviewer.

Candidate Resume:
{request.resume_context}

Interview Question:
{request.question}

Candidate Answer:
{request.answer}

Evaluate the answer carefully.

Return ONLY valid JSON in the following format:

{{
    "technical_score": 0,
    "communication_score": 0,
    "confidence_score": 0,
    "overall_score": 0,
    "strengths": [
        ""
    ],
    "weaknesses": [
        ""
    ],
    "missing_points": [
        ""
    ],
    "feedback": ""
}}

Rules:
- Scores must be between 0 and 10.
- Give concise feedback.
- Return ONLY JSON.
"""

    response = completion(
        model="gemini/gemini-2.5-flash",
        api_key=config.GEMINI_API_KEY,
        messages=[
            {
                "role": "system",
                "content": "You are an expert interview evaluator."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content.strip()

    # Remove markdown if Gemini wraps JSON in ```json
    if content.startswith("```"):
        content = content.replace("```json", "").replace("```", "").strip()

    try:
        result = json.loads(content)
    except json.JSONDecodeError:
        result = {
            "technical_score": 0,
            "communication_score": 0,
            "confidence_score": 0,
            "overall_score": 0,
            "strengths": [],
            "weaknesses": [],
            "missing_points": [],
            "feedback": content
        }

    return result