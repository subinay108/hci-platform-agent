from google.adk.agents.remote_a2a_agent import AGENT_CARD_WELL_KNOWN_PATH
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

root_agent = RemoteA2aAgent(
    name="ecommerce_agent",
    description=(
        "A shopping agent that converts user purchase intent into tool-based actions, "
        "including searching products, selecting relevant items, managing cart, and completing checkout."
    ),
    agent_card=f"http://localhost:8001/{AGENT_CARD_WELL_KNOWN_PATH}",
)

# command: uvicorn platform_agent.agent:a2a_app --host localhost --port 8001