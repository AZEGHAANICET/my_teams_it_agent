from enum import Enum

from pydantic import BaseModel, Field
from typing import Dict, Any
import uuid
import time

class EventType(str, Enum):
    TASK_CREATED = "TASK_CREATED"
    TASK_ASSIGNED = "TASK_ASSIGNED"
    TASK_STARTED = "TASK_STARTED"
    TASK_COMPLETED = "TASK_COMPLETED"
    TASK_FAILED = "TASK_FAILED"

    TASK_RETRIED = "TASK_RETRIED"

    ARTIFACT_CREATED = "ARTIFACT_CREATED"

    QA_PASSED = "QA_PASSED"
    QA_FAILED = "QA_FAILED"

    DEPENDENCY_RESOLVED = "DEPENDENCY_RESOLVED"




class Event(BaseModel):
    id: str = Field(default_factory=lambda : uuid.uuid4)

    type: EventType = Field(EventType.TASK_CREATED)

    task_id: str = ""
    
    timestamp: float = Field(default_factory=time.time)
    payload: Dict[str, Any] = Field(default_factory=dict)