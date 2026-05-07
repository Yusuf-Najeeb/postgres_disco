from pydantic import BaseModel

class AgentCreate(BaseModel):
    description: str

class AgentResponse(BaseModel):
    result: list[str]