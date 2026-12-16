from fastapi import FastAPI
from workers import asgi

app = FastAPI()

@app.get("/api/health")
async def health():
    return {"status": "ok"}

Default = asgi.entrypoint(app)