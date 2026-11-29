from fastapi import APIRouter

from backend.app.api.agent import tracker

router = APIRouter()


@router.get("/executions")
def get_executions():

    return tracker.get_all_executions()