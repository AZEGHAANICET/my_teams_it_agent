from src.IT_teams.agents.base.base import BaseAgent
from src.IT_teams.models.agent import AgentType
from src.IT_teams.models.task import Task


class DevopsAgent(BaseAgent):

    def __init__(self, role: AgentType.DEVOPS):
        super().__init__(role)

    async def execute(self, task: Task) -> dict:
        pass
