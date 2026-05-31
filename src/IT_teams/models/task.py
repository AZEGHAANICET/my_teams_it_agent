from enum import Enum

from pydantic import BaseModel, Field
from typing import List, Optional
import uuid

from src.IT_teams.models.agent import AgentType


class TaskStatus(str, Enum):
    BACKLOG = "Backlog"
    READY = "Ready"
    RUNNING = "Running"
    DONE = "Done"
    FAILED = "Failed"



class Task(BaseModel):
    id: str = Field(default=str(uuid.uuid4()))

    type: AgentType = Agent

    description: Optional[str]

    status: TaskStatus = TaskStatus.BACKLOG

    priority: int = Field(default=0)

    dependencies:  List[str] = Field(default=[])

    attempts: int = Field(default=0)
    max_attempts: int = Field(default=3)

    artifacts: List[str] = Field(default=[])
