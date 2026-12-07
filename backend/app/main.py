
from fastapi import FastAPI

from app.api.banks import router as banks_router
from app.api.customers import router as customers_router
from app.api.accounts import router as accounts_router
from app.api.transactions import router as transactions_router

app = FastAPI(
    title="PayFlow API",
    description="Banking and Payment Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to PayFlow!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(banks_router)
app.include_router(customers_router)
app.include_router(accounts_router)
app.include_router(transactions_router)
