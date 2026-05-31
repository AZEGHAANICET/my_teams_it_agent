from src.IT_teams.core.task_graph import TaskGraph
from src.IT_teams.models.agent import AgentType
from src.IT_teams.models.task import TaskStatus


class DAGScheduler:
    def __init__(self, graph: TaskGraph):
        self.graph = graph

    def get_next_task(self, role:AgentType):

        tasks = self.graph.get_ready_tasks(role)

        if not tasks:
            return None
        return sorted(tasks, key= lambda t: -t.priority)[0]

    def mark_running(self, task_id: str):
        self.graph.tasks[task_id].status = TaskStatus.RUNNING