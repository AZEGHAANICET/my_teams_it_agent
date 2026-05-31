import asyncio

from src.IT_teams.agents.backend.backend import BackendAgent
from src.IT_teams.agents.planner.planner import Planner
from src.IT_teams.core.scheduler import DAGScheduler
from src.IT_teams.core.task_graph import TaskGraph
from src.IT_teams.infra.event_bus import EventBus
from src.IT_teams.models.agent import AgentType
from src.IT_teams.runtime.worker import Worker


async def main():

    graph = TaskGraph()
    bus = EventBus()
    scheduler = DAGScheduler(graph)

    planner = Planner(graph)
    planner.create_plan("Build SaaS CV builder")

    backend_worker = Worker(
        role=AgentType.BACKEND,
        agent=BackendAgent(AgentType.BACKEND),
        scheduler=scheduler,
        bus=bus
    )

    frontend_worker = Worker(
        role=AgentType.FRONTEND,
        agent=BackendAgent(AgentType.FRONTEND),
        scheduler=scheduler,
        bus=bus
    )

    devops_worker = Worker(
        role=AgentType.DEVOPS,
        agent=BackendAgent(AgentType.DEVOPS),
        scheduler=scheduler,
        bus=bus
    )

    qa_worker = Worker(
        role=AgentType.QA,
        agent=BackendAgent(AgentType.QA),
        scheduler=scheduler,
        bus=bus
    )
    await asyncio.gather(
        backend_worker.run(),
        frontend_worker.run(),
        devops_worker.run(),
        qa_worker.run(),
    )