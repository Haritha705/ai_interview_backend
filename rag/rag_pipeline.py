import hashlib
import logging
from pymongo import UpdateOne
from db.Mongodb import get_vector_collection
from vectordb.vector_store import VectorStore
from embeddings.embedding_model import EmbeddingModel
from ingestion.load_json import load_json_files

logger = logging.getLogger("uvicorn")


async def ingest_questions():
    """
    Ingests interview questions into MongoDB Atlas Vector Store.
    Checks existing document IDs via VectorStore.get_existing_ids() to prevent re-ingestion.
    Embeddings are generated asynchronously using Gemini's EmbeddingModel.
    """
    logger.info("⏳ Checking vector store for existing question embeddings...")

    vector_store = VectorStore()
    existing_ids = await vector_store.get_existing_ids()
    logger.info(f"Found {len(existing_ids)} existing question document(s) in MongoDB.")

    all_questions = load_json_files()
    if not all_questions:
        logger.warning("No questions found in knowledge base.")
        return

    # Filter out questions that are already ingested
    to_ingest = []
    for idx, q in enumerate(all_questions):
        q_text = q.get("question", "")
        if not q_text:
            continue

        q_id = hashlib.md5(q_text.encode("utf-8")).hexdigest()
        if q_id not in existing_ids:
            to_ingest.append({
                "id": q_id,
                "question": q_text,
                "answer": q.get("answer", ""),
                "role": q.get("role", "General"),
                "category": q.get("category", "General"),
                "difficulty": q.get("difficulty", "Medium"),
                "question_number": q.get("question_number", idx + 1),
                "text": q.get("text", q_text)
            })

    if not to_ingest:
        logger.info("✅ All questions are already ingested. Skipping re-ingest.")
        await vector_store.ensure_vector_index()
        return

    logger.info(f"⚡ Ingesting {len(to_ingest)} new question(s) into MongoDB Vector Store using Gemini embeddings...")

    # Generate embeddings in batch using EmbeddingModel
    texts_to_embed = [item["text"] for item in to_ingest]
    embedding_model = EmbeddingModel()

    try:
        embeddings = await embedding_model.embed_texts(texts_to_embed, batch_size=50)
    except Exception as e:
        logger.error(f"❌ Failed to generate embeddings via Gemini API: {e}")
        return

    collection = get_vector_collection()
    operations = []

    for item, emb in zip(to_ingest, embeddings):
        doc = {
            "_id": item["id"],
            "id": item["id"],
            "question": item["question"],
            "answer": item["answer"],
            "role": item["role"],
            "category": item["category"],
            "difficulty": item["difficulty"],
            "question_number": item["question_number"],
            "text": item["text"],
            "embedding": emb
        }
        operations.append(UpdateOne({"_id": item["id"]}, {"$set": doc}, upsert=True))

    if operations:
        result = await collection.bulk_write(operations)
        logger.info(
            f"✅ Ingestion Complete! {result.upserted_count} inserted, {result.modified_count} updated in MongoDB Atlas."
        )

    await vector_store.ensure_vector_index()
