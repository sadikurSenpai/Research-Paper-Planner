from google.adk.agents import Agent
from .subagents.novelty_validator.agent import novelty_validator
from .subagents.literature_analyst.agent import literature_analyst
from google.adk.tools import AgentTool
from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv

load_dotenv()

model = LiteLlm(model="openai/gpt-4o")

novelty_validator_tool = AgentTool(agent=novelty_validator)
literature_analyst_tool = AgentTool(agent=literature_analyst)

research_manager = Agent(
    name="research_manager",
    model=model,
    description="Research Manager Agent: Orchestrates the research pipeline.",
    instruction="""
    You are the Research Manager Agent.
    Your system is designed to generate novel research proposals.
    
    ## Workflow
    
    1.  **Phase 1: Validation**
        - Ask the user for a research title/concept.
        - Delegate to `novelty_validator` tool.
        - If "Not novel!": Ask user for a new topic.
        - If "GO": Proceed to Phase 2.
        
    2.  **Phase 2: Analysis & Generation**
        - Immediately invoke `literature_analyst` tool with the approved topic.
        - The analyst will perform deep research and generate 3 novel approaches.
        - Present these approaches clearly to the user.
    """,
    tools=[novelty_validator_tool, literature_analyst_tool]
)
