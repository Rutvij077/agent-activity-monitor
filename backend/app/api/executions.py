from fastapi import APIRouter, HTTPException

from backend.app.api.agent import tracker

router = APIRouter()


@router.get("/executions")
def get_executions():

    return tracker.get_all_executions()

@router.get("/executions/{execution_id}")
def get_execution(execution_id: str):

    execution = tracker.get_execution(execution_id)

    if execution is None:
        raise HTTPException(
            status_code=404,
            detail="Execution not found"
        )

    return execution

@router.get("/analytics/summary")
def get_execution_summary():

    return tracker.get_execution_summary()

@router.get("/executions/{execution_id}/steps")
def get_execution_steps(execution_id: str):

    execution = tracker.get_execution(execution_id)

    if execution is None:
        raise HTTPException(
            status_code=404,
            detail="Execution not found"
        )

    return execution["steps"]