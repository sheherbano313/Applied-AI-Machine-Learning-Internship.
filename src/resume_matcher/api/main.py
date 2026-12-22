
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.resume_matcher.api.routes import router

app = FastAPI(
    title="AI Resume Matcher",
    description="An API for skill-based job matching and candidate ranking.",
    version="1.0.0"
)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "AI Resume Matcher API is running!"
    }
