"""HTTP API entrypoint for REMI Enterprise Clean."""

import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from core.remi_orchestrator import RemiOrchestrator

app = FastAPI(
    title="REMI Enterprise Clean API",
    version="1.0.0",
    description="Sovereign Multi-Agent Orchestrator HTTP Interface",
)

orchestrator = RemiOrchestrator()


class TaskRequest(BaseModel):
    task: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "remi-enterprise-clean", "orchestrator": orchestrator.estado}


@app.post("/api/v1/orchestrate")
def orchestrate(payload: TaskRequest, x_api_key: str | None = Header(default=None)):
    expected_key = os.getenv("REMI_CLEAN_API_KEY", "").strip()
    if expected_key and x_api_key != expected_key:
        raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key")
    return orchestrator.procesar_tarea(payload.task)
