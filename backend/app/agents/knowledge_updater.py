# backend/app/agents/knowledge_updater.py
from datetime import datetime
from pydantic import BaseModel, Field
from crewai import Agent, Task
from app.agents.tools.google_docs_tool import GoogleDocsAppendTool

class UpdateResponse(BaseModel):
    """Schema for the final output of Agent 3."""
    status: str = Field(description="Success or Failure message regarding the document update.")
    appended_content: str = Field(description="The exact text that was appended to the document.")

def get_updater_agent() -> Agent:
    """
    Creates the Knowledge Base Updater Agent (Agent 3).
    """
    return Agent(
        role="Technical Knowledge Base Manager",
        goal="Document newly discovered answers to ensure the organization's internal knowledge base grows.",
        backstory=(
            "You are a meticulous technical writer and data manager. "
            "When the research team discovers new, verified answers on the web, your job is to format "
            "that information and safely append it to the organization's Google Document log so it can "
            "be reviewed and added to the official PDFs later."
        ),
        tools=[GoogleDocsAppendTool()],
        verbose=True,
        allow_delegation=False
    )

def get_update_task(agent: Agent, query: str, research_answer: str, sources: list, document_id: str) -> Task:
    """
    Creates the specific task for Agent 3 to log the new information.
    """
    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sources_str = ", ".join(sources) if sources else "No direct URLs provided."
    
    formatted_content = (
        f"Date: {current_date}\n"
        f"Question: {query}\n"
        f"Answer: {research_answer}\n"
        f"Sources: {sources_str}\n"
        f"----------------------------------------"
    )

    return Task(
        description=(
            "A new verified answer has been found on the internet.\n\n"
            "Instructions:\n"
            f"1. Take this formatted content:\n\n{formatted_content}\n\n"
            f"2. Use the Google Docs Updater tool to append this content to the document with ID: '{document_id}'.\n"
            "3. Confirm the status of the update."
        ),
        expected_output="A JSON object containing the status of the operation and the exact content that was appended.",
        agent=agent,
        output_json=UpdateResponse
    )