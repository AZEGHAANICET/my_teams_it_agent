from src.IT_teams.agents.base.base import BaseAgent
from src.IT_teams.models.agent import AgentType
from src.IT_teams.models.task import Task


class BackendAgent(BaseAgent):
    def __init__(self, role: AgentType.BACKEND):
        super().__init__(role)

    async def execute(self, task: Task) -> dict:
        pass