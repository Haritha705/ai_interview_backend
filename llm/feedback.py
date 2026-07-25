from litellm import completion
import config


class FeedbackGenerator:

    @staticmethod
    def generate(
        question: str,
        answer: str,
        evaluation: dict
    ) -> str:

        prompt = f"""
You are an experienced interview coach.

Interview Question:
{question}

Candidate Answer:
{answer}

Evaluation Results:
Technical Score: {evaluation.get("technical_score")}
Communication Score: {evaluation.get("communication_score")}
Confidence Score: {evaluation.get("confidence_score")}
Overall Score: {evaluation.get("overall_score")}

Strengths:
{evaluation.get("strengths")}

Weaknesses:
{evaluation.get("weaknesses")}

Missing Points:
{evaluation.get("missing_points")}

Generate feedback with the following format:

1. Appreciation (1 sentence)
2. What was done well
3. What should be improved
4. Tips for the next interview question

Keep it under 120 words.
"""

        response = completion(
            model="gemini/gemini-2.5-flash",
            api_key=config.GEMINI_API_KEY,
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional interview mentor."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content