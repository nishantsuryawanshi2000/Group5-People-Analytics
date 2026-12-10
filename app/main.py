
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine

app = FastAPI(
    title="People Analytics API",
    description="Backend API for the ADCCE People Analytics reporting system",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "People Analytics API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "people-analytics-api"
    }


@app.get("/health/db")
def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )
