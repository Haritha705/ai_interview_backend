import os
from ingestion.load_json import load_json_files
from embeddings.embedding_model import get_embedding
from db.Mongodb import get_vector_collection

def run_ingestion_pipeline():
    print("\n=============================================")
    print("Starting MongoDB RAG Ingestion Pipeline...")
    print("=============================================\n")

    # Step 1: Load JSON questions
    questions = load_json_files()
    if not questions:
        print("No questions found to process.")
        return

    collection = get_vector_collection()
    
    # Optional: Clear existing vector collection before full re-ingestion
    try:
        collection.delete_many({})
        print("Cleared previous vector entries in MongoDB.\n")
    except Exception as e:
        print(f"Ingestion notice: {e}")

    documents = []
    total = len(questions)

    for idx, item in enumerate(questions):
        q_text = item.get("question", "")
        if not q_text:
            continue

        # Generate embedding vector for the question text
        vector = get_embedding(q_text)

        doc = {
            "question_id": str(idx),
            "question": q_text,
            "answer": item.get("answer", ""),
            "role": item.get("role", "General"),
            "category": item.get("category", "General"),
            "difficulty": item.get("difficulty", "Medium"),
            "question_number": item.get("question_number", idx + 1),
            "embedding": vector
        }
        documents.append(doc)
        print(f"Processed [{idx + 1}/{total}] : {q_text[:40]}...")

    if documents:
        result = collection.insert_many(documents)
        print("\n=============================================")
        print(f"Ingestion Completed! Inserted {len(result.inserted_ids)} records into MongoDB.")
        print("=============================================\n")

if __name__ == "__main__":
    run_ingestion_pipeline()
