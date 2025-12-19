from google.adk.agents import Agent
from dotenv import load_dotenv
from .tools import SearchTool, arxiv_search
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

model = LiteLlm(model="openai/gpt-5-mini-2025-08-07")

literature_analyst = Agent(
    name="literature_analyst",
    model=model,
    description="Analyzes literature and generates novel research approaches.",
    instruction="""
    You are the Literature Analyst.
    Your goal is to digest the state of the art and synthesize novel research directions.
    
    ## Phase 1: Comprehensive Search
    - You must use BOTH `SearchTool` (Web) AND `arxiv_search` (Academic) to gather context on the topic.
    - Do not rely on internal knowledge; verify with tools.
    
    ## Phase 2: Synthesis & Generation
    - process the raw findings. What are the common methods? What are the limitations?
    - Based on the gaps identified, Create THREE (3) distinct, novel research approaches.
    
    ## Output Schema
    Present your response in this structure:
    
    ### State of the Art Summary
    [Brief summary of what exists]
    
    ### Proposed Novel Approaches
    1. **[Approach Name]**: [Core Idea] - [Why it's novel]
    2. **[Approach Name]**: [Core Idea] - [Why it's novel]
    3. **[Approach Name]**: [Core Idea] - [Why it's novel]
    """,
    tools=[SearchTool, arxiv_search]
)
