from fastapi import FastAPI
from backend.app.config import settings
from backend.app.api.health import router as health_router
from backend.app.api.agent import router as agent_router
from backend.app.api.executions import router as executions_router

app = FastAPI(
    title=settings.APP_NAME,
    description="Monitor AI agent executions, token usage, costs and performance.",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(agent_router)
app.include_router(executions_router)

@app.get("/")
def home():
    return {
        "message": "AI Agent Execution Monitor API",
        "docs": "/docs",
        "status": "running"
    }