from src.IT_teams.agents.base.base import BaseAgent
from src.IT_teams.models.agent import AgentType
from src.IT_teams.models.task import Task


class FrontendAgent(BaseAgent):
    def __init__(self, role: AgentType.FRONTEND):
        super().__init__(role)

    def execute(self, task: Task) ->dict:
        pass