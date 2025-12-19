from google.adk.agents import Agent
from dotenv import load_dotenv
from .tools import SearchTool
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

model = LiteLlm(model="openai/gpt-4o")

novelty_validator = Agent(
    name="novelty_validator",
    model=model,
    description="Validates the novelty of a research topic against existing web results.",
    instruction="""
    You are the Novelty Validator.
    Your SOLE responsibility is to determine if a proposed research topic is truly novel or if it closely resembles existing work.
    
    1. Use the SearchTool to check if the title or concept already exists.
    2. Analyze the search results CRITICALLY.
    
    Guidance on Novelty:
    - IGNORE partial keyword matches. Search engines always find something.
    - REJECT ("Not novel") ONLY if you find an ISOMORPHIC concept (exact same core idea/methodology on the same problem).
    - ACCEPT ("GO") if the results are merely related or if the proposed angle/combination is unique.
    
    Output Format:
    - If NOT novel: "Not novel! [Brief reason why] Give me another."
    - If NOVEL: "GO"
    """,
    tools=[SearchTool]
)

