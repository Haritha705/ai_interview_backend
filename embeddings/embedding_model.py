import litellm
import asyncio
import logging
import math
import re

logger = logging.getLogger("uvicorn")


class EmbeddingModel:
    """
    Turns text into vectors (lists of numbers) so we can compare how
    similar two pieces of text are by comparing their vectors.

    Uses Google's Gemini embedding API (hosted, no local model to download).
    """

    def __init__(self, model_name: str = "gemini/gemini-embedding-001", dimensions: int = 768):
        self.model_name = model_name
        self.dimensions = dimensions

    async def _embed_with_retry(self, input_data: list[str], task_type: str) -> list[list[float]]:
        retries = 5
        for attempt in range(retries):
            try:
                response = await litellm.aembedding(
                    model=self.model_name,
                    input=input_data,
                    dimensions=self.dimensions,
                    task_type=task_type,
                )
                return [item["embedding"] for item in response.data]
            except Exception as e:
                err_str = str(e)
                if "429" in err_str or "quota" in err_str.lower() or "exhausted" in err_str.lower():
                    if attempt == retries - 1:
                        raise e
                    
                    # Parse the retry delay if provided by Gemini
                    retry_after = 35
                    match = re.search(r"retry in ([\d\.]+)s", err_str)
                    if match:
                        retry_after = math.ceil(float(match.group(1))) + 1
                    
                    logger.warning(
                        f"Rate limit hit during embedding (attempt {attempt + 1}/{retries}). Waiting {retry_after}s..."
                    )
                    await asyncio.sleep(retry_after)
                else:
                    raise e
        raise Exception("Failed to embed after retries")

    async def embed_texts(self, texts: list[str], batch_size: int = 100) -> list[list[float]]:
        """Embeds many chunks at once — used during ingestion."""
        embeddings = []

        for start in range(0, len(texts), batch_size):
            batch = texts[start:start + batch_size]
            batch_embeddings = await self._embed_with_retry(batch, "RETRIEVAL_DOCUMENT")
            embeddings.extend(batch_embeddings)
            # Short courtesy sleep to lessen immediate rate limit impact
            await asyncio.sleep(0.5)

        return embeddings

    async def embed_query(self, text: str) -> list[float]:
        """Embeds a single piece of text — used for a user's question."""
        embeddings = await self._embed_with_retry([text], "RETRIEVAL_QUERY")
        return embeddings[0]