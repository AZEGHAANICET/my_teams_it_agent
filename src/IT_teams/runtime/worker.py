import asyncio

from src.IT_teams.agents.base.base import BaseAgent
from src.IT_teams.core.scheduler import DAGScheduler
from src.IT_teams.infra.event_bus import EventBus
from src.IT_teams.models.agent import AgentType
from src.IT_teams.models.event import Event, EventType
from src.IT_teams.models.task import TaskStatus


class Worker:
    def __init__(self, role: AgentType, agent: BaseAgent, scheduler: DAGScheduler, bus: EventBus):
        self.role = role
        self.agent = agent
        self.scheduler = scheduler
        self.bus = bus

    def claim(self):
        task = self.scheduler.get_next_task(self.role)

        if not task:
            return None

        self.scheduler.mark_running(task.id)
        return task

    async def run(self):
        while True:

            task = self.claim()

            if not task:
                await asyncio.sleep(1)
                continue
            try:
                result = await self.agent.execute(task)
                task.status = TaskStatus.DONE

                self.bus.publish("task_events",  Event(
                    type  = EventType.TASK_COMPLETED,
                    task_id = task.id,
                    payload = result
                ))
            except Exception as e:
                print(e)
                task.attempts +=1

                if task.attempts >=task.max_attempts:
                    task.status = TaskStatus.FAILED
                else:
                    task.status = TaskStatus.RUNNING

