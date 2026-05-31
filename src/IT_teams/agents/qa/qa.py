from src.IT_teams.agents.base.base import BaseAgent
from src.IT_teams.models.agent import AgentType
from src.IT_teams.models.task import Task


class QAAgent(BaseAgent):
    async def execute(self, task: Task) -> dict:
        pass

    def __init__(self, role: AgentType.QA):
        super().__init__(role)