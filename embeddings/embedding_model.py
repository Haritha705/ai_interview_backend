from sentence_transformers import SentenceTransformer

print("Loading Embedding Model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding Model Loaded Successfully!")


def get_embedding(text: str):
    """
    Generate embedding for any text.
    """
    return model.encode(text).tolist()