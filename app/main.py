from datetime import date
from pathlib import Path
import re
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field, field_validator

app = FastAPI(
    title="Gatherwell",
    description="A clear, host-authored access brief for community events.",
    version="0.1.0",
)


class AccessBrief(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_name: str = Field(min_length=1, max_length=120)
    event_date: str = Field(default="", max_length=40)
    venue: str = Field(default="", max_length=120)
    address: str = Field(default="", max_length=240)
    start_time: str = Field(default="", max_length=40)
    arrival: str = Field(default="", max_length=1000)
    step_free: Literal["yes", "partial", "no", "unknown"] = "unknown"
    seating: str = Field(default="", max_length=600)
    toilets: str = Field(default="", max_length=600)
    sensory: str = Field(default="", max_length=800)
    other_access: str = Field(default="", max_length=1200)
    contact: str = Field(default="", max_length=160)

    @field_validator("event_date")
    @classmethod
    def validate_event_date(cls, value: str) -> str:
        if value:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError("event_date must use YYYY-MM-DD")
            try:
                date.fromisoformat(value)
            except ValueError as exc:
                raise ValueError("event_date must use YYYY-MM-DD") from exc
        return value


@app.get("/", include_in_schema=False)
async def home():
    return FileResponse(Path(__file__).resolve().parents[1] / "web" / "index.html")


@app.get("/health")
async def health():
    return {"status": "healthy", "project": "gatherwell"}


@app.get("/api/v1/info")
async def info():
    return {
        "name": "Gatherwell",
        "purpose": "Create clear, event-specific access briefs.",
        "commercial_contact": "https://www.instagram.com/amormagics/",
    }


@app.get("/api/v1/checklist")
async def checklist():
    return {
        "items": [
            "How to arrive and enter",
            "Step-free route and any limits",
            "Seating and accessible toilet details",
            "Sound, lighting, crowd, and quiet-space notes",
            "A way to ask the host a question",
        ],
        "note": "Share observed details; do not imply certification or guarantee access.",
    }


@app.post("/api/v1/access-brief")
async def validate_access_brief(brief: AccessBrief):
    missing = []
    if not brief.event_date:
        missing.append("event_date")
    if not brief.venue:
        missing.append("venue")
    if not brief.arrival:
        missing.append("arrival")

    return {
        "brief": brief.model_dump(),
        "readiness": "needs-details" if missing else "ready-to-review",
        "missing_details": missing,
        "stored": False,
        "note": "This prototype validates only. It does not publish or store the brief.",
    }
