import os
from dotenv import load_dotenv
import litellm

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MONGODB_URL = os.getenv("MONGODB_URL")
DB_NAME = os.getenv("DB_NAME", "rag_db")

litellm.api_key = GEMINI_API_KEY
litellm.telemetry = False