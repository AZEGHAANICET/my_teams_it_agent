from enum import Enum


class AgentType(str, Enum):
    FRONTEND = "Frontend"
    BACKEND = "Backend"
    DEVOPS = "Devops"
    MLENGINEER = "ML Engineer"
    QA = "Quality Test"
    NOBODY = "Nobody"