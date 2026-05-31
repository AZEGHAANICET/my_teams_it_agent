from src.IT_teams.core.task_graph import TaskGraph
from src.IT_teams.models.task import Task




class Planner:
    def __init__(self, graph: TaskGraph):
        self.graph = graph

    def create_plan(self, user_prompt):
        print(f"[CREATING PLAN] {user_prompt}")
        #self.graph.add_task(Task())
        tasks = []
        return tasks

