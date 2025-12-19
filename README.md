# Research Paper Planner

**Research Paper Planner** is an intelligent, multi-agent AI system designed to automate the generation of novel research approaches. It acts as a comprehensive research assistant that validates ideas, gathers literature, and synthesizes new experimental directions.

## Key Features

*   **Novelty Validation**: Automatically checks if a user's research idea already exists to prevent redundant work.
*   **Multi-Source Research**: Parallely searches the gathered Web (via DuckDuckGo) and Academic Papers (via ArXiv).
*   **Intelligent Synthesis**: Analyzes the State of the Art (SOTA) and generates distinct, novel research proposals.
*   **Agentic Orchestration**: Uses a manager-worker agent architecture for robust workflow management.

## Architecture

The system is powered by Google ADK and utilizes a hierarchical agent structure:

### 1. Research Manager (`research_manager`)
*   **Role**: The Orchestrator.
*   **Model**: `gpt-4o`
*   **Responsibility**: Manages the user interaction and enforces the strict validation-then-research workflow.

### 2. Novelty Validator (`novelty_validator`)
*   **Role**: The Gatekeeper.
*   **Model**: `gpt-4o`
*   **Tool**: `DuckDuckGoSearchRun`
*   **Logic**: Performs a rigorous check for "isomorphic" (exact match) concepts. If the idea is too similar to existing work, it rejects it immediately.

### 3. Literature Analyst (`literature_analyst`)
*   **Role**: The Researcher & Creator.
*   **Model**: `gpt-5-mini-2025-08-07` (Optimized for synthesis)
*   **Tools**: `DuckDuckGoSearchRun`, `arxiv_search`
*   **Logic**:
    1.  Gathers raw data from Web and ArXiv.
    2.  Identifies gaps in current literature.
    3.  Proposes **3 distinct novel approaches** based on these gaps.

## Technology Stack

*   **Framework**: [Google ADK](https://github.com/google/project-idx-adk)
*   **Language**: Python 3.10+
*   **LLM Integration**: `LiteLLM` (OpenAI `gpt-4o` & `gpt-5-mini`)
*   **External APIs**:
    *   **DuckDuckGo**: For web search (No API key required).
    *   **ArXiv**: For academic paper retrieval.

## Project Structure

```text
Mini-Research Digest/
|-- app/
|   |-- research_agent/
|       |-- agent.py                 # Research Manager (Root Agent)
|       |-- subagents/
|           |-- novelty_validator/   # Gatekeeper Agent
|               |-- agent.py
|               |-- tools.py
|           |-- literature_analyst/  # Research & Analysis Agent
|               |-- agent.py
|               |-- tools.py
|-- requirements.txt                 # Project dependencies
|-- .env                             # Environment variables (OPENAI_API_KEY)
```

## Setup & Usage

1.  **Clone the repository**.
2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv .venv
    # Windows
    .\.venv\Scripts\activate
    # Linux/Mac
    source .venv/bin/activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Configure Environment**:
    Create a `.env` file in the root directory:
    ```env
    OPENAI_API_KEY=your_openai_api_key_here
    ```
5.  **Run the Agent**:
    ```bash
    cd app
    adk web
    ```
    Access the web interface at `http://localhost:8000`.

## Workflow Example

1.  **User**: "I want to research *Generative AI for Underwater Basket Weaving*."
2.  **Validator**: Checks web. "GO" (Novelty confirmed).
3.  **Analyst**:
    *   Searches ArXiv/Web for "Generative AI" + "Underwater" keywords.
    *   Synthesizes findings.
    *   **Output**:
        1.  *Hydro-holographic weaving guides...*
        2.  *Fluid-dynamic reinforcement learning for tension control...*
        3.  *...*
