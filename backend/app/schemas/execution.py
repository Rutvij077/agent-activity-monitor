from pydantic import BaseModel
from typing import Optional


class ExecutionCreate(BaseModel):
    input_text: str


class ExecutionResponse(BaseModel):
    execution_id: str
    input_text: str
    status: str
    output_text: Optional[str] = None
    total_tokens: int = 0
    total_cost: float = 0.0
    duration_ms: float = 0.0