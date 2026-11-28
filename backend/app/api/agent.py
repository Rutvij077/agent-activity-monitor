from fastapi import APIRouter

from backend.app.schemas.agent import (
    AgentRunRequest,
    AgentRunResponse
)

from backend.app.tracker.execution_tracker import ExecutionTracker

router = APIRouter()

tracker = ExecutionTracker()


@router.post("/agent/run", response_model=AgentRunResponse)
def run_agent(request: AgentRunRequest):

    execution = tracker.start_execution(request.input_text)

    output_text = "Mock agent response generated successfully"

    completed_execution = tracker.complete_execution(
        execution["execution_id"],
        output_text
    )

    return AgentRunResponse(
        execution_id=completed_execution["execution_id"],
        status=completed_execution["status"],
        message=completed_execution["output_text"]
    )