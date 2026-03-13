from pydantic import BaseModel, Field
from typing import List, Optional

class Task(BaseModel):
    id: str = Field(..., description="Unique task identifier")
    description: str = Field(..., description="Details of the task to be performed")
    status: str = Field("pending", description="Current status of the task")
    result: Optional[str] = None

class AgentState(BaseModel):
    agent_id: str
    current_task_id: Optional[str] = None
    memory: List[dict] = []
