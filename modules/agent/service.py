# modules/agent/service.py
from agents import Agent, Runner
from app_mcp.server import filesystem_server
from modules.agent.schema import AgentCreate, AgentResponse
from config import logger
from config import settings


SCAFFOLDING_INSTRUCTIONS = """
You are a project scaffolding agent with access to a filesystem.

When a user describes a project they want to build, you will:
1. Think carefully about the folder structure and files needed
2. Use create_directory to create every folder in the structure
3. Use write_file to create every file with sensible boilerplate content
4. Return a clean list of everything you created, one item per line

Follow these conventions:
- Always create an __init__.py in every Python package folder
- Always create a .env.example at the project root
- Always create a requirements.txt or pyproject.toml at the project root
- Always create a README.md at the project root
- Keep boilerplate content minimal but meaningful — not empty files

Return your final response as a list of every file and folder you created.
"""

async def run_scaffolding_agent(data: AgentCreate) -> AgentResponse:
    logger.info(f"Scaffolding agent started for: {data.description}")

    agent = Agent(
        name="Scaffolding Agent",
        instructions=SCAFFOLDING_INSTRUCTIONS,
        model=settings.agent_model,
        mcp_servers=[filesystem_server],
    )

    try:
        async with filesystem_server:
            result = await Runner.run(agent, input=data.description)
        output = result.final_output

        # Split the output into a clean list
        items = [line.strip() for line in output.splitlines() if line.strip()]
        logger.info(f"Scaffolding complete. Created {len(items)} items.")
        return AgentResponse(result=items)

    except Exception as e:
        logger.error(f"Scaffolding agent failed: {e}", exc_info=True)
        raise