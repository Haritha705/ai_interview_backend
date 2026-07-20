import chromadb
from embeddings.embedding_model import get_embedding

# Connect to ChromaDB
client = chromadb.PersistentClient(path="data/chroma_db")

collection = client.get_collection("interview_questions")


# -------------------------------------------------
# Function 1
# Semantic Search (Technical Questions)
# -------------------------------------------------

def retrieve_questions(query, role, n_results):

    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where={"role": role}
    )

    questions = []

    for i in range(len(results["documents"][0])):

        metadata = results["metadatas"][0][i]

        questions.append({
            "question": results["documents"][0][i],
            "answer": metadata["answer"],
            "category": metadata["category"],
            "role": metadata["role"],
            "question_number": metadata["question_number"]
        })

    return questions


# -------------------------------------------------
# Function 2
# Common HR / Project Questions
# -------------------------------------------------

def get_common_questions(role, limit):

    results = collection.get(
        where={"role": role}
    )

    questions = []

    if not results or len(results.get("documents", [])) == 0:
        return questions

    total = min(limit, len(results["documents"]))

    for i in range(total):

        metadata = results["metadatas"][i]

        questions.append({
            "question": results["documents"][i],
            "category": metadata.get("category", "General"),
            "role": metadata.get("role", role),
            "question_number": metadata.get("question_number", i + 1)
        })

    return questions


# -------------------------------------------------
# Function 3
# Final Interview Generator
# -------------------------------------------------

def get_interview_questions(query, resume_role):

    # Resume-specific technical questions
    technical = retrieve_questions(
        query=query,
        role=resume_role,
        n_results=20
    )

    # Common HR Questions
    hr = get_common_questions(
        role="HR",
        limit=10
    )

    # Common Project Questions
    project = get_common_questions(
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

    query = input("Enter Resume Skills: ")

    result = get_interview_questions(
        query=query,
        resume_role="Data Analyst"

        
    )

    print("\nTechnical Questions :", len(result["technical"]))
    print("HR Questions        :", len(result["hr"]))
    print("Project Questions   :", len(result["project"]))