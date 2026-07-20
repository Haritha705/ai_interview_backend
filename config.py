import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Read API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")