from datetime import datetime, timezone

from fastapi import FastAPI
from workers import asgi

app = FastAPI()

@app.get("/api/health")
async def health():
    now = datetime.now(timezone.utc)
    return {"status": "ok", "time": now.isoformat()}

Default = asgi.entrypoint(app)