from typing import Dict, List
from src.IT_teams.models.task import Task, TaskStatus, TaskType


class TaskGraph:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}

    def add_task(self, task: Task):
        self.tasks[task.task_id] = task

    def is_ready(self, task_id: str) -> bool:
        task = self.tasks[task_id]

        return all(
            self.tasks[d].status == TaskStatus.DONE
            for d in task.dependencies
        )

    def get_ready_tasks(self, role: TaskType):
        return [
            t for t in self.tasks.values()
            if t.type == role and t.status == TaskStatus.READY
               and self.is_ready(t.id)
        ]