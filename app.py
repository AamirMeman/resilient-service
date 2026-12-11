import os
import time
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Resilient Local Service")
START_TIME = time.time()


class EchoRequest(BaseModel):
    message: str


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "uptime_seconds": round(time.time() - START_TIME, 2),
    }


@app.post("/echo")
def echo(payload: EchoRequest):
    return {
        "received": payload.message,
        "processed_at": time.time(),
    }


@app.post("/crash")
def crash():
    """Simulates a fatal process crash to demonstrate container self-healing."""
    os._exit(1)