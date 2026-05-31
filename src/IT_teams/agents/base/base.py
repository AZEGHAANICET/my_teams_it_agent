from abc import ABC, abstractmethod

from src.IT_teams.models.task import Task


class BaseAgent(ABC):
    def __init__(self, role: str):
        self.role = role

    @abstractmethod
    async def execute(self, task: Task) ->dict:
        pass

