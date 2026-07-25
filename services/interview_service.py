from role_detector.detector import detect_role
from vectordb.retriever import get_interview_questions
from llm.fallback import generate_response


async def generate_questions(skills, projects):

    # --------------------------------------------------
    # Step 1: Detect Candidate Role
    # --------------------------------------------------
    role = detect_role(skills)

    # --------------------------------------------------
    # Step 2: Build Semantic Search Query
    # --------------------------------------------------
    query = " ".join(skills)

    if projects:
        query += " " + " ".join(projects)

    # --------------------------------------------------
    # Step 3: Retrieve Questions using RAG
    # --------------------------------------------------
    questions = await get_interview_questions(
        query=query,
        resume_role=role
    )

    # --------------------------------------------------
    # Step 4: Build Prompt for Gemini/Groq
    # --------------------------------------------------
    prompt = f"""
You are an expert AI Interview Coach.

Analyze the candidate's resume and the retrieved interview questions.

Candidate Role:
{role}

Candidate Skills:
{', '.join(skills)}

Candidate Projects:
{', '.join(projects)}

Retrieved Technical Questions:
{questions['technical']}

Retrieved HR Questions:
{questions['hr']}

Retrieved Project Questions:
{questions['project']}

Generate a professional interview preparation guide.

IMPORTANT RULES:

- Use proper Markdown formatting.
- Do NOT write long paragraphs.
- Use headings.
- Use numbered lists.
- Use bullet points.
- Keep every point concise.
- Maximum 400 words.

Return EXACTLY in the following format:

# Interview Preparation Guide

## 1. Key Skills to Revise
- Skill 1
- Skill 2
- Skill 3

## 2. Important Technical Topics
- Topic 1
- Topic 2
- Topic 3

## 3. HR Interview Tips
- Tip 1
- Tip 2
- Tip 3

## 4. Project Discussion Tips
- Explain project architecture
- Mention your role
- Explain challenges faced
- Explain solutions implemented

## 5. Common Mistakes to Avoid
- Mistake 1
- Mistake 2
- Mistake 3

## 6. Final Interview Tips
- Tip 1
- Tip 2
- Tip 3

Return ONLY the interview preparation guide.
"""

    # --------------------------------------------------
    # Step 5: Generate AI Response
    # --------------------------------------------------
    llm_response = generate_response(prompt)

    # --------------------------------------------------
    # Step 6: Return Final Response
    # --------------------------------------------------
    return {

        "detected_role": role,

        "technical_questions": questions["technical"],

        "hr_questions": questions["hr"],

        "project_questions": questions["project"],

        "ai_interview_guide": {
            "model": llm_response["model"],
            "response": llm_response["response"]
        }

    }