from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI()


@app.get("/api/health")
async def health():
    now = datetime.now(timezone.utc)
    return {"status": "ok", "time": now.isoformat()}

PROJECTS = [
    {
        "id": 1,
        "title": "Asset tracking dashboard",
        "problem": "A fictional retailer could not see which laptops were unused.",
        "approach": "Combined purchase and login data into one simple report.",
        "result": "Spotted 40 idle devices and cut licence costs.",
        "tags": ["data", "reporting"],
    },
    {
        "id": 2,
        "title": "Support ticket triage",
        "problem": "A made-up help desk spent hours sorting tickets by hand.",
        "approach": "Routed tickets by keyword rules, with a human check.",
        "result": "First response time dropped from 4 hours to 1 hour.",
        "tags": ["automation", "support"],
    },
]


@app.get("/api/projects")
async def list_projects():
    return PROJECTS