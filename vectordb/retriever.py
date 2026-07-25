import math
from db.Mongodb import get_vector_collection
from embeddings.embedding_model import EmbeddingModel


def cosine_similarity(vec1, vec2):
    if not vec1 or not vec2:
        return 0.0
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    magnitude1 = math.sqrt(sum(a * a for a in vec1))
    magnitude2 = math.sqrt(sum(b * b for b in vec2))
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    return dot_product / (magnitude1 * magnitude2)


# -------------------------------------------------
# Function 1
# Semantic Search (Technical Questions) using MongoDB
# -------------------------------------------------
async def retrieve_questions(query, role, n_results=20):
    embedding_model = EmbeddingModel()
    query_embedding = await embedding_model.embed_query(query)
    collection = get_vector_collection()

    # Query MongoDB for candidate documents matching the role
    filter_query = {"role": role} if role else {}
    cursor = collection.find(filter_query)
    docs = await cursor.to_list(length=1000)

    scored_questions = []
    for doc in docs:
        doc_embedding = doc.get("embedding", [])
        score = cosine_similarity(query_embedding, doc_embedding) if doc_embedding else 0.0
        
        scored_questions.append({
            "score": score,
            "question": doc.get("question", ""),
            "answer": doc.get("answer", ""),
            "category": doc.get("category", "General"),
            "role": doc.get("role", role),
            "question_number": doc.get("question_number", 0)
        })

    # Sort descending by similarity score and pick top n_results
    scored_questions.sort(key=lambda x: x["score"], reverse=True)
    
    # Strip internal score before returning
    results = []
    for q in scored_questions[:n_results]:
        results.append({
            "question": q["question"],
            "answer": q["answer"],
            "category": q["category"],
            "role": q["role"],
            "question_number": q["question_number"]
        })
        
    return results


# -------------------------------------------------
# Function 2
# Common HR / Project Questions using MongoDB
# -------------------------------------------------
async def get_common_questions(role, limit=10):
    collection = get_vector_collection()
    
    cursor = collection.find({"role": role}).limit(limit)
    docs = await cursor.to_list(length=limit)
    questions = []
    
    for idx, doc in enumerate(docs):
        questions.append({
            "question": doc.get("question", ""),
            "category": doc.get("category", "General"),
            "role": doc.get("role", role),
            "question_number": doc.get("question_number", idx + 1)
        })

    return questions


# -------------------------------------------------
# Function 3
# Final Interview Generator
# -------------------------------------------------
async def get_interview_questions(query, resume_role):
    # Resume-specific technical questions
    technical = await retrieve_questions(
        query=query,
        role=resume_role,
        n_results=20
    )

    # Common HR Questions
    hr = await get_common_questions(
        role="HR",
        limit=10
    )

    # Common Project Questions
    project = await get_common_questions(
        role="Project",
        limit=10
    )

    return {
        "technical": technical,
        "hr": hr,
        "project": project
    }


# -------------------------------------------------
# Testing
# -------------------------------------------------
if __name__ == "__main__":
    import asyncio
    async def main_test():
        query_text = input("Enter Resume Skills: ")
        result = await get_interview_questions(
            query=query_text,
            resume_role="Data Analyst"
        )
        print("\nTechnical Questions :", len(result["technical"]))
        print("HR Questions        :", len(result["hr"]))
        print("Project Questions   :", len(result["project"]))
    
    asyncio.run(main_test())