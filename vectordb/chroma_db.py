import json
import os
import chromadb

# ----------------------------
# ChromaDB Configuration
# ----------------------------

DB_PATH = "data/chroma_db"
EMBEDDING_FILE = "data/question_embeddings.json"
COLLECTION_NAME = "interview_questions"

client = chromadb.PersistentClient(path=DB_PATH)

# Delete old collection (useful during development)
try:
    client.delete_collection(COLLECTION_NAME)
    print("Old collection deleted.")
except:
    pass

collection = client.create_collection(COLLECTION_NAME)


def store_embeddings():

    print("\nLoading question embeddings...\n")

    if not os.path.exists(EMBEDDING_FILE):
        print("Embedding file not found!")
        return

    with open(EMBEDDING_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    print(f"Total Questions : {len(data)}\n")

    success = 0
    failed = 0

    for i, item in enumerate(data):

        try:

            metadata = {
                "role": str(item.get("role", "General")),
                "category": str(item.get("category", "General")),
                "question_number": int(item.get("question_number", 0)),
                "answer": str(item.get("answer", ""))
            }

            collection.add(
                ids=[str(i)],
                embeddings=[item["embedding"]],
                documents=[str(item.get("question", ""))],
                metadatas=[metadata]
            )

            success += 1
            print(f"Stored {success}/{len(data)}")

        except Exception as e:

            failed += 1

            print("\n--------------------------------------")
            print(f"Error at record {i+1}")
            print(item)
            print("Reason :", e)
            print("--------------------------------------")

    print("\n======================================")
    print("ChromaDB Created Successfully")
    print("======================================")
    print(f"Successful : {success}")
    print(f"Failed     : {failed}")
    print(f"Collection : {COLLECTION_NAME}")
    print("======================================")


if __name__ == "__main__":
    store_embeddings()