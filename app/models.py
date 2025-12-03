from pydantic import BaseModel
from typing import List, Optional


class TaskModel(BaseModel):
    name: str
    description: Optional[str] = None


class ConditionModel(BaseModel):
    source_task: str
    outcome: str  # "success" or "failure"
    target_task: str  # task name or "end"


class FlowModel(BaseModel):
    id: str
    name: str
    start_task: str
    tasks: List[TaskModel]
    conditions: List[ConditionModel]
