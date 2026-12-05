
from fastapi import FastAPI

app = FastAPI(
    title="PayFlow API",
    description="Real-Time Payment Processing, Banking & Fraud Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to PayFlow!",
        "status": "running",
        "project": "PayFlow"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "PayFlow Backend"
    }

