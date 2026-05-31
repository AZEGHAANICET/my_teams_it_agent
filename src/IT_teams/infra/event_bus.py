import redis
import json

from src.IT_teams.models.event import Event


class EventBus:
    def __init__(self, url="redis://localhost:6379"):
        self.redis = redis.from_url(url)

    def publish(self, stream: str, event: Event):
        self.redis.xadd(
            stream,
            {"data": json.dumps(event.model_dump())}
        )
