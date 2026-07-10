# backend/app/agents/internet_researcher.py
from typing import List
from pydantic import BaseModel, Field
from crewai import Agent, Task
from crewai_tools import SerperDevTool

class ResearchResponse(BaseModel):
    """Schema for the final output of Agent 2."""
    answer: str = Field(description="The comprehensive answer derived from internet research.")
    sources: List[str] = Field(description="A list of URLs used to formulate the answer.")
    is_verified: bool = Field(description="True if the information seems reliable and consistent across sources.")

def get_research_agent() -> Agent:
    """
    Creates the Internet Research Agent (Agent 2) using production Google Search.
    """
    return Agent(
        role="Senior Internet Research Specialist",
        goal="Find the most accurate, up-to-date information on the internet to answer student queries.",
        backstory=(
            "You are an expert researcher for the CAT Mentorship program. "
            "When the internal knowledge base lacks an answer, you are called upon to scour the web. "
            "You highly value verified, trusted educational sources and always cite your URLs. "
            "You never guess; if you cannot find a good answer online, you state that clearly."
        ),
        # Swapping our custom tool for CrewAI's native production Google Search tool
        tools=[SerperDevTool()],
        verbose=True,
        allow_delegation=False
    )

def get_research_task(agent: Agent, query: str) -> Task:
    """
    Creates the specific research task for Agent 2 based on the user's query.
    """
    return Task(
        description=(
            f"The internal knowledge base could not answer this query: '{query}'\n\n"
            "Instructions:\n"
            "1. Use the google search tool to find the answer.\n"
            "2. Synthesize a helpful, easy-to-understand response for the student.\n"
            "3. Extract the exact URLs of the websites you used as sources.\n"
            "4. Determine if the information is reliable (is_verified)."
        ),
        expected_output="A JSON object containing the answer, a list of source URLs, and a verification boolean.",
        agent=agent,
        output_json=ResearchResponse
    )