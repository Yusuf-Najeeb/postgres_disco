from fastapi import APIRouter
from modules.agent.service import run_scaffolding_agent
from modules.agent.schema import AgentCreate, AgentResponse

router = APIRouter(prefix="/agent", tags=["agent"])

@router.post("/", response_model=AgentResponse, status_code=201)
async def create_agent(data: AgentCreate):
    return await run_scaffolding_agent(data)