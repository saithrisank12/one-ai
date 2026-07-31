from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine

app = FastAPI(
    title="ONE AI",
    description="Enterprise AI Operating System",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "message": "ONE AI Backend Running 🚀",
        "status": "OK"
    }


@app.get("/health")
async def health():
    return {
        "status": "Healthy"
    }


@app.get("/health/db")
async def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "Connected ✅",
            "database": "PostgreSQL"
        }

    except Exception as e:
        return {
            "status": "Failed ❌",
            "error": str(e)
        }