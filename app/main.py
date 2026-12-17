
from datetime import datetime
from uuid import UUID

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine
from app.ingestion.onboarding import insert_onboarding_event

app = FastAPI(
    title="People Analytics API",
    description="Backend API for the ADCCE People Analytics reporting system",
    version="0.1.0"
)


class OnboardingEvent(BaseModel):
    eventId: UUID
    eventType: str
    version: int
    pseudonymousEmployeeId: str
    department: str
    occurredAt: datetime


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


@app.post("/api/events/onboarding")
def receive_onboarding_event(event: OnboardingEvent):
    try:
        insert_onboarding_event(event.model_dump(by_alias=True, mode="json"))

        return {
            "status": "success",
            "message": "Onboarding event received",
            "eventId": str(event.eventId)
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Unable to store onboarding event"
        )
