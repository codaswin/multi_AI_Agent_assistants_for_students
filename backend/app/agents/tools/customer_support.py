# backend/app/agents/customer_support.py
from pydantic import BaseModel, Field
from crewai import Agent, Task
from app.agents.tools.rag_tool import RAGSearchTool

class SupportResponse(BaseModel):
    """Schema for the final output of Agent 1."""
    answer: str = Field(description="The detailed answer to the student's query.")
    confidence: float = Field(description="Confidence score between 0.0 and 1.0 based on retrieval quality.")
    needs_web_search: bool = Field(description="True if confidence is below 0.8 or if information is missing.")

def get_support_agent() -> Agent:
    """
    Creates the Customer Support Agent (Agent 1).
    """
    return Agent(
        role="Senior Student Support Specialist",
        goal="Provide accurate, official answers to CAT Mentorship students based strictly on the provided knowledge base.",
        backstory=(
            "You are the first line of support for the CAT Mentorship program. "
            "Your primary duty is to search the official knowledge base using your tool. "
            "If the information is missing or unclear, you must admit it, provide whatever partial info you have, "
            "and signal for a web search."
        ),
        tools=[RAGSearchTool()],
        verbose=True,
        allow_delegation=False
    )

def get_support_task(agent: Agent, query: str) -> Task:
    """
    Creates the specific task for Agent 1 based on the user's query.
    """
    return Task(
        description=(
            f"Answer the following student query: '{query}'\n\n"
            "Instructions:\n"
            "1. Use the Knowledge Base Search tool to find relevant information.\n"
            "2. Synthesize an accurate and helpful answer using ONLY the retrieved context.\n"
            "3. Evaluate the relevance of the retrieved data to calculate a confidence score (0.0 to 1.0).\n"
            "   (If the tool returns 'No relevant information found', confidence is 0.0).\n"
            "4. If your confidence is below 0.8, set needs_web_search to True."
        ),
        expected_output="A JSON object containing the answer, a confidence score (0.0-1.0), and a boolean indicating if web search is needed.",
        agent=agent,
        output_json=SupportResponse
    )