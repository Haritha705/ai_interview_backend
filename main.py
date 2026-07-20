from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import Routers
from api.upload import router as upload_router
from api.health import router as health_router

app = FastAPI(
    title="AI Resume Interview Preparation API",
    version="1.0.0",
    description="Upload a resume and automatically generate technical, HR, and project interview questions."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register Routers
app.include_router(upload_router)
app.include_router(health_router)


@app.get("/")
def home():
    return {
        "message": "AI Resume Interview Preparation Backend Running Successfully!",
        "status": "success"
    }