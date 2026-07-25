from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db.Mongodb import connect_to_mongo, close_mongo_connection
from contextlib import asynccontextmanager
from rag.rag_pipeline import ingest_questions
import logging

logger = logging.getLogger("uvicorn")

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    try:
        await ingest_questions()
    except Exception as e:
        logger.error(f"❌ Error during question ingestion at startup: {e}")
    yield
    await close_mongo_connection()



# -----------------------------
# Import Routers
# -----------------------------
from api.health import router as health_router
from api.upload import router as upload_router
# from api.voice import router as voice_router
from api.interview import router as interview_router
from api.evaluation import router as evaluation_router

# -----------------------------
# Create FastAPI App
# -----------------------------
app = FastAPI(
    title="HirePrep AI",
    version="2.0.0",
    description="AI Resume Interview Preparation Platform with RAG, Voice Assistant, and AI Evaluation",
    lifespan=lifespan
)

# -----------------------------
# Enable CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Next.js
        "http://localhost:5173",  # Vite
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Register Routers
# -----------------------------
app.include_router(health_router)
app.include_router(upload_router)
app.include_router(interview_router)
# app.include_router(voice_router)
app.include_router(evaluation_router)

# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/", tags=["Home"])
async def home():
    return {
        "project": "HirePrep AI",
        "version": "2.0.0",
        "status": "Running ✅",
        "features": [
            "Resume Upload",
            "Resume Parsing",
            "Role Detection",
            "RAG Interview Questions",
            "Voice Assistant",
            "Speech-to-Text",
            "Text-to-Speech",
            "Answer Evaluation",
            "AI Feedback",
            "Interview Reports"
        ]
    }

# -----------------------------
# Health Check
# -----------------------------
@app.get("/ping", tags=["Health"])
async def ping():
    return {
        "message": "Backend is alive 🚀"
    }